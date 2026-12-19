import pytest

from verification_engine import (
    verify_numeric,
    verify_three_phase,
    verify_energy,
    verify_electricity_cost,
)


def test_numeric_pass():
    result = verify_numeric(5.54, 5.54)
    assert result["status"] == "PASS"


def test_numeric_fail():
    result = verify_numeric(5.54, 6.00)
    assert result["status"] == "FAIL"


def test_three_phase_pass():
    result = verify_three_phase(400, 10, 0.8, 5.542563)
    assert result["status"] == "PASS"


def test_energy_pass():
    result = verify_energy(1000, 5, 5)
    assert result["status"] == "PASS"


def test_cost_pass():
    result = verify_electricity_cost(5, 8, 40)
    assert result["status"] == "PASS"


def test_negative_tolerance_rejected():
    with pytest.raises(ValueError):
        verify_numeric(5, 5, -0.1)