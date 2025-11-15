

"""

TYPES OF GRIEVANCES: ( Lower number in brackets = more common )
1. Collective Bargaining Agreement Violations (2 )
2. Disciplinary Grievances (1)
3. Health and Safety (3)
4. Discrimination and Harassment(6)
5. Management Rights Disputes (4)
6. Past Practice (5)

Typical Stages to a Grievance:
1. Filing the Grievance (Should be short duration usually but can vary widely depending on complexity and how busy the union is
2. Investigation
3. Waiting for Employer Response (Likely largely varient and higher chance of being LONG duration
4. Waiting on Arbitration Scheduling ( Can be lengthy)
- Meetings inbetween any stages

SORT DATA BY IMPACT LEVEL:
VOLUME  OF GRIEVANCE TYPE * AVERAGE DURATION IN DAYS * 10% = IMPACT LEVEL (WHERE WE CAN SAVE THE MOST TIME!)
SORT BY HIGHEST IMPACT LEVEL FIRST
"""
### HYPOTHETIS THE FASTER THAT A GRIEVANCE CAN BE RESOLVED THE BETTER IT IS FOR THE MEMEBRS AND THE UNION AS A WHOLE
import matplotlib.pyplot as plt
import pandas as pd
from pypalettes import load_cmap

import matplotlib.pyplot as plt
import pandas as pd
from pypalettes import load_cmap

def remove_borders(fig=None, remove_ticks=False):
    """
    Remove borders (spines/frame) from a figure's axes.
    If fig is None, apply to all open figures.
    Set remove_ticks=True to also remove tick marks and labels.
    """
    figs = [plt.figure(num) for num in plt.get_fignums()] if fig is None else [fig]
    for f in figs:
        for ax in f.axes:
            # hide all spines
            for spine in ax.spines.values():
                spine.set_visible(False)
            # remove the axis frame/background edge
            ax.set_frame_on(False)
            if remove_ticks:
                ax.tick_params(left=False, right=False, top=False, bottom=False,
                               labelleft=False, labelright=False, labeltop=False, labelbottom=False)


plt.close('all')  # Close all previous figures
# Define a function to apply the theme
def apply_theme():
    plt.style.use('default')  # Revert to default style
    plt.rcParams.update({
        'font.size': 12,
        'axes.titlesize': 16,
        'axes.labelsize': 14,
        'xtick.labelsize': 12,
        'ytick.labelsize': 12,
        'legend.fontsize': 12,
        'figure.titlesize': 18,
        'axes.titleweight': 'bold',
        'axes.labelweight': 'bold'
    })

# Simple color palette
#colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', '#8c564b']

# Apply the theme
apply_theme()
# Load the colormap
cmap = load_cmap("gligar") # or #X108
colors = cmap.colors  # Select first 6 colors in reverse order

# Apply the theme
apply_theme()

# Grievance data
grievance_data = {
    "Disciplinary": {
        "volume": 56,
        "Filing": 18,
        "Employer Response": 42,
        "Resolve or Arbitration": 15    # 9% × 165 days
    },
    "Collective Bargaining Agreement": {
        "volume": 28,
        "Filing": 22,
        "Employer Response": 58,
        "Resolve or Arbitration": 11    # 5% × 225 days
    },
    "Management Rights": {
        "volume": 19,
        "Filing": 28,
        "Employer Response": 65,
        "Resolve or Arbitration": 10    # 4% × 245 days
    },
    "Health & Safety": {
        "volume": 10,
        "Filing": 12,
        "Employer Response": 38,
        "Resolve or Arbitration": 13    # 7% × 180 days
    },
    "Discrimination & Harassment": {
        "volume": 8,
        "Filing": 30,
        "Employer Response": 75,
        "Resolve or Arbitration": 17    # 6% × 285 days
    },
    "Past Practice": {
        "volume": 5,
        "Filing": 28,
        "Employer Response": 70,
        "Resolve or Arbitration": 8     # 3% × 270 days
    }
}

# Calculate impact levels
impact_levels = {}
for grievance_type, data in grievance_data.items():
    total_duration = data["Filing"] + data["Employer Response"] + data["Resolve or Arbitration"]
    impact_level = data["volume"] * total_duration * 0.1
    impact_levels[grievance_type] = impact_level

# Sort by impact level
sorted_impact = dict(sorted(impact_levels.items(), key=lambda item: item[1], reverse=False))
print(sorted_impact)
# Prepare data for stacked bar chart
stages = ["Filing", "Employer Response", "Resolve or Arbitration"]
sorted_grievance_types = list(sorted_impact.keys())
stage_data_sorted = {stage: [grievance_data[grievance][stage] for grievance in sorted_grievance_types] for stage in stages}
df_sorted = pd.DataFrame(stage_data_sorted, index=sorted_grievance_types)

