from collections.abc import Sequence

from .validation import check_decimal_odds, check_p


def fair_odds(p: Sequence[float]) -> list[float]:
    r"""The fair decimal odds $o_i = 1 / p_i$ for the true probabilities.

    Args:
      p: The true probabilities, one per outcome, positive, summing to 1.

    Returns:
      list[float]: The fair odds, one per outcome, in the same order as
        ``p``. A book quoted at these odds has booksum exactly 1.
    """
    check_p(p)
    return [1 / x for x in p]


def implied_probs(odds: Sequence[float]) -> list[float]:
    r"""The implied probabilities $p_i' = 1 / o_i'$ of the quoted odds.

    Args:
      odds: The quoted decimal odds, one per outcome, all positive.

    Returns:
      list[float]: The implied probabilities, one per outcome, in the same
        order as ``odds``. They sum to 1 only for a fair book; in general
        their sum is the booksum.
    """
    check_decimal_odds(odds)
    return [1 / o for o in odds]


def booksum(odds: Sequence[float]) -> float:
    r"""The booksum $B = \sum_i p_i'$: the sum of implied probabilities.

    Args:
      odds: The quoted decimal odds, one per outcome, all positive.

    Returns:
      float: The booksum. Exactly 1 for a fair book, above 1 for a book
        with overround.
    """
    check_decimal_odds(odds)
    return sum(1 / o for o in odds)


def overround(odds: Sequence[float]) -> float:
    r"""The overround $B - 1$: how far the booksum sits above 1.

    Args:
      odds: The quoted decimal odds, one per outcome, all positive.

    Returns:
      float: The overround. 0 for a fair book, positive for a book with
        overround, negative for a book that pays out more than it takes.
    """
    return booksum(odds) - 1

