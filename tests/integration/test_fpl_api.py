"""Integration tests for FPL API calls."""
from fpl_agent.fpl_api import fetch_bootstrap_data

def test_fetch_bootstrap_data_returns_parsed_json(mocker):
    mock_response = mocker.Mock()
    mock_response.json.return_value = {"elements": [{"id": 1, "web_name": "Haaland"}]}
    mock_response.raise_for_status.return_value = None
    mocker.patch("fpl_agent.fpl_api.httpx.get", return_value=mock_response)

    result = fetch_bootstrap_data()

    assert result["elements"][0]["web_name"] == "Haaland"