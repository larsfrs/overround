from collections.abc import Sequence

from ..book import booksum
from ..validation import check_decimal_odds, check_p
from ._helpers import check_multiplicative_B


def p_to_odds(
      p: Sequence[float],
      B: float
    ) -> list[float]:
    r"""Quote decimal odds for ``p`` with booksum ``B``.

    Args:
      p: The true probabilities, one per outcome, positive, summing to 1.
      B: The target booksum, with $1 < B < (1 / \max_i p_i)$.

    Returns:
      list[float]: The quoted decimal odds, positive, one per outcome, in
        the same order as ``p``. Their booksum is ``B``.
    """
    p = check_p(p)
    check_multiplicative_B(p, B)
    return [1 / (B * x) for x in p]


def odds_to_p(odds: Sequence[float]) -> list[float]:
    r"""Recover the true probabilities from multiplicative odds.

    Args:
      odds: The quoted decimal odds, one per outcome, all positive.

    Returns:
      list[float]: The probabilities, positive, summing to 1, in the same
        order as ``odds``.
    """
    odds = check_decimal_odds(odds)
    B = booksum(odds)
    return [1 / (B * o) for o in odds]
