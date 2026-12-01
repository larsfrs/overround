from collections.abc import Sequence
from math import isclose

_P_SUM_TOLERANCE = 1e-9


def check_p(p: Sequence[float]) -> list[float]:
    """Return ``p`` as a list, or raise if it is not a probability vector."""
    values = list(p)
    if len(values) < 2:
        raise ValueError("An event needs at least two outcomes.")
    if any(x <= 0 for x in values):
        raise ValueError("All probabilities must be positive.")
    if not isclose(sum(values), 1.0, abs_tol=_P_SUM_TOLERANCE):
        raise ValueError("p must sum to 1.")
    return values


def check_decimal_odds(odds: Sequence[float]) -> list[float]:
    """Return ``odds`` as a list, or raise if they are non-positive or have < 2 outcomes."""
    values = list(odds)
    if len(values) < 2:
        raise ValueError("An event needs at least two outcomes.")
    if any(x <= 0 for x in values):
        raise ValueError("All odds must be positive.")

    return values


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
