import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

df = pd.read_csv('data/kolkata_pm25_data.csv')

df['Timestamp'] = pd.to_datetime(df['Timestamp'])
df = df.sort_values('Timestamp').reset_index(drop=True)

# 24-Hour Rolling Average & Extract Hour
df['Rolling_24h'] = df['Value_ug_m3'].rolling(window=24, min_periods=1).mean()
df['Hour'] = df['Timestamp'].dt.hour
diurnal_avg = df.groupby('Hour')['Value_ug_m3'].mean().reset_index()

# CHART 1: 7-Day Timeline + 24-Hour Rolling Average

plt.figure(figsize=(12, 6))


plt.plot(df['Timestamp'], df['Value_ug_m3'], color='#E53E3E', alpha=0.4, linewidth=1.2, label='Hourly PM2.5')

plt.plot(df['Timestamp'], df['Rolling_24h'], color='#2B6CB0', linewidth=2.5, label='24-Hour Rolling Avg')

plt.axhline(60, color='#DD6B20', linestyle='--', linewidth=1.2, label='NAAQS Daily Standard (60 µg/m³)')
plt.axhline(15, color='#319795', linestyle=':', linewidth=1.2, label='WHO 24h Guideline (15 µg/m³)')

plt.title('Hourly PM2.5 Levels & 24h Trend - Kolkata Central Monitoring Station', fontsize=13, fontweight='bold', pad=12)
plt.xlabel('Timestamp', fontsize=11)
plt.ylabel('PM2.5 Concentration (µg/m³)', fontsize=11)
plt.legend(loc='upper right', frameon=True)
plt.tight_layout()
plt.savefig('kolkata_7day_trend.png', dpi=300)
plt.show()