# Create subplots for side-by-side charts
fig, axes = plt.subplots(1, 2, figsize=(30, 8), gridspec_kw={'width_ratios': [2, 1]})

# add a larger overall title and leave room at the top
fig.suptitle('Grievance by Type, Sorted by Impact Level', fontsize=22, fontweight='bold', y=0.98)

# ensure subplots don't overlap the suptitle
plt.tight_layout(rect=[0, 0, 1, 0.94])

# Horizontal stacked bar chart for grievance stages
df_sorted.plot(kind='barh', stacked=True, ax=axes[0], color=colors[:3], width=0.8)
axes[0].set_xlabel('Duration (Days)')
#axes[0].set_ylabel('Grievance Types')
axes[0].set_title('Stages of Grievances')

# Bar chart for grievance volumes
volumes = [grievance_data[grievance]['volume'] for grievance in sorted_grievance_types]
axes[1].barh(sorted_grievance_types, volumes, color=colors[10], height=0.8)
axes[1].set_xlabel('Volume')
axes[1].set_title('Volume of Grievances')

# Adjust layout
plt.tight_layout()
remove_borders()
plt.show()

# Prepare data for Pareto chart using impact values
sorted_impact_items = sorted(impact_levels.items(), key=lambda x: x[1], reverse=True)
grievance_types_pareto = [item[0] for item in sorted_impact_items]
impact_values_pareto = [item[1] for item in sorted_impact_items]
cumulative_percentage = [sum(impact_values_pareto[:i + 1]) / sum(impact_values_pareto) * 100 for i in range(len(impact_values_pareto))]

# Create a color list based on the 80% cumulative threshold
threshold = 80.33
colors_pareto = [colors[7] if cumulative_percentage[i] > threshold else colors[4] for i in range(len(cumulative_percentage))]

### +++++++++++++++++++++ PARETO CHART WITH BOXED ALTERNATING LABELS +++++++++++++++++++++ ###

# Add alternating x-axis labels below the Pareto bars for readability##
# python
# Pareto chart with boxed alternating labels and arrows to each bar
fig, ax1 = plt.subplots(figsize=(15, 8))
ax1.set_axisbelow(False)

# numeric x positions for reliable annotation
x_pos = list(range(len(grievance_types_pareto)))

# bars drawn at numeric positions
bars = ax1.bar(x_pos, impact_values_pareto, color=colors_pareto, zorder=2)
ax1.set_ylabel('Impact Value', color=colors[7])
ax1.tick_params(axis='y', labelcolor=colors[7])
ax1.set_title('Where Most Potential Time Savings Can Be Made')

# hide default tick labels (we'll draw boxed custom labels)
ax1.set_xticks(x_pos)
ax1.set_xticklabels([''] * len(x_pos))

# alternating offsets (axis fraction coordinates) and boxed labels + arrows
top_offset = -0.04
bottom_offset = -0.08
for i, (x, label) in enumerate(zip(x_pos, grievance_types_pareto)):
    y_text = top_offset if i % 2 == 0 else bottom_offset

    # draw boxed label (text coordinates: data x, axis y fraction)
    ax1.text(x, y_text, label, transform=ax1.get_xaxis_transform(),
             ha='center', va='top', rotation=0,
             bbox=dict(boxstyle='round,pad=0.3', facecolor='white',
                       edgecolor='gray', linewidth=0.8, alpha=0.95))

    # arrow from the boxed label (axis fraction) to the top of the bar (data coordinates)
    bar_height = impact_values_pareto[i]
    ax1.annotate('', xy=(x, bars[i].get_y()), xycoords='data',
                 xytext=(x, y_text), textcoords=ax1.get_xaxis_transform(),
                 arrowprops=dict(arrowstyle='->', color='gray', linewidth=1.5,
                                 shrinkA=4, shrinkB=6))

# Make room for labels
fig.subplots_adjust(bottom=0.08)

# twin axis for cumulative percentage (use numeric x positions)
ax2 = ax1.twinx()
ax2.set_zorder(ax1.get_zorder() + 1)
ax2.patch.set_alpha(0.0)

ax2.plot(x_pos, cumulative_percentage, color=colors[8], marker='o',
         linestyle='-', linewidth=3, zorder=10, markerfacecolor=colors[7],
         markeredgewidth=2, markersize=8)
ax2.set_ylabel('Cumulative Percentage (%)', color=colors[7])
ax2.tick_params(axis='y', labelcolor=colors[7])
ax2.axhline(80, color=colors[8], linestyle='-', linewidth=2, zorder=10)

# keep bars visible above grid/axes
for bar in bars:
    bar.set_zorder(2)
    bar.set_alpha(1.0)

fig.canvas.draw()
plt.tight_layout()
remove_borders()
plt.show()