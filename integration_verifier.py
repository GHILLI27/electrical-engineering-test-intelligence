from verification_engine import verify_three_phase


def verify_telegraph_reference(reference_data):
    required = ["voltage", "current", "power_factor", "power_kw"]

    for field in required:
        if field not in reference_data:
            raise ValueError(f"Missing field: {field}")

    return verify_three_phase(
        voltage=float(reference_data["voltage"]),
        current=float(reference_data["current"]),
        power_factor=float(reference_data["power_factor"]),
        reference_kw=float(reference_data["power_kw"]),
    )


if __name__ == "__main__":
    # Simulated reference data for testing only.
    sample = {
        "voltage": 400,
        "current": 10,
        "power_factor": 0.8,
        "power_kw": 5.542563,
    }

    result = verify_telegraph_reference(sample)

    print("Reference source: SIMULATED TEST DATA")
    print("Verification result:", result)