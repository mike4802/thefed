import datetime
import json
import os
import urllib.parse
import urllib.request

import pandas as pd

# Core H.4.1 balance sheet series (all Weekly, Wednesday Level, Millions of USD)
SERIES = {
    "WALCL": "Total Assets",
    "WSHOSHO": "Securities Held Outright",
    "TREAST": "U.S. Treasury Securities",
    "WSHOFADSL": "Federal Agency Debt Securities",
    "WSHOMCB": "Mortgage-Backed Securities (MBS)",
    "WCICL": "Currency in Circulation",
    "WDTGAL": "U.S. Treasury General Account (TGA)",
    "WLRRAL": "Reverse Repurchase Agreements",
    "WRBWFRBL": "Reserve Balances with F.R. Banks",
}

FRED_OBSERVATIONS_URL = "https://api.stlouisfed.org/fred/series/observations"
YEARS = 10
OUTPUT_CSV = "h41_balance_sheet.csv"


def get_observation_start(years: int = YEARS) -> str:
    today = datetime.date.today()
    try:
        start = today.replace(year=today.year - years)
    except ValueError:
        # Handle Feb 29 on leap years
        start = today.replace(year=today.year - years, day=28)
    return start.isoformat()


def fetch_series(
    series_id: str,
    api_key: str,
    observation_start: str,
) -> pd.Series:
    params = urllib.parse.urlencode(
        {
            "series_id": series_id,
            "api_key": api_key,
            "file_type": "json",
            "observation_start": observation_start,
            "sort_order": "asc",
        }
    )
    url = f"{FRED_OBSERVATIONS_URL}?{params}"
    with urllib.request.urlopen(url, timeout=30) as response:
        payload = json.load(response)

    observations = payload["observations"]
    dates = pd.to_datetime([obs["date"] for obs in observations])
    values = pd.to_numeric(
        [obs["value"] for obs in observations],
        errors="coerce",
    )
    return pd.Series(values, index=dates, name=SERIES[series_id])


def main() -> None:
    api_key = os.environ.get("FRED_API_KEY")
    if not api_key:
        raise RuntimeError(
            "FRED_API_KEY environment variable is not set. "
            "Run: export FRED_API_KEY='your_api_key'"
        )

    observation_start = get_observation_start(YEARS)
    series_list = [
        fetch_series(series_id, api_key, observation_start) for series_id in SERIES
    ]
    df = pd.concat(series_list, axis=1).sort_index()
    df.index.name = "observation_date"

    df.to_csv(OUTPUT_CSV)
    print(f"Saved {len(df)} rows (since {observation_start}) to {OUTPUT_CSV}")
    print(df.tail())


if __name__ == "__main__":
    main()



