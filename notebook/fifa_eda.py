import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.ticker as ticker
import numpy as np
import warnings
warnings.filterwarnings('ignore')

plt.rcParams.update({
    'figure.facecolor': '#0a0e1a',
    'axes.facecolor':   '#0f1523',
    'axes.edgecolor':   '#1e2d45',
    'axes.labelcolor':  '#c8d6e5',
    'xtick.color':      '#8fa3b8',
    'ytick.color':      '#8fa3b8',
    'text.color':       '#c8d6e5',
    'grid.color':       '#1a2535',
    'grid.linestyle':   '--',
    'font.family':      'sans-serif',
    'axes.titlesize':   14,
    'axes.titleweight': 'bold',
    'axes.titlepad':    14,
})

FIFA_GOLD   = '#D4AF37'
FIFA_BLUE   = '#1a73e8'
FIFA_GREEN  = '#00c853'
FIFA_RED    = '#e53935'
FIFA_SILVER = '#8fa3b8'
BG_DARK     = '#0a0e1a'
BG_MID      = '#0f1523'

# Load all datasets
wc       = pd.read_csv('/home/claude/fifa_eda/data/world_cups.csv')
matches  = pd.read_csv('/home/claude/fifa_eda/data/world_cup_matches.csv')
intl     = pd.read_csv('/home/claude/fifa_eda/data/international_matches.csv')
wc22     = pd.read_csv('/home/claude/fifa_eda/data/2022_world_cup_matches.csv')

print(f"World Cups: {wc.shape}, Matches: {matches.shape}, International: {intl.shape}, 2022: {wc22.shape}")

# ── Chart 1: Most World Cup Winners (All Time) ─────────────────────────────
winners = wc['Winner'].value_counts()
colors_w = [FIFA_GOLD if i == 0 else FIFA_BLUE if i == 1 else '#2a3f5f' for i in range(len(winners))]
fig, ax = plt.subplots(figsize=(10, 5), facecolor=BG_DARK)
bars = ax.bar(winners.index, winners.values, color=colors_w, edgecolor='none', width=0.6)
for bar, val in zip(bars, winners.values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
            str(val), ha='center', color=FIFA_SILVER, fontsize=11, fontweight='bold')
ax.set_title('Most FIFA World Cup Wins (All Time)', color=FIFA_GOLD, fontsize=16, fontweight='bold')
ax.set_ylabel('Number of Titles', color=FIFA_SILVER)
ax.grid(axis='y', alpha=0.3)
ax.spines[['top','right','left','bottom']].set_visible(False)
gold_patch  = mpatches.Patch(color=FIFA_GOLD, label='Most wins')
blue_patch  = mpatches.Patch(color=FIFA_BLUE, label='Runner up')
ax.legend(handles=[gold_patch, blue_patch], facecolor='#0f1523', edgecolor='#1e2d45', labelcolor='#c8d6e5')
plt.tight_layout()
plt.savefig('/home/claude/fifa_eda/charts/chart1_most_winners.png', dpi=150, bbox_inches='tight', facecolor=BG_DARK)
plt.close(); print("Chart 1 done")

# ── Chart 2: Goals Scored Per World Cup ───────────────────────────────────
fig, ax = plt.subplots(figsize=(12, 5), facecolor=BG_DARK)
ax.bar(wc['Year'].astype(str), wc['Goals Scored'], color=FIFA_BLUE, edgecolor='none', width=0.6, alpha=0.85)
ax.plot(wc['Year'].astype(str), wc['Goals Scored'], color=FIFA_GOLD, marker='o', linewidth=2, markersize=5)
ax.set_title('Total Goals Scored at Each FIFA World Cup', color=FIFA_GOLD, fontsize=16, fontweight='bold')
ax.set_xlabel('Year', color=FIFA_SILVER)
ax.set_ylabel('Goals Scored', color=FIFA_SILVER)
plt.xticks(rotation=45, ha='right')
ax.grid(axis='y', alpha=0.3)
ax.spines[['top','right','left','bottom']].set_visible(False)
plt.tight_layout()
plt.savefig('/home/claude/fifa_eda/charts/chart2_goals_per_wc.png', dpi=150, bbox_inches='tight', facecolor=BG_DARK)
plt.close(); print("Chart 2 done")

