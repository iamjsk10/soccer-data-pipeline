"""
Ingest StatsBomb event data for a single (competition, season).
For v1, scoped to Messi-era seasons. Writes one JSON file per match.
"""

import json
from pathlib import Path
from statsbombpy import sb

# Config — for now, hardcoded. Later, this becomes a function parameter
# and eventually a Lambda event payload.
COMPETITION_ID = 11   # La Liga
SEASON_ID = 4         # 2018/19


OUTPUT_DIR = Path("out") / "raw" / "events" / f"competition={COMPETITION_ID}" / f"season={SEASON_ID}"


def main():
    # mkdir with parents=True creates all intermediate dirs.
    # exist_ok=True means "don't error if it already exists" —
    # makes the script safely re-runnable, which is idempotency,
    # which is a core DE concept.
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print(f"Fetching matches for competition={COMPETITION_ID}, season={SEASON_ID}...")
    matches = sb.matches(competition_id=COMPETITION_ID, season_id=SEASON_ID)

    # Filter to just Barcelona matches 
    barca_matches = matches[
        (matches['home_team'] == 'Barcelona') | (matches['away_team'] == 'Barcelona')
    ]
    print(f"Found {len(barca_matches)} Barcelona matches.")

    # Iterate and fetch events for each. 
    for idx, row in barca_matches.iterrows():
        match_id = row['match_id']
        output_path = OUTPUT_DIR / f"match_id={match_id}.json"

        # Idempotency: if we already have this file, skip.
        # Re-running the script doesn't re-download anything. Critical
        # for rate-limited APIs (not StatsBomb, but the habit matters).
        if output_path.exists():
            print(f"  [skip] match {match_id} already saved")
            continue

        print(f"  [fetch] match {match_id} — {row['home_team']} vs {row['away_team']}")
        events = sb.events(match_id=match_id, fmt="dict")  # dict format = raw JSON, not a DataFrame

       
        with open(output_path, 'w') as f:
            json.dump(events, f, indent=2, default=str)

    print(f"\nDone. Files written to {OUTPUT_DIR}")


# This idiom — if __name__ == "__main__" — means "only run main() if this
# file is executed directly, not if it's imported by another file."
# It's how you make a script reusable as a library later.
if __name__ == "__main__":
    main()