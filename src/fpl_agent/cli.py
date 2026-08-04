"""Command-line entrypoint for the fpl_agent package."""
from fpl_agent.fpl_api import fetch_bootstrap_data


def main() -> None:
    data = fetch_bootstrap_data()
    print(f"Fetched {len(data['elements'])} players from the FPL API.")