from math import exp

import pytest

from src.products.fx_forward import FXForward


def test_fx_forward_rate_calculation():
    trade = FXForward(
        spot=83.25,
        domestic_rate=0.065,
        foreign_rate=0.052,
        maturity=1.0,
        notional=1_000_000,
        currency_pair="USDINR",
    )

    expected_forward = 83.25 * exp((0.065 - 0.052) * 1.0)

    assert trade.forward_rate() == pytest.approx(expected_forward)


def test_fair_forward_has_zero_present_value():
    trade = FXForward(
        spot=83.25,
        domestic_rate=0.065,
        foreign_rate=0.052,
        maturity=1.0,
        notional=1_000_000,
        currency_pair="USDINR",
    )

    assert trade.present_value() == pytest.approx(0.0)


def test_fx_forward_payoff_at_expiry():
    trade = FXForward(
        spot=83.25,
        domestic_rate=0.065,
        foreign_rate=0.052,
        maturity=1.0,
        notional=1_000_000,
        strike=84.0,
        currency_pair="USDINR",
    )

    terminal_spot = 86.0

    expected_payoff = 1_000_000 * (86.0 - 84.0)

    assert trade.payoff_at_expiry(terminal_spot) == pytest.approx(expected_payoff)


def test_scenario_table_has_expected_rows():
    trade = FXForward(
        spot=83.25,
        domestic_rate=0.065,
        foreign_rate=0.052,
        maturity=1.0,
        notional=1_000_000,
        strike=84.0,
        currency_pair="USDINR",
    )

    scenarios = trade.scenario_table()

    assert len(scenarios) == 5
    assert "terminal_spot" in scenarios.columns
    assert "payoff" in scenarios.columns


def test_invalid_spot_raises_error():
    with pytest.raises(ValueError):
        FXForward(
            spot=0.0,
            domestic_rate=0.065,
            foreign_rate=0.052,
            maturity=1.0,
        )