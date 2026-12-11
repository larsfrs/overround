import math
from collections.abc import Sequence

from scipy.optimize import brentq

from ..book import implied_probs
from ..validation import check_decimal_odds, check_p
from ._helpers import check_power_B


def p_to_odds(
        p: Sequence[float],
        B: float
    ) -> list[float]:
    r"""Create decimal odds for probabilities ``p`` with booksum ``B``.

    Args:
      p: The true probabilities, one per outcome, positive, summing to 1.
      B: The target booksum, with $1 < B < n$: the booksum $\sum_i p_i^k$
        is 1 at $k = 1$ (fair odds) and $n$ at $k = 0$, so no exponent
        reaches anything outside that range.

    Returns:
      list[float]: The quoted decimal odds, all above 1, one per outcome,
        in the same order as ``p``. Their booksum is ``B``.
    """
    p = check_p(p)
    check_power_B(p, B)
    k = _exponent_from_p(p, B)
    return [1 / x**k for x in p]


def odds_to_p(odds: Sequence[float]) -> list[float]:
    r"""Recover the true probabilities under power method from decimal odds.

    Args:
      odds: The quoted decimal odds, one per outcome, all above 1, with
        booksum above 1.

    Returns:
      list[float]: The probabilities, positive, summing to 1, in the same
        order as ``odds``.

    Raises:
      ValueError: If the book was not created by the power method: either
        some quote sits at or below 1, or the booksum sits at or below 1
        (both are impossible for $k < 1$).
    """
    odds = check_decimal_odds(odds)
    if any(o <= 1 for o in odds):
        raise ValueError(
            f"This book is not power-quoted: a power quote is 1 / p_i^k "
            f"with p_i^k < 1, so every quote sits above 1, but the "
            f"smallest here is {min(odds):.6f}."
        )
    q = implied_probs(odds)
    B = sum(q)
    if B <= 1:
        raise ValueError(
            f"This book is not power-quoted: quotes p_i' = p_i^k with "
            f"k < 1 satisfy sum(p_i') > 1, but this book's booksum is "
            f"{B:.6f}."
        )
    u = _exponent_from_quotes(q)
    return [x**u for x in q]


def _exponent_from_p(
        p: Sequence[float],
        B: float
    ) -> float:
    r"""The exponent $k$ with $\sum_i p_i^k = B$, for $1 < B < n$."""
    return brentq(lambda k: sum(x**k for x in p) - B, 0.0, 1.0)


def _exponent_from_quotes(q: Sequence[float]) -> float:
    r"""The exponent $u$ with $\sum_i q_i^u = 1$, for $q_i < 1$, booksum > 1.

    At u=0, the sum is $n > 1$ so positive,
    and at u=hi, the sum is at most 1 so negative, meaning
    brentq can find the zero point in between.

    (Derivation to be added in docs/theory.md)
    """
    hi = math.log(len(q)) / math.log(1.0 / max(q))
    return brentq(lambda u: sum(x**u for x in q) - 1.0, 0.0, hi)
