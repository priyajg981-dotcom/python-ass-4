# air_quality_analysis.py

# ============================
# Task 0: Import Libraries
# ============================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ============================
# Task 1: Data Acquisition & Loading
# ============================
# Replace 'air_quality.csv' with your actual CSV file path
df = pd.read_csv('air_quality.csv')

print("=== Head of Data ===")
print(df.head())

print("\n=== Data Info ===")
df.info()

print("\n=== Descriptive Statistics ===")
print(df.describe())

# ============================
# Task 2: Data Cleaning & Processing
# ============================
# Handle missing values (drop rows with NaN)
df = df.dropna()

# Convert 'Date' column to datetime
df['Date'] = pd.to_datetime(df['Date'])

# Select relevant columns
df = df[['Date', 'PM2.5', 'PM10', 'AQI', 'NO2', 'SO2']]

print("\n=== Cleaned Data ===")
print(df.head())

# ============================
# Task 3: Statistical Analysis using NumPy
# ============================

# Daily average PM2.5 and PM10
daily_avg = df.groupby('Date')[['PM2.5', 'PM10']].mean()
print("\n=== Daily Averages ===")
print(daily_avg.head())

# Monthly average PM2.5 and PM10
df['Month'] = df['Date'].dt.month
monthly_avg = df.groupby('Month')[['PM2.5', 'PM10']].mean()
print("\n=== Monthly Averages ===")
print(monthly_avg)

# Min, Max, Std of AQI
aqi_stats = {
    'min_AQI': np.min(df['AQI']),
    'max_AQI': np.max(df['AQI']),
    'std_AQI': np.std(df['AQI'])
}
print("\n=== AQI Statistics ===")
print(aqi_stats)

# Top 5 pollution peaks
peaks = df.nlargest(5, 'AQI')
print("\n=== Pollution Peaks ===")
print(peaks)

# ============================
# Task 4: Visualization using Matplotlib
# ============================

# Line chart: Daily AQI trend
plt.figure(figsize=(10,5))
plt.plot(df['Date'], df['AQI'], color='red', label='AQI')
plt.title('Daily AQI Trend')
plt.xlabel('Date')
plt.ylabel('AQI')
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('daily_aqi_trend.png')
plt.show()

# Bar chart: Monthly average PM2.5
plt.figure(figsize=(8,5))
plt.bar(monthly_avg.index, monthly_avg['PM2.5'], color='blue')
plt.title('Monthly Average PM2.5')
plt.xlabel('Month')
plt.ylabel('PM2.5')
plt.savefig('monthly_pm25.png')
plt.show()

# Scatter plot: PM2.5 vs PM10
plt.figure(figsize=(8,5))
plt.scatter(df['PM2.5'], df['PM10'], alpha=0.5, color='green')
plt.title('PM2.5 vs PM10 Concentration')
plt.xlabel('PM2.5')
plt.ylabel('PM10')
plt.savefig('pm25_vs_pm10.png')
plt.show()

# Subplot: Daily AQI and PM2.5
fig, axs = plt.subplots(2,1, figsize=(10,8))
axs[0].plot(df['Date'], df['AQI'], color='red', label='AQI')
axs[0].set_title('Daily AQI')
axs[1].plot(df['Date'], df['PM2.5'], color='blue', label='PM2.5')
axs[1].set_title('Daily PM2.5')
for ax in axs:
    ax.set_xlabel('Date')
    ax.set_ylabel('Value')
    ax.legend()
plt.tight_layout()
plt.savefig('subplot_aqi_pm25.png')
plt.show()

# ============================
# Task 5: Grouping & Aggregation
# ============================

# Define seasons
def get_season(month):
    if month in [12,1,2]:
        return 'Winter'
    elif month in [3,4,5,6]:
        return 'Summer'
    else:
        return 'Monsoon'

df['Season'] = df['Month'].apply(get_season)

# Group by month
monthly_summary = df.groupby('Month')[['AQI','PM2.5','PM10']].mean()
print("\n=== Monthly Summary ===")
print(monthly_summary)

# Group by season
seasonal_summary = df.groupby('Season')[['AQI','PM2.5','PM10']].mean()
print("\n=== Seasonal Summary ===")
print(seasonal_summary)

# ============================
# End of File
# ============================
