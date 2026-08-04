"""A full e2e test of the fpl-agent CLI."""
import pytest

from fpl_agent.fpl_api import fetch_bootstrap_data

@pytest.mark.e2e
def test_fetch_bootstrap_data_against_live_api():
    data = fetch_bootstrap_data()
    assert "elements" in data
    assert len(data["elements"]) > 0