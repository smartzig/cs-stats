"""
CS 1.6 Stats Dashboard - LAN dos Cotocos
Streamlit web application for viewing league statistics.

Run with: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import json
from pathlib import Path

# Page config
st.set_page_config(
    page_title="CS 1.6 League Stats",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #FF6B00;
        text-align: center;
        padding: 1rem 0;
    }
    .stat-card {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #FF6B00;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    """Load extracted data from JSON file."""
    data_file = Path(__file__).parent / "extracted_data.json"
    
    if not data_file.exists():
        st.error("❌ Data file not found! Run `python process_manual_data.py` first.")
        return None
    
    with open(data_file, 'r', encoding='utf-8') as f:
        return json.load(f)


def get_player_df(data):
    """Convert player summary to DataFrame."""
    if 'player_summary' not in data:
        return pd.DataFrame()
    
    df = pd.DataFrame(data['player_summary'])
    df = df.rename(columns={
        'name': 'Player',
        'kills': 'Kills',
        'deaths': 'Deaths',
        'kd': 'K/D',
        'matches': 'Matches',
        'weeks': 'Weeks'
    })
    return df.sort_values('Kills', ascending=False).reset_index(drop=True)


def get_matches_df(data):
    """Convert matches to DataFrame."""
    if 'matches' not in data:
        return pd.DataFrame()
    
    rows = []
    for match in data['matches']:
        for player in match['players']:
            deaths = player['deaths'] if player['deaths'] > 0 else 1
            rows.append({
                'Week': match['week'],
                'Date': match['date'],
                'Map': match['map'],
                'Player': player['name'],
                'Team': player['team'],
                'Kills': player['kills'],
                'Deaths': player['deaths'],
                'K/D': round(player['kills'] / deaths, 2)
            })
    return pd.DataFrame(rows)


def render_sidebar(data):
    """Render sidebar navigation."""
    st.sidebar.markdown("# 🎮 CS 1.6 Stats")
    st.sidebar.markdown("### LAN dos Cotocos")
    st.sidebar.markdown("---")
    
    page = st.sidebar.radio(
        "Navigation",
        ["🏆 Leaderboard", "👤 Player Profile", "🗺️ Map Stats", "📅 Weekly Results"],
        label_visibility="collapsed"
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📊 Quick Stats")
    
    total_matches = len(data.get('matches', []))
    total_players = len(data.get('player_summary', []))
    total_kills = sum(p['kills'] for p in data.get('player_summary', []))
    total_weeks = len(set(m['week'] for m in data.get('matches', [])))
    
    st.sidebar.metric("Total Matches", total_matches)
    st.sidebar.metric("Players", total_players)
    st.sidebar.metric("Weeks Played", total_weeks)
    st.sidebar.metric("Total Kills", f"{total_kills:,}")
    
    return page


def render_leaderboard(data):
    """Render the leaderboard page."""
    st.markdown('<h1 class="main-header">🏆 Leaderboard</h1>', unsafe_allow_html=True)
    
    df = get_player_df(data)
    
    if df.empty:
        st.warning("No data available")
        return
    
    # Top 3 podium
    col1, col2, col3 = st.columns([1, 1.2, 1])
    
    if len(df) >= 2:
        with col1:
            st.markdown("### 🥈 2nd Place")
            st.markdown(f"**{df.iloc[1]['Player']}**")
            st.metric("Kills", df.iloc[1]['Kills'])
            st.metric("K/D", df.iloc[1]['K/D'])
    
    if len(df) >= 1:
        with col2:
            st.markdown("### 🥇 1st Place")
            st.markdown(f"**{df.iloc[0]['Player']}**")
            st.metric("Kills", df.iloc[0]['Kills'])
            st.metric("K/D", df.iloc[0]['K/D'])
    
    if len(df) >= 3:
        with col3:
            st.markdown("### 🥉 3rd Place")
            st.markdown(f"**{df.iloc[2]['Player']}**")
            st.metric("Kills", df.iloc[2]['Kills'])
            st.metric("K/D", df.iloc[2]['K/D'])
    
    st.markdown("---")
    
    # Sort options
    col1, col2 = st.columns([1, 3])
    with col1:
        sort_by = st.selectbox("Sort by", ["Kills", "K/D", "Deaths", "Matches", "Weeks"])
    
    ascending = sort_by == "Deaths"  # Deaths should be ascending (lower is better)
    df_sorted = df.sort_values(sort_by, ascending=ascending).reset_index(drop=True)
    df_sorted.index = df_sorted.index + 1
    
    # Full leaderboard table
    st.markdown("### Full Rankings")
    st.dataframe(
        df_sorted[['Player', 'Kills', 'Deaths', 'K/D', 'Matches', 'Weeks']],
        use_container_width=True,
        height=400
    )
    
    # K/D Distribution chart
    st.markdown("### K/D Distribution")
    fig = px.bar(
        df.head(15),
        x='Player',
        y='K/D',
        color='K/D',
        color_continuous_scale='RdYlGn',
        title='Top 15 Players by K/D Ratio'
    )
    fig.add_hline(y=1.0, line_dash="dash", line_color="white", annotation_text="1.0 K/D")
    fig.update_layout(template='plotly_dark', height=400)
    st.plotly_chart(fig, use_container_width=True)


def render_player_profile(data):
    """Render individual player profile page."""
    st.markdown('<h1 class="main-header">👤 Player Profile</h1>', unsafe_allow_html=True)
    
    df = get_player_df(data)
    matches_df = get_matches_df(data)
    
    if df.empty:
        st.warning("No data available")
        return
    
    # Player selector
    player_name = st.selectbox("Select Player", df['Player'].tolist())
    
    if player_name:
        player_row = df[df['Player'] == player_name].iloc[0]
        player_matches = matches_df[matches_df['Player'] == player_name]
        
        # Get map stats from player_summary
        player_summary = next((p for p in data['player_summary'] if p['name'] == player_name), {})
        
        # Overview stats
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Kills", player_row['Kills'])
        with col2:
            st.metric("Total Deaths", player_row['Deaths'])
        with col3:
            st.metric("K/D Ratio", f"{player_row['K/D']:.2f}")
        with col4:
            st.metric("Matches Played", player_row['Matches'])
        
        st.markdown("---")
        
        # Performance by map
        st.markdown("### 🗺️ Performance by Map")
        
        map_stats = player_summary.get('maps', {})
        if map_stats:
            map_rows = []
            for map_name, stats in map_stats.items():
                kd = stats['kills'] / stats['deaths'] if stats['deaths'] > 0 else stats['kills']
                map_rows.append({
                    'Map': map_name,
                    'Kills': stats['kills'],
                    'Deaths': stats['deaths'],
                    'K/D': round(kd, 2)
                })
            
            map_df = pd.DataFrame(map_rows).sort_values('Kills', ascending=False)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.dataframe(map_df, use_container_width=True, hide_index=True)
            
            with col2:
                fig = px.bar(
                    map_df,
                    x='Map',
                    y='Kills',
                    color='K/D',
                    color_continuous_scale='RdYlGn',
                    title='Kills by Map'
                )
                fig.update_layout(template='plotly_dark', height=300)
                st.plotly_chart(fig, use_container_width=True)
        
        # Match history
        st.markdown("### 📜 Match History")
        if not player_matches.empty:
            st.dataframe(
                player_matches[['Week', 'Date', 'Map', 'Team', 'Kills', 'Deaths', 'K/D']].sort_values(['Week', 'Map']),
                use_container_width=True,
                hide_index=True
            )
            
            # Performance trend
            weekly_stats = player_matches.groupby('Week').agg({
                'Kills': 'sum',
                'Deaths': 'sum'
            }).reset_index()
            weekly_stats['K/D'] = weekly_stats['Kills'] / weekly_stats['Deaths'].replace(0, 1)
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=weekly_stats['Week'], y=weekly_stats['Kills'], 
                                     mode='lines+markers', name='Kills', line=dict(color='#00ff00')))
            fig.add_trace(go.Scatter(x=weekly_stats['Week'], y=weekly_stats['Deaths'], 
                                     mode='lines+markers', name='Deaths', line=dict(color='#ff4444')))
            fig.update_layout(
                title='Performance Over Weeks',
                template='plotly_dark',
                height=300,
                xaxis_title='Week',
                yaxis_title='Count'
            )
            st.plotly_chart(fig, use_container_width=True)


def render_map_stats(data):
    """Render map statistics page."""
    st.markdown('<h1 class="main-header">🗺️ Map Statistics</h1>', unsafe_allow_html=True)
    
    matches_df = get_matches_df(data)
    
    if matches_df.empty:
        st.warning("No data available")
        return
    
    # Aggregate by map
    map_stats = matches_df.groupby('Map').agg({
        'Kills': 'sum',
        'Deaths': 'sum',
        'Player': 'count',
        'Week': 'nunique'
    }).reset_index()
    map_stats.columns = ['Map', 'Total Kills', 'Total Deaths', 'Player Appearances', 'Times Played']
    map_stats['Avg K/D'] = (map_stats['Total Kills'] / map_stats['Total Deaths']).round(2)
    
    # Map overview
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Map Overview")
        st.dataframe(map_stats.sort_values('Total Kills', ascending=False), 
                     use_container_width=True, hide_index=True)
    
    with col2:
        fig = px.pie(
            map_stats,
            values='Total Kills',
            names='Map',
            title='Kills Distribution by Map',
            hole=0.4
        )
        fig.update_layout(template='plotly_dark', height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Map selector for detailed view
    selected_map = st.selectbox("Select map for details", map_stats['Map'].tolist())
    
    if selected_map:
        map_matches = matches_df[matches_df['Map'] == selected_map]
        
        # Top performers on this map
        st.markdown(f"### Top Performers on {selected_map}")
        
        map_player_stats = map_matches.groupby('Player').agg({
            'Kills': 'sum',
            'Deaths': 'sum'
        }).reset_index()
        map_player_stats['K/D'] = (map_player_stats['Kills'] / map_player_stats['Deaths'].replace(0, 1)).round(2)
        map_player_stats = map_player_stats.sort_values('Kills', ascending=False)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.dataframe(map_player_stats.head(10), use_container_width=True, hide_index=True)
        
        with col2:
            fig = px.bar(
                map_player_stats.head(10),
                x='Player',
                y='Kills',
                color='K/D',
                color_continuous_scale='RdYlGn',
                title=f'Top 10 on {selected_map}'
            )
            fig.update_layout(template='plotly_dark', height=350)
            st.plotly_chart(fig, use_container_width=True)


def render_weekly_results(data):
    """Render weekly results page."""
    st.markdown('<h1 class="main-header">📅 Weekly Results</h1>', unsafe_allow_html=True)
    
    matches_df = get_matches_df(data)
    
    if matches_df.empty:
        st.warning("No data available")
        return
    
    weeks = sorted(matches_df['Week'].unique())
    
    # Week selector
    selected_week = st.selectbox("Select Week", weeks, format_func=lambda x: f"Week {x}")
    
    if selected_week:
        week_matches = matches_df[matches_df['Week'] == selected_week]
        
        # Maps played this week
        maps_played = week_matches['Map'].unique()
        st.markdown(f"### Maps Played: {', '.join(maps_played)}")
        
        # Attendance
        players_this_week = week_matches['Player'].unique()
        st.markdown(f"**Players Present:** {len(players_this_week)}")
        
        st.markdown("---")
        
        # Results by map
        for map_name in maps_played:
            st.markdown(f"### 🗺️ {map_name}")
            
            map_data = week_matches[week_matches['Map'] == map_name]
            
            col1, col2 = st.columns(2)
            
            # T side
            with col1:
                st.markdown("**🔴 Terrorists**")
                t_players = map_data[map_data['Team'] == 'T'][['Player', 'Kills', 'Deaths', 'K/D']]
                if not t_players.empty:
                    st.dataframe(t_players.sort_values('Kills', ascending=False), 
                                 use_container_width=True, hide_index=True)
            
            # CT side
            with col2:
                st.markdown("**🔵 Counter-Terrorists**")
                ct_players = map_data[map_data['Team'] == 'CT'][['Player', 'Kills', 'Deaths', 'K/D']]
                if not ct_players.empty:
                    st.dataframe(ct_players.sort_values('Kills', ascending=False), 
                                 use_container_width=True, hide_index=True)
            
            st.markdown("---")
        
        # Week summary
        st.markdown("### 📊 Week Summary")
        
        week_player_stats = week_matches.groupby('Player').agg({
            'Kills': 'sum',
            'Deaths': 'sum'
        }).reset_index()
        week_player_stats['K/D'] = (week_player_stats['Kills'] / week_player_stats['Deaths'].replace(0, 1)).round(2)
        week_player_stats = week_player_stats.sort_values('Kills', ascending=False)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Week Leaderboard**")
            st.dataframe(week_player_stats, use_container_width=True, hide_index=True)
        
        with col2:
            fig = px.bar(
                week_player_stats.head(10),
                x='Player',
                y='Kills',
                color='K/D',
                color_continuous_scale='RdYlGn',
                title=f'Week {selected_week} Top Performers'
            )
            fig.update_layout(template='plotly_dark', height=350)
            st.plotly_chart(fig, use_container_width=True)


def main():
    """Main application entry point."""
    data = load_data()
    
    if data is None:
        st.stop()
    
    page = render_sidebar(data)
    
    if page == "🏆 Leaderboard":
        render_leaderboard(data)
    elif page == "👤 Player Profile":
        render_player_profile(data)
    elif page == "🗺️ Map Stats":
        render_map_stats(data)
    elif page == "📅 Weekly Results":
        render_weekly_results(data)


if __name__ == "__main__":
    main()
