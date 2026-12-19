def energy_kwh(power_w, hours):
    if power_w < 0 or hours < 0:
        raise ValueError("Power and hours cannot be negative")
    return (power_w * hours) / 1000


def electricity_cost(energy, tariff):
    if energy < 0 or tariff < 0:
        raise ValueError("Energy and tariff cannot be negative")
    return energy * tariff

import math


def three_phase_power_kw(voltage, current, power_factor):
    if voltage <= 0 or current < 0:
        raise ValueError("Invalid voltage or current")
    if not 0 < power_factor <= 1:
        raise ValueError("Power factor must be greater than 0 and at most 1")

    return (math.sqrt(3) * voltage * current * power_factor) / 1000