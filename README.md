# Electrical Engineering Test Intelligence

An open-source engineering calculation validation project
for the Telegraph Science & Engineering Mission 18.

It provides verified electrical calculations and a reusable set of
reference test cases that can be used to check answers to electrical
engineering questions.

## Features

- Electrical energy calculation (W to kWh)
- Electricity cost calculation
- Balanced three-phase power calculation
- Invalid input validation
- CSV-based engineering test datasets
- Numeric verification with tolerance and percentage error (PASS / FAIL)
- Streamlit demo app
- Automated testing using pytest

## Formula Coverage

Energy:
Power (W) x Time (hours) / 1000

Electricity Cost:
Energy (kWh) x Tariff

Three-Phase Active Power:
sqrt(3) x Voltage x Current x Power Factor / 1000

## Datasets

| File | Cases | Content |
| --- | --- | --- |
| three_phase_cases.csv | 30 | Voltage 208 V to 11 kV, current 5 A to 160 A, power factor 0.7 to 1.0 |
| engineering_cases.csv | 27 | Energy (kWh) and cost, including zero-power, zero-hours and zero-tariff edge cases |
| invalid_cases.csv | 10 | Inputs that must be rejected (negative values, zero voltage, power factor of 0 or above 1) |

Reference values were computed independently with high-precision decimal
arithmetic and rounded to 6 decimal places.

## Test Results

33 automated tests (32 run anywhere, 1 needs a local Telegraph MCP install
and is skipped when it is not present).

## Run Tests

```bash
pip install pytest
pytest -v
```

## Telegraph MCP

`telegraph_bridge.py` connects to a local Telegraph MCP install and
searches for electrical intents with `telegraph_find_intents`.
The test expects the intents `GRID_POWER_PRICE_GENERAL` and
`DATACENTER_TELEMETRY_VERIFY_GENERAL` to be found.

To reproduce, set `TELEGRAPH_DIR` in `telegraph_bridge.py` to your
Telegraph-MCP folder and run:

```bash
python telegraph_bridge.py
```

## Demo App

```bash
pip install streamlit
streamlit run app.py
```

![Electrical Verification Engine Demo](demo.png)

Educational validation tool. Not for live electrical installation decisions.
