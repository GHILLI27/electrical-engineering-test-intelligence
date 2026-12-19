import pytest

from integration_verifier import verify_telegraph_reference


def test_valid_reference_passes():
    sample = {
        "voltage": 400,
        "current": 10,
        "power_factor": 0.8,
        "power_kw": 5.542563,
    }

    result = verify_telegraph_reference(sample)
    assert result["status"] == "PASS"


def test_incorrect_reference_fails():
    sample = {
        "voltage": 400,
        "current": 10,
        "power_factor": 0.8,
        "power_kw": 8.0,
    }

    result = verify_telegraph_reference(sample)
    assert result["status"] == "FAIL"


def test_missing_field_rejected():
    sample = {
        "voltage": 400,
        "current": 10,
    }

    with pytest.raises(ValueError):
        verify_telegraph_reference(sample)


def test_invalid_power_factor_rejected():
    sample = {
        "voltage": 400,
        "current": 10,
        "power_factor": 1.5,
        "power_kw": 5.5,
    }

    with pytest.raises(ValueError):
        verify_telegraph_reference(sample)