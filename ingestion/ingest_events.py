"""
Ingest StatsBomb event data for one or more (competition, season) pairs.
Writes one JSON file per match in Hive-style partitioned paths.
"""

import json
from pathlib import Path
from statsbombpy import sb


def ingest_competition_season(competition_id: int, season_id: int, team_id_filter: int | None = None):
    """
    Fetch all matches for one competition+season and save events to disk.

    Args:
        competition_id: StatsBomb competition ID (e.g. 11 = La Liga)
        season_id: StatsBomb season ID (e.g. 4 = 2018/19)
        team_id_filter: if set, only ingest matches where this team_id played.
                        Filtering by ID rather than name because team names
                        can have inconsistent formatting across competitions
                        (e.g. trailing whitespace, prefixes) while IDs are stable.
    """
    output_dir = Path("out") / "raw" / "events" / f"competition={competition_id}" / f"season={season_id}"
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"\n=== competition={competition_id}, season={season_id} ===")
    matches = sb.matches(competition_id=competition_id, season_id=season_id)

    if team_id_filter is not None:
        matches = matches[
            (matches['home_team_id'] == team_id_filter) | (matches['away_team_id'] == team_id_filter)
        ]
        print(f"  filtered to {len(matches)} matches involving team_id={team_id_filter}")
    else:
        print(f"  {len(matches)} total matches")

    fetched, skipped = 0, 0
    for _, row in matches.iterrows():
        match_id = row['match_id']
        output_path = output_dir / f"match_id={match_id}.json"

        if output_path.exists():
            skipped += 1
            continue

        events = sb.events(match_id=match_id, fmt="dict")
        with open(output_path, 'w') as f:
            json.dump(events, f, indent=2, default=str)
        fetched += 1

    print(f"  fetched={fetched}, skipped={skipped}")


# Team IDs are stable across competitions. Names are not.
# Verify with the diagnostic in docs/ if these ever look wrong.
BARCELONA_TEAM_ID = 217
ARGENTINA_TEAM_ID = 779


# (competition_id, season_id, description, full_league)
# full_league=True means ingest ALL teams' matches, not just Barcelona/Argentina.
# Only season_id=27 (La Liga 2015/16) is a full-league dump from StatsBomb.
MESSI_SCOPE = [
    (11, 90,  "La Liga 2020/21",        False),
    (11, 42,  "La Liga 2019/20",        False),
    (11, 4,   "La Liga 2018/19",        False),
    (11, 1,   "La Liga 2017/18",        False),
    (11, 2,   "La Liga 2016/17",        False),
    (11, 27,  "La Liga 2015/16 (full)", True),
    (11, 26,  "La Liga 2014/15",        False),
    (11, 25,  "La Liga 2013/14",        False),
    (11, 24,  "La Liga 2012/13",        False),
    (11, 23,  "La Liga 2011/12",        False),
    (11, 22,  "La Liga 2010/11",        False),
    (11, 21,  "La Liga 2009/10",        False),
    (11, 41,  "La Liga 2008/09",        False),
    (11, 40,  "La Liga 2007/08",        False),
    (11, 39,  "La Liga 2006/07",        False),
    (11, 38,  "La Liga 2005/06",        False),
    (11, 37,  "La Liga 2004/05",        False),
    (43, 106, "FIFA World Cup 2022",    False),
    (43, 3,   "FIFA World Cup 2018",    False),
]


def main():
    for competition_id, season_id, description, full_league in MESSI_SCOPE:
        if full_league:
            team_id = None
        elif competition_id == 11:
            team_id = BARCELONA_TEAM_ID
        elif competition_id == 43:
            team_id = ARGENTINA_TEAM_ID
        else:
            team_id = None
        ingest_competition_season(competition_id, season_id, team_id_filter=team_id)

    print("\n=== All done ===")


if __name__ == "__main__":
    main()