# ── Chart 3: Teams Qualified Over Time ────────────────────────────────────
fig, ax = plt.subplots(figsize=(12, 5), facecolor=BG_DARK)
ax.fill_between(wc['Year'].astype(str), wc['Qualified Teams'], alpha=0.3, color=FIFA_GREEN)
ax.plot(wc['Year'].astype(str), wc['Qualified Teams'], color=FIFA_GREEN, marker='o', linewidth=2.5, markersize=6)
for i, (yr, qt) in enumerate(zip(wc['Year'].astype(str), wc['Qualified Teams'])):
    if qt in [13, 16, 24, 32]:
        ax.annotate(f'{qt} teams', xy=(yr, qt), xytext=(0, 10), textcoords='offset points',
                    ha='center', fontsize=9, color=FIFA_GOLD)
ax.set_title('Number of Qualified Teams Per World Cup', color=FIFA_GOLD, fontsize=16, fontweight='bold')
ax.set_xlabel('Year', color=FIFA_SILVER)
ax.set_ylabel('Qualified Teams', color=FIFA_SILVER)
plt.xticks(rotation=45, ha='right')
ax.grid(alpha=0.3)
ax.spines[['top','right','left','bottom']].set_visible(False)
plt.tight_layout()
plt.savefig('/home/claude/fifa_eda/charts/chart3_qualified_teams.png', dpi=150, bbox_inches='tight', facecolor=BG_DARK)
plt.close(); print("Chart 3 done")

# ── Chart 4: Top 10 Countries by Matches Played ───────────────────────────
home = matches.groupby('Home Team').size()
away = matches.groupby('Away Team').size()
total_played = (home.add(away, fill_value=0)).sort_values(ascending=False).head(10)
fig, ax = plt.subplots(figsize=(10, 6), facecolor=BG_DARK)
bar_colors = [FIFA_GOLD if i == 0 else FIFA_BLUE if i < 3 else '#2a3f5f' for i in range(len(total_played))]
bars = ax.barh(total_played.index[::-1], total_played.values[::-1], color=bar_colors[::-1], edgecolor='none', height=0.6)
for bar, val in zip(bars, total_played.values[::-1]):
    ax.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2, str(int(val)), va='center', color=FIFA_SILVER, fontsize=11)
ax.set_title('Top 10 Countries by World Cup Matches Played', color=FIFA_GOLD, fontsize=16, fontweight='bold')
ax.set_xlabel('Total Matches', color=FIFA_SILVER)
ax.grid(axis='x', alpha=0.3)
ax.spines[['top','right','left','bottom']].set_visible(False)
plt.tight_layout()
plt.savefig('/home/claude/fifa_eda/charts/chart4_matches_played.png', dpi=150, bbox_inches='tight', facecolor=BG_DARK)
plt.close(); print("Chart 4 done")

# ── Chart 5: Average Goals Per Match Over History ─────────────────────────
wc['Avg Goals Per Match'] = wc['Goals Scored'] / wc['Matches Played']
fig, ax = plt.subplots(figsize=(12, 5), facecolor=BG_DARK)
ax.plot(wc['Year'].astype(str), wc['Avg Goals Per Match'], color=FIFA_RED, marker='o', linewidth=2.5, markersize=6)
ax.fill_between(wc['Year'].astype(str), wc['Avg Goals Per Match'], alpha=0.2, color=FIFA_RED)
ax.axhline(wc['Avg Goals Per Match'].mean(), color=FIFA_GOLD, linestyle='--', linewidth=1.5,
           label=f"All-time avg: {wc['Avg Goals Per Match'].mean():.2f}")
ax.set_title('Average Goals Per Match — Historical Trend', color=FIFA_GOLD, fontsize=16, fontweight='bold')
ax.set_xlabel('Year', color=FIFA_SILVER)
ax.set_ylabel('Avg Goals / Match', color=FIFA_SILVER)
plt.xticks(rotation=45, ha='right')
ax.legend(facecolor='#0f1523', edgecolor='#1e2d45', labelcolor='#c8d6e5')
ax.grid(alpha=0.3)
ax.spines[['top','right','left','bottom']].set_visible(False)
plt.tight_layout()
plt.savefig('/home/claude/fifa_eda/charts/chart5_avg_goals.png', dpi=150, bbox_inches='tight', facecolor=BG_DARK)
plt.close(); print("Chart 5 done")

# ── Chart 6: Most Finals Appearances ──────────────────────────────────────
finals = pd.concat([wc['Winner'], wc['Runners-Up']])
finals_count = finals.value_counts().head(10)
fig, ax = plt.subplots(figsize=(10, 5), facecolor=BG_DARK)
bar_colors = [FIFA_GOLD if i == 0 else FIFA_SILVER if i == 1 else '#2a3f5f' for i in range(len(finals_count))]
bars = ax.bar(finals_count.index, finals_count.values, color=bar_colors, edgecolor='none', width=0.6)
for bar, val in zip(bars, finals_count.values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
            str(val), ha='center', color=FIFA_SILVER, fontsize=11, fontweight='bold')
