import csv
from calculator import energy_kwh, electricity_cost


def test_all_dataset_cases():
    with open("engineering_cases.csv", newline="") as file:
        cases = csv.DictReader(file)

        for case in cases:
            power = float(case["power_w"])
            hours = float(case["hours"])
            tariff = float(case["tariff_per_kwh"])

            expected_energy = float(case["expected_energy_kwh"])
            expected_cost = float(case["expected_cost"])

            actual_energy = energy_kwh(power, hours)
            actual_cost = electricity_cost(actual_energy, tariff)

            assert abs(actual_energy - expected_energy) < 0.000001
            assert abs(actual_cost - expected_cost) < 0.000001