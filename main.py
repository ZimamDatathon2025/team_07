import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# This script generates all the final visual assets for the datathon submission.
# The data used is hardcoded from the results of `queries/final_analysis.sql`.

# --- Data Definitions ---
summary_data = {
    'Group': ['No Beta-blocker', 'Beta-blocker'],
    '# Patients': [35535, 16935],
    'Median Delay (hrs)': [22, 48],
    'Mortality (%)': [10.0, 11.0]
}
dist_data = {
    'Group': ['No Beta-blocker', 'Beta-blocker'],
    'Suspicion ≤ 24 hrs': [19079, 4753],
    'Suspicion > 24 hrs': [16456, 12182]
}
dumbbell_data = {
    'Metric': ['Mortality Rate (%)', 'Average Age', 'Avg. Charlson Index'],
    'No Beta-blocker': [10.0, 58.8, 4.6],
    'Beta-blocker': [11.0, 66.5, 6.0]
}
characteristics_data = {
    'Metric': ['Average Age', 'Avg. Charlson Index'],
    'No Beta-blocker': [58.8, 4.6],
    'Beta-blocker': [66.5, 6.0]
}
mortality_data = {'Metric': ['Mortality Rate (%)'], 'No Beta-blocker': [10.0], 'Beta-blocker': [11.0]}

# --- Helper Functions ---
def style_table(ax, df, title):
    ax.axis('off')
    ax.set_title(title, fontsize=20, fontweight='bold', pad=20)
    the_table = ax.table(cellText=df.values, colLabels=df.columns, rowLabels=df.index, cellLoc='center', loc='center')
    the_table.auto_set_font_size(False)
    the_table.set_fontsize(14)
    the_table.scale(1.3, 2.2)
    for (i, j), cell in the_table.get_celld().items():
        if i == 0: cell.set_text_props(weight='bold', color='white'); cell.set_facecolor('#40466e')
        else: cell.set_facecolor('#f0f0f0' if i % 2 == 0 else '#ffffff')

def save_plot(filename):
    plt.savefig(f"results/{filename}", dpi=300, bbox_inches='tight')
    plt.close()

# --- 1. Generate Final Summary Table ---
summary_df = pd.DataFrame(summary_data).set_index('Group')
fig, ax = plt.subplots(figsize=(10, 4))
style_table(ax, summary_df, 'Final Analysis Summary')
save_plot('final_summary_table.png')
print("1. Final summary table saved.")

# --- 2. Generate "Big Number" Infographic Card ---
ratio = summary_df.loc['Beta-blocker', 'Median Delay (hrs)'] / summary_df.loc['No Beta-blocker', 'Median Delay (hrs)']
fig, ax = plt.subplots(figsize=(8, 5)); ax.axis('off'); fig.patch.set_facecolor('#f0f3f7')
ax.text(0.5, 0.6, f'{ratio:.1f}x', fontsize=120, color='#40466e', fontweight='bold', ha='center', va='center')
ax.text(0.5, 0.35, 'Longer Median Time to Sepsis Suspicion\nfor Patients on Beta-Blockers',
        fontsize=18, color='#333333', ha='center', va='center', wrap=True)
save_plot('infographic_delay_ratio.png')
print("2. Infographic card saved.")

# --- 3. Generate Dumbbell Plot ---
dumbbell_df = pd.DataFrame(dumbbell_data)
sns.set_style("whitegrid"); fig, ax = plt.subplots(figsize=(10, 6)); ax.grid(axis='y', linestyle='--', alpha=0.7)
for i, row in dumbbell_df.iterrows():
    metric, val1, val2 = row
    ax.plot([val1, val2], [i, i], marker='o', markersize=12, color='#cccccc', solid_capstyle='round', linewidth=3)
    ax.plot(val1, i, marker='o', markersize=14, color='#36a2ac', label='No Beta-blocker' if i==0 else "")
    ax.plot(val2, i, marker='o', markersize=14, color='#ff6384', label='Beta-blocker' if i==0 else "")
ax.set_yticks(range(len(dumbbell_df))); ax.set_yticklabels(dumbbell_df['Metric'], fontsize=14); ax.tick_params(axis='y', length=0)
ax.spines[['top', 'right', 'left', 'bottom']].set_visible(False); plt.legend(); plt.title('Comparison of Key Metrics', fontsize=20, fontweight='bold', pad=20)
plt.xlabel('Value', fontsize=14); plt.tight_layout()
save_plot('comparison_dumbbell_plot.png')
print("3. Dumbbell plot saved.")

# --- 4. Generate Stacked Bar Chart ---
dist_df = pd.DataFrame(dist_data).set_index('Group')
dist_percent_df = dist_df.div(dist_df.sum(axis=1), axis=0) * 100
sns.set_context("talk")
ax = dist_percent_df.plot(kind='bar', stacked=True, figsize=(10, 7), color=['#36a2ac', '#ff6384'])
ax.set_ylabel('Percentage of Patients', fontsize=14)
ax.set_xlabel('Group', fontsize=14); ax.tick_params(axis='x', rotation=0)
ax.set_title('Distribution of Sepsis Suspicion Time', fontsize=20, fontweight='bold', pad=20)
for c in ax.containers: ax.bar_label(c, label_type='center', fmt='%.1f%%', color='white', weight='bold')
plt.legend(title='Time to Suspicion', labels=['≤ 24 Hours', '> 24 Hours'])
save_plot('distribution_stacked_bar.png')
print("4. Stacked bar chart for distribution saved.")

# --- 5. Generate Simple Bar Chart for Characteristics ---
char_df_melted = pd.DataFrame(characteristics_data).melt(id_vars='Metric', var_name='Group', value_name='Value')
plt.figure(figsize=(10, 7)); ax = sns.barplot(x='Metric', y='Value', hue='Group', data=char_df_melted, palette=['#36a2ac', '#ff6384'])
ax.set_title('Baseline Patient Characteristics', fontsize=20, fontweight='bold', pad=20)
ax.set_xlabel('Characteristic', fontsize=14); ax.set_ylabel('Average Value', fontsize=14)
for c in ax.containers: ax.bar_label(c, fmt='%.1f')
save_plot('baseline_characteristics_barplot.png')
print("5. Simple bar chart for characteristics saved.")

# --- 6. Generate Simple Bar Chart for Mortality ---
mort_df_melted = pd.DataFrame(mortality_data).melt(id_vars='Metric', var_name='Group', value_name='Value')
plt.figure(figsize=(8, 6)); ax = sns.barplot(x='Group', y='Value', data=mort_df_melted, palette=['#36a2ac', '#ff6384'])
ax.set_title('In-Hospital Mortality Rate', fontsize=20, fontweight='bold', pad=20)
ax.set_xlabel('Group', fontsize=14); ax.set_ylabel('Mortality Rate (%)', fontsize=14); ax.set_ylim(0, 15)
for c in ax.containers: ax.bar_label(c, fmt='%.1f%%')
save_plot('mortality_barplot.png')
print("6. Simple bar chart for mortality saved.")