ax.set_title('Most World Cup Final Appearances (Winner + Runner-Up)', color=FIFA_GOLD, fontsize=16, fontweight='bold')
ax.set_ylabel('Finals Appearances', color=FIFA_SILVER)
plt.xticks(rotation=30, ha='right')
ax.grid(axis='y', alpha=0.3)
ax.spines[['top','right','left','bottom']].set_visible(False)
plt.tight_layout()
plt.savefig('/home/claude/fifa_eda/charts/chart6_finals_appearances.png', dpi=150, bbox_inches='tight', facecolor=BG_DARK)
plt.close(); print("Chart 6 done")

# ── Chart 7: 2022 World Cup Stage Distribution ────────────────────────────
stage_counts = wc22['Stage'].value_counts()
fig, ax = plt.subplots(figsize=(8, 5), facecolor=BG_DARK)
colors_s = [FIFA_GOLD, FIFA_BLUE, FIFA_GREEN, FIFA_RED, '#9c27b0'][:len(stage_counts)]
wedges, texts, autotexts = ax.pie(
    stage_counts.values, labels=stage_counts.index, autopct='%1.1f%%',
    colors=colors_s, startangle=90, pctdistance=0.75,
    wedgeprops=dict(width=0.55, edgecolor=BG_DARK, linewidth=3))
for t in texts:     t.set_color('#c8d6e5'); t.set_fontsize(11)
for a in autotexts: a.set_color('#ffffff'); a.set_fontsize(10); a.set_fontweight('bold')
ax.set_title('2022 World Cup — Matches by Stage', color=FIFA_GOLD, fontsize=16, fontweight='bold', pad=20)
ax.add_artist(plt.Circle((0, 0), 0.40, fc=BG_DARK))
ax.text(0, 0, '64\nMatches', ha='center', va='center', fontsize=12, color='#c8d6e5', fontweight='bold')
plt.tight_layout()
plt.savefig('/home/claude/fifa_eda/charts/chart7_2022_stages.png', dpi=150, bbox_inches='tight', facecolor=BG_DARK)
plt.close(); print("Chart 7 done")

# ── Chart 8: Home vs Away Goals in International Matches ──────────────────
intl_sample = intl.copy()
home_avg = intl_sample['Home Goals'].mean()
away_avg = intl_sample['Away Goals'].mean()
categories = ['Home Goals Avg', 'Away Goals Avg']
values = [home_avg, away_avg]
fig, ax = plt.subplots(figsize=(7, 5), facecolor=BG_DARK)
bars = ax.bar(categories, values, color=[FIFA_GREEN, FIFA_RED], edgecolor='none', width=0.4)
for bar, val in zip(bars, values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
            f'{val:.2f}', ha='center', color=FIFA_SILVER, fontsize=13, fontweight='bold')
ax.set_title('Home vs Away — Avg Goals in International Matches', color=FIFA_GOLD, fontsize=14, fontweight='bold')
ax.set_ylabel('Average Goals', color=FIFA_SILVER)
ax.set_ylim(0, max(values) * 1.3)
ax.grid(axis='y', alpha=0.3)
ax.spines[['top','right','left','bottom']].set_visible(False)
home_patch = mpatches.Patch(color=FIFA_GREEN, label=f'Home avg: {home_avg:.2f}')
away_patch = mpatches.Patch(color=FIFA_RED, label=f'Away avg: {away_avg:.2f}')
ax.legend(handles=[home_patch, away_patch], facecolor='#0f1523', edgecolor='#1e2d45', labelcolor='#c8d6e5')
plt.tight_layout()
plt.savefig('/home/claude/fifa_eda/charts/chart8_home_away.png', dpi=150, bbox_inches='tight', facecolor=BG_DARK)
plt.close(); print("Chart 8 done")

print("\nAll 8 charts generated successfully!")

# Print key insights
print("\n=== KEY INSIGHTS ===")
print(f"Total World Cups analysed: {len(wc)}")
print(f"Most successful team: {wc['Winner'].value_counts().index[0]} ({wc['Winner'].value_counts().values[0]} titles)")
print(f"Highest goals in one WC: {wc['Goals Scored'].max()} ({wc.loc[wc['Goals Scored'].idxmax(), 'Year']})")
print(f"All-time avg goals/match: {wc['Avg Goals Per Match'].mean():.2f}")
print(f"Total intl matches in dataset: {len(intl):,}")
print(f"Home advantage: Home avg {intl['Home Goals'].mean():.2f} vs Away avg {intl['Away Goals'].mean():.2f}")
