"""
Process manually curated match data and generate extracted_data.json for the dashboard.
This bypasses OCR entirely and uses human-verified data.
"""

import json
from collections import defaultdict

def process_manual_data():
    # Load manual data
    with open('data/matches_manual.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    matches = data['matches']
    
    # Player aggregations
    player_stats = defaultdict(lambda: {
        'kills': 0, 'deaths': 0, 'matches': 0, 'weeks': set(),
        'maps': defaultdict(lambda: {'kills': 0, 'deaths': 0})
    })
    
    # Process each match
    processed_matches = []
    for match in matches:
        week = match['week']
        date = match['date']
        map_name = match['map']
        
        match_data = {
            'week': week,
            'date': date,
            'map': map_name,
            'players': []
        }
        
        for player in match['players']:
            name = player['name']
            kills = player['kills']
            deaths = player['deaths']
            team = player['team']
            
            match_data['players'].append({
                'name': name,
                'team': team,
                'kills': kills,
                'deaths': deaths
            })
            
            # Aggregate stats
            player_stats[name]['kills'] += kills
            player_stats[name]['deaths'] += deaths
            player_stats[name]['matches'] += 1
            player_stats[name]['weeks'].add(week)
            player_stats[name]['maps'][map_name]['kills'] += kills
            player_stats[name]['maps'][map_name]['deaths'] += deaths
        
        processed_matches.append(match_data)
    
    # Convert player stats to serializable format
    player_summary = []
    for name, stats in player_stats.items():
        kd = stats['kills'] / stats['deaths'] if stats['deaths'] > 0 else stats['kills']
        player_summary.append({
            'name': name,
            'kills': stats['kills'],
            'deaths': stats['deaths'],
            'kd': round(kd, 2),
            'matches': stats['matches'],
            'weeks': len(stats['weeks']),
            'maps': {k: v for k, v in stats['maps'].items()}
        })
    
    # Sort by kills
    player_summary.sort(key=lambda x: x['kills'], reverse=True)
    
    # Create output
    output = {
        'matches': processed_matches,
        'player_summary': player_summary
    }
    
    # Save
    with open('extracted_data.json', 'w', encoding='utf-8') as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
    
    print("=" * 60)
    print("PLAYER SUMMARY (from manual data)")
    print("=" * 60)
    print(f"{'Player':<25} {'Kills':>6} {'Deaths':>6} {'K/D':>6} {'Matches':>8}")
    print("-" * 60)
    for p in player_summary:
        print(f"{p['name']:<25} {p['kills']:>6} {p['deaths']:>6} {p['kd']:>6.2f} {p['matches']:>8}")
    
    print(f"\nTotal players: {len(player_summary)}")
    print(f"Total matches: {len(processed_matches)}")
    print("\nData exported to: extracted_data.json")

if __name__ == '__main__':
    process_manual_data()
