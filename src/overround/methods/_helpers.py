from collections.abc import Sequence


def check_multiplicative_B(p: Sequence[float], B: float) -> None:
    r"""Raise unless ``B`` can quote this ``p``: $1 < B < 1 / \max_i p_i$."""
    if B <= 1:
        raise ValueError(f"B must be above 1, got {B}.")
    limit = 1 / max(p)
    if B >= limit:
        raise ValueError(
            f"B={B:.6f} is too much for this event: the favourite at "
            f"p={max(p):.6f} has fair odds {limit:.6f}, and a booksum at or "
            f"above that leaves its quote at odds <= 1, i.e. probability >= 1."
        )


def check_additive_m(p: Sequence[float], m: float) -> None:
    r"""Raise unless ``m`` can quote this ``p``: $0 < m < 1 - \max_i p_i$."""
    if not 0 < m < 1:
        raise ValueError(f"m must be in (0, 1), got {m}.")
    limit = 1 - max(p)
    if m >= limit:
        raise ValueError(
            f"m={m:.6f} is too much for this event: the favourite at "
            f"p={max(p):.6f} leaves room only up to m < {limit:.6f} before "
            f"its quoted probability p' = p + m reaches 1."
        )


def check_power_B(p: Sequence[float], B: float) -> None:
    r"""Raise unless ``B`` can quote this ``p``: $1 < B < n$."""
    n = len(p)
    if not 1 < B < n:
        raise ValueError(
            f"B={B:.6f} is unreachable for the power method: the booksum "
            f"sum(p_i^k) is 1 at k=1 (fair odds) and n={n} at k=0, so B "
            f"must lie strictly between 1 and n."
        )