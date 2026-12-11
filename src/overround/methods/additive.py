from collections.abc import Sequence

from ..book import implied_probs
from ..validation import check_p
from ._helpers import check_additive_m


def p_to_odds(
        p: Sequence[float],
        B: float = 1.0,
        *,
        m: float | None = None
    ) -> list[float]:
    r"""Quote decimal odds for ``p`` with additive ``m`` per outcome.

    Args:
      p: The true probabilities, one per outcome, positive, summing to 1.
      B: The book size (sum of implied probabilities). Defaults to 1.0
        (fair book). Ignored if ``m`` is provided.
      m: The amount added to every probability. If provided, takes
        precedence over ``B``.

    Returns:
      list[float]: The quoted decimal odds, positive, one per outcome, in
        the same order as ``p``.
    """
    if m is None:
        m = (B - 1) / len(p)
    p = check_p(p)
    check_additive_m(p, m)
    return [1 / (x + m) for x in p]


def odds_to_p(
        odds: Sequence[float]
    ) -> list[float]:
    r"""Recover the true probabilities from additive odds.

    Args:
      odds: The quoted decimal odds, one per outcome, all positive.

    Returns:
      list[float]: The probabilities, positive, summing to 1, in the same
        order as ``odds``.

    Raises:
      ValueError: If the book was not created additively: the implied $m$
        exceeds the smallest quoted probability, which would result in some
        $p_i \le 0$.
    """
    q = implied_probs(odds)
    m = (sum(q) - 1) / len(q)
    p = [x - m for x in q]
    if any(x <= 0 for x in p):
        raise ValueError(
            f"This book is not additive: B={sum(q):.6f} over "
            f"n={len(q)} gives m={m:.6f}, more than the smallest "
            f"quoted probability ({min(q):.6f})."
        )
    return p
