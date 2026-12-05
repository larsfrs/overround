from collections.abc import Callable, Sequence

from .validation import check_decimal_odds, check_p, check_same_length, check_z


Stakes = (
    Sequence[float] # manual list of weights

    # function: probabilities & odds -> weights (normalized)
    | Callable[[Sequence[float], Sequence[float]], Sequence[float]]

    # default
    | None
)


def resolve_stakes(
    p: Sequence[float],
    odds: Sequence[float],
    stakes: Stakes
) -> list[float]:
    """Turn a ``stakes`` argument into stake weights summing to 1.
    
    These weights are basically just a vector, describing on which outcomes
    outsiders put their money.
    """

    if stakes is None:
        return list(p) # bettors distribute money based on true probabilities

    raw = stakes(p, odds) if callable(stakes) else stakes
    weights = list(raw)

    if len(weights) != len(p):
        raise ValueError(
            f"stakes must give one weight per outcome: got {len(weights)} "
            f"weights for n={len(p)} outcomes."
        )

    if any(x < 0 for x in weights):
        raise ValueError("stakes weights must be non-negative.")

    total = sum(weights)
    if total <= 0:
        raise ValueError("stakes weights must not all be zero.")

    return [x / total for x in weights]


def expected_profit_event_bm(
    p: Sequence[float],
    odds: Sequence[float],
    z: float = 0.0,
    stakes: Stakes = None,
) -> float:
    r"""The bookmaker's expected profit on one event. The total stake is normalized to 1.

    Args:
      p: The true probabilities, one per outcome, positive, summing to 1.
      odds: The quoted decimal odds, one per outcome, all positive, from
        whichever quoting method was chosen.
      z: The proportion of the stake from insiders, in [0, 1). Insiders
        always bet on the winning outcome; outsiders spread their stake
        across the outcomes using ``stakes``.
      stakes: How the outsiders money is distributed across the
        outcomes: `None` (by ``p``), a weight sequence, or a callable
        taking ``(p, odds)``. Any positive-sum sequence, normalized to sum 1,
        representing the 1-z part of the total stake.

    Returns:
      float: The share of the total stake the bookmaker
        expects to keep, negative if the bookmaker expects to lose.
    """
    p = check_p(p)
    odds = check_decimal_odds(odds)
    check_same_length(p, odds)
    check_z(z)

    w = resolve_stakes(p, odds, stakes)
    stake = sum(x * z + (1 - z) * wi for x, wi in zip(p, w))
    payout = sum(x * o * (z + (1 - z) * wi) for x, o, wi in zip(p, odds, w))

    return stake - payout
