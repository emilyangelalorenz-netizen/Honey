import matplotlib.pyplot as plt
import pandas as pd

# Set a clean style for all graphs
plt.style.use('seaborn-v0_8-muted') 

# 1. Get and Clean Data
df = pd.read_csv('honey1997.csv')
df['Value'] = df['Value'].str.replace(',', '')
df['Value'] = pd.to_numeric(df['Value'], errors='coerce')
df = df.dropna(subset=['Value'])

# 2. Categorize States
unique_states = df['State'].unique()
state_totals = df.groupby('State')['Value'].sum().sort_values(ascending=False)

third = len(state_totals) // 3
large_states = state_totals.index[:third]
mid_states = state_totals.index[third:2*third]
small_states = state_totals.index[2*third:]

# 3. Personalized Plotting Function
def plot_group(state_list, title, line_color):
    plt.figure(figsize=(10, 5))
    # Using a "Honey" palette
    for state in state_list:
        data = df[df['State'] == state].groupby('Year')['Value'].sum()
        plt.plot(data.index, data.values, label=state, linewidth=2, marker='.')
    
    plt.title(title, fontsize=14, fontweight='bold', color='#4d3319')
    plt.xlabel("Year", fontsize=10)
    plt.ylabel("Pounds of Honey", fontsize=10)
    plt.grid(axis='y', linestyle='--', alpha=0.7) # Added grid for readability
    plt.legend(loc='upper left', bbox_to_anchor=(1, 1), fontsize='small')
    plt.tight_layout()
    plt.show()

# --- RUN THE PERSONALIZED GRAPHS ---

# Line Graphs with Custom Colors
plot_group(large_states, " Top Tier Honey Producers", '#d4af37') # Gold
plot_group(mid_states, " Mid-Tier Honey Producers", '#ed9121')   # Carrot Orange
plot_group(small_states, " Small Scale Honey Producers", '#ffcc33') # Sunglow

# Total Production Bar Chart (Personalized "Honey" Bar)
unique_years = sorted(df['Year'].unique())
yearly_totals = df.groupby('Year')['Value'].sum()

plt.figure(figsize=(9, 5))
plt.bar(yearly_totals.index, yearly_totals.values, color='#FFB300', edgecolor='#8D6E63', linewidth=1.2)
plt.title("Total U.S. Honey Production by Year", fontsize=15, color='#3E2723')
plt.xlabel("Year")
plt.ylabel("Total Pounds")
plt.gca().set_facecolor('#FFFDE7') # Light yellow background for the "Honey" feel
plt.tight_layout()
plt.show()