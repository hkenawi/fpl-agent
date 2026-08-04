"""Client for the FPL bootstrap-static API."""
import httpx

from fpl_agent.config import settings


def fetch_bootstrap_data() -> dict:
    """Fetch the FPL bootstrap-static payload."""
    response = httpx.get(f"{settings.fpl_base_url}/bootstrap-static/")
    response.raise_for_status()
    return response.json()