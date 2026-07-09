import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime, timedelta

# Project timeline data
tasks = [
    {'Task': 'Review 1: Title Approval, Data Cleaning', 'Start': '2024-01-15', 'Duration': 14},
    {'Task': 'Review 2: Comparative Model Analysis (4 models)', 'Start': '2024-01-29', 'Duration': 21},
    {'Task': 'Review 3: Stacked Ensemble', 'Start': '2024-02-19', 'Duration': 14},
    {'Task': 'Risk Segmentation & Recommendations', 'Start': '2024-03-05', 'Duration': 10}
]

# Create DataFrame
df = pd.DataFrame(tasks)
df['Start'] = pd.to_datetime(df['Start'])
df['End'] = df['Start'] + pd.to_timedelta(df['Duration'], unit='D')

# Create Gantt chart
fig, ax = plt.subplots(figsize=(12, 6))

# Plot bars
for i, task in df.iterrows():
    ax.barh(i, task['Duration'], left=task['Start'], height=0.6, 
            alpha=0.8, color=plt.cm.Set3(i))

# Formatting
ax.set_yticks(range(len(df)))
ax.set_yticklabels(df['Task'])
ax.set_xlabel('Timeline')
ax.set_title('Customer Churn Analysis Project - Gantt Chart')

# Format x-axis
ax.tick_params(axis='x', rotation=45)
plt.tight_layout()
plt.show()

# Print timeline summary
print("Project Timeline Summary:")
for _, row in df.iterrows():
    print(f"{row['Task']}: {row['Start'].strftime('%Y-%m-%d')} to {row['End'].strftime('%Y-%m-%d')}")