import csv
import pytest
from calculator import three_phase_power_kw


def test_three_phase_dataset():
    with open("three_phase_cases.csv", newline="") as file:
        cases = csv.DictReader(file)

        for case in cases:
            actual = three_phase_power_kw(
                float(case["voltage_v"]),
                float(case["current_a"]),
                float(case["power_factor"])
            )

            expected = float(case["expected_power_kw"])

            assert actual == pytest.approx(expected, abs=0.00001)