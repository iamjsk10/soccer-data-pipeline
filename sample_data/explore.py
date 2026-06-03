from statsbombpy import sb

# La Liga 2018/19 — Messi's last full Barcelona season at his peak
COMPETITION_ID = 11
SEASON_ID = 4

# 1. All matches in this competition+season
matches = sb.matches(competition_id=COMPETITION_ID, season_id=SEASON_ID)
print(f"\n=== {len(matches)} MATCHES IN LA LIGA 2018/19 ===")
print(matches[['match_id', 'home_team', 'away_team', 'match_date']].head(10).to_string())

# 2. Find a Barcelona match
barca_matches = matches[(matches['home_team'] == 'Barcelona') | (matches['away_team'] == 'Barcelona')]
print(f"\n=== {len(barca_matches)} BARCELONA MATCHES THIS SEASON ===")

# 3. Pick the first Barcelona match and pull its events
match_id = barca_matches.iloc[0]['match_id']
print(f"\nPulling events for match_id={match_id}...")
events = sb.events(match_id=match_id)
print(f"Total events in this one match: {len(events)}")

# 4. Just Messi's events
messi_events = events[events['player'] == 'Lionel Andrés Messi Cuccittini']
print(f"\n=== MESSI'S EVENTS IN THIS MATCH: {len(messi_events)} ===")
print(messi_events['type'].value_counts().to_string())

# 5. Show what a Messi event row looks like — pick a Pass
messi_passes = messi_events[messi_events['type'] == 'Pass'].head(3)
print(f"\n=== SAMPLE MESSI PASSES (showing 3) ===")
for idx, row in messi_passes.iterrows():
    print(f"\nMinute {row['minute']}: location={row.get('location')}, pass_end={row.get('pass_end_location')}, recipient={row.get('pass_recipient')}")