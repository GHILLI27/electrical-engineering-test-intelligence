# Electrical Engineering Test Intelligence

An open-source engineering calculation validation project
for the Telegraph Science & Engineering Mission 18.

## Features

- Electrical energy calculation (W to kWh)
- Electricity cost calculation
- Balanced three-phase power calculation
- Invalid input validation
- CSV-based engineering test datasets
- Automated testing using pytest

## Formula Coverage

Energy:
Power (W) × Time (hours) / 1000

Electricity Cost:
Energy (kWh) × Tariff

Three-Phase Active Power:
√3 × Voltage × Current × Power Factor / 1000

## Test Results

12 automated tests passed.

## Run Tests

```bash
pip install pytest
pytest -v

## Demo Screenshot

![Electrical Verification Engine Demo](demo.png)