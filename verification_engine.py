from calculator import (
    energy_kwh,
    electricity_cost,
    three_phase_power_kw,
)


def verify_numeric(expected, reference, tolerance=0.01):
    if tolerance < 0:
        raise ValueError("Tolerance cannot be negative")

    difference = abs(expected - reference)

    percentage_error = (
        difference / abs(reference) * 100
        if reference != 0
        else (0 if difference == 0 else float("inf"))
    )

    return {
        "expected": expected,
        "reference": reference,
        "difference": difference,
        "percentage_error": percentage_error,
        "status": "PASS" if difference <= tolerance else "FAIL",
    }


def verify_three_phase(voltage, current, power_factor, reference_kw):
    calculated = three_phase_power_kw(
        voltage, current, power_factor
    )

    return verify_numeric(calculated, reference_kw)


def verify_energy(power_w, hours, reference_kwh):
    calculated = energy_kwh(power_w, hours)

    return verify_numeric(calculated, reference_kwh)


def verify_electricity_cost(energy, tariff, reference_cost):
    calculated = electricity_cost(energy, tariff)

    return verify_numeric(calculated, reference_cost)