from collections.abc import Sequence
from math import isclose

# Probabilities have to sum to 1. They are allowed to miss it by this much,
# both when they are given as input and when they are computed from odds,
# where their sum is the booksum.
SUM_TO_ONE_TOLERANCE = 1e-9


def check_p(p: Sequence[float]) -> None:
    """Return ``p`` as a list, or raise if it is not a probability vector."""
    values = list(p)
    if len(values) < 2:
        raise ValueError("An event needs at least two outcomes.")
    if any(x <= 0 for x in values):
        raise ValueError("All probabilities must be positive.")
    if not isclose(sum(values), 1.0, abs_tol=SUM_TO_ONE_TOLERANCE):
        raise ValueError("p must sum to 1.")


def check_decimal_odds(odds: Sequence[float]) -> None:
    """Return ``odds`` as a list, or raise if they are non-positive or have < 2 outcomes."""
    values = list(odds)
    if len(values) < 2:
        raise ValueError("An event needs at least two outcomes.")
    if any(x <= 0 for x in values):
        raise ValueError("All odds must be positive.")


def check_same_length(p: Sequence[float], odds: Sequence[float]) -> None:
    """``p`` and ``odds`` have to cover the same number of outcomes, else Raise."""
    if len(p) != len(odds):
        raise ValueError(
            f"p and odds must describe the same event: got {len(p)} "
            f"probabilities and {len(odds)} odds."
        )

def check_z(z: float) -> None:
    """``z`` describes insider share of stake, so has to be in [0, 1), else Raise."""
    if not 0 <= z < 1:
        raise ValueError(f"z must be in [0, 1), got {z}.")
