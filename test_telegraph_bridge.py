import os
import pytest
from telegraph_bridge import find_electrical_intents, TELEGRAPH_DIR


@pytest.mark.skipif(
    not os.path.isdir(TELEGRAPH_DIR),
    reason="Telegraph MCP is not installed at TELEGRAPH_DIR",
)
def test_telegraph_returns_electrical_intents():
    result = find_electrical_intents()

    assert "GRID_POWER_PRICE_GENERAL" in result
    assert "DATACENTER_TELEMETRY_VERIFY_GENERAL" in result
