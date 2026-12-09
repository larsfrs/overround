import pytest

from overround.methods import multiplicative
from overround.profit import expected_profit_event_bm


EVENTS = [
    pytest.param([0.6, 0.3, 0.1], 1.15, id="3-outcomes"),
    pytest.param([0.9, 0.1], 1.05, id="heavy-favourite"),
    pytest.param([0.3, 0.25, 0.2, 0.15, 0.1], 2.0, id="5-outcomes"),
]

# Different ways for the outsiders to spread their money. The callables gets
# (p, odds). Whatever it returns is normalized, so any positive scale works.
STAKES = [
    pytest.param(None, id="by-true-p"),
    pytest.param(lambda p, odds: [1.0] * len(p), id="uniform"),
    pytest.param(lambda p, odds: [1.0] + [0.0] * (len(p) - 1), id="all-on-favourite"),
    pytest.param(lambda p, odds: [0.0] * (len(p) - 1) + [1.0], id="all-on-longshot"),
    pytest.param(lambda p, odds: list(odds), id="proportional-to-odds"),
]


@pytest.mark.parametrize("stakes", STAKES)
@pytest.mark.parametrize("p, B", EVENTS)
def test_multiplicative_profit_matches_closed_form_for_any_stakes(p, B, stakes):
    r"""
    With $z = 0$, the profit is $(B - 1) / B$, whatever the stakes,
    with multiplicative odds. This is a closed form result, so we can test it against the
    general expected_profit_event_bm function.
    """
    odds = multiplicative.p_to_odds(p, B)
    profit = expected_profit_event_bm(p, odds, z=0.0, stakes=stakes)
    assert profit == pytest.approx((B - 1) / B)