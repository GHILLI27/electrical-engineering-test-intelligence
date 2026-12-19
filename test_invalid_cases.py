import csv
import pytest
from calculator import energy_kwh, electricity_cost, three_phase_power_kw

FUNCTIONS = {
    "energy": energy_kwh,
    "cost": electricity_cost,
    "three_phase": three_phase_power_kw,
}


def load_cases():
    with open("invalid_cases.csv", newline="") as file:
        return list(csv.DictReader(file))


@pytest.mark.parametrize("case", load_cases(), ids=lambda c: c["case_id"])
def test_invalid_input_is_rejected(case):
    args = [float(case[k]) for k in ("arg1", "arg2", "arg3") if case[k] != ""]
    with pytest.raises(ValueError):
        FUNCTIONS[case["function"]](*args)
