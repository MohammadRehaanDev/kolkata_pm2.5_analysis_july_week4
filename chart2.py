import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

df = pd.read_csv('data/kolkata_pm25_data.csv')

df['Timestamp'] = pd.to_datetime(df['Timestamp'])
df['Hour'] = df['Timestamp'].dt.hour
diurnal_avg = df.groupby('Hour')['Value_ug_m3'].mean().reset_index()

# CHART 2: CHECKING DIURNAL RHYTHM

plt.figure(figsize=(11, 5.5))

plt.plot(diurnal_avg['Hour'], diurnal_avg['Value_ug_m3'], 
         color='#C53030', marker='o', linewidth=2.5, markersize=5, label='Hourly Mean PM2.5')
plt.fill_between(diurnal_avg['Hour'], diurnal_avg['Value_ug_m3'], color='#FEB2B2', alpha=0.3)

plt.title('Average Daily PM2.5 Diurnal Cycle (00:00 to 23:00)', fontsize=13, fontweight='bold', pad=14)
plt.xlabel('Hour of Day', fontsize=11, labelpad=8)
plt.ylabel('Average PM2.5 Concentration (µg/m³)', fontsize=11, labelpad=8)
plt.xticks(range(0, 24, 2), [f'{h:02d}:00' for h in range(0, 24, 2)])
plt.ylim(0, 105)  

midday_val = diurnal_avg.loc[diurnal_avg['Hour'] == 12, 'Value_ug_m3'].values[0]
evening_val = diurnal_avg.loc[diurnal_avg['Hour'] == 19, 'Value_ug_m3'].values[0]

#Annotaate Peak and Trough
plt.annotate(f'Midday Peak (~{midday_val:.1f} µg/m³)', 
             xy=(12, midday_val), 
             xytext=(7.5, 96),
             arrowprops=dict(facecolor='#C53030', edgecolor='#C53030', shrink=0.08, width=1.2, headwidth=6),
             fontsize=10.5, fontweight='bold', color='#9B2C2C')


plt.annotate(f'Evening Trough (~{evening_val:.1f} µg/m³)', 
             xy=(19, evening_val), 
             xytext=(14.5, 25),
             arrowprops=dict(facecolor='#2F855A', edgecolor='#2F855A', shrink=0.08, width=1.2, headwidth=6),
             fontsize=10.5, fontweight='bold', color='#22543D')

plt.tight_layout()
plt.savefig('kolkata_diurnal_cycle_final.png', dpi=300)
plt.show()