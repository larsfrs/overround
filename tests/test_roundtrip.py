import pytest

from overround.methods import additive, multiplicative, power


CASES = [
    pytest.param(multiplicative, [0.6, 0.3, 0.1], 1.15, id="mult-3-outcomes"),
    pytest.param(multiplicative, [0.9, 0.1], 1.05, id="mult-heavy-favourite"),
    pytest.param(multiplicative, [0.3, 0.25, 0.2, 0.15, 0.1], 2.0, id="mult-5-outcomes"),
    pytest.param(additive, [0.6, 0.3, 0.1], 1.15, id="add-3-outcomes"),
    pytest.param(additive, [0.9, 0.1], 1.05, id="add-heavy-favourite"),
    pytest.param(additive, [0.3, 0.25, 0.2, 0.15, 0.1], 2.0, id="add-5-outcomes"),
    pytest.param(power, [0.9, 0.1], 1.1, id="power-2-outcomes"),
    pytest.param(power, [0.6, 0.3, 0.1], 1.2, id="power-mild-overround"),
    pytest.param(power, [0.6, 0.3, 0.1], 2.5, id="power-heavy-overround"),
    pytest.param(power, [0.3, 0.25, 0.2, 0.15, 0.1], 2.5, id="power-5-outcomes"),
    pytest.param(power, [0.3, 0.25, 0.2, 0.15, 0.1], 4.5, id="power-near-max-booksum"),
    pytest.param(power, [0.3, 0.2, 0.15, 0.12, 0.1, 0.07, 0.04, 0.02], 2.0, id="power-8-skewed"),
]


@pytest.mark.parametrize("method, p, B", CASES)
def test_odds_to_p_inverts_p_to_odds(method, p, B):
    r"""Create odds from probabilities for booksum $B$, convert back to probabilities, and compare.

    ``rel=1e-9`` is a bit bigger tolerance. The brentq function finds
    the exponent for the power method within $10^{-12}$, so this all
    should stay easily within tolerance.
    """
    odds = method.p_to_odds(p, B)
    p_back = method.odds_to_p(odds)

    assert p_back == pytest.approx(p, rel=1e-9)
