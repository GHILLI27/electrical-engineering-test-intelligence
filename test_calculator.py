import pytest
from calculator import energy_kwh, electricity_cost, three_phase_power_kw


def test_energy_calculation():
    assert energy_kwh(1000, 5) == 5


def test_electricity_cost():
    assert electricity_cost(5, 8) == 40


def test_negative_power():
    with pytest.raises(ValueError):
        energy_kwh(-1000, 5)


def test_negative_tariff():
    with pytest.raises(ValueError):
        electricity_cost(5, -8)

def test_fractional_hours():
    assert energy_kwh(500, 2.5) == 1.25


def test_decimal_tariff():
    assert electricity_cost(10, 7.5) == 75


def test_negative_energy():
    with pytest.raises(ValueError):
        electricity_cost(-5, 8)

def test_three_phase_power():
    result = three_phase_power_kw(400, 10, 0.8)
    assert result == pytest.approx(5.54256, rel=0.0001)


def test_invalid_power_factor():
    with pytest.raises(ValueError):
        three_phase_power_kw(400, 10, 1.5)


def test_zero_voltage():
    with pytest.raises(ValueError):
        three_phase_power_kw(0, 10, 0.8)