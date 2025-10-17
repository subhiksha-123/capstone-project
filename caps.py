import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ---------------------------
# STEP 1: Auto-create CSV file if not found
# ---------------------------

csv_path = "weather.csv"

if not os.path.exists(csv_path):
    print("⚙ Creating sample 'weather.csv' file...")

    np.random.seed(42)  # for reproducibility

    # Generate 30 days of sample weather data
    dates = pd.date_range(start="2024-01-01", periods=30, freq="D")
    temperatures = np.random.uniform(20, 35, size=30).round(1)
    wind_speeds = np.random.uniform(5, 25, size=30).round(1)
    weather_conditions = np.random.choice(
        ["Sunny", "Cloudy", "Rainy", "Stormy"], size=30
    )

    df = pd.DataFrame({
        "Date": dates,
        "Temperature": temperatures,
        "WindSpeed": wind_speeds,
        "Weather": weather_conditions
    })

    df.to_csv(csv_path, index=False)
    print("✅ 'weather.csv' created successfully!")
else:
    print("📁 'weather.csv' already exists, loading it...")

# ---------------------------
# STEP 2: Load and process data
# ---------------------------

data = pd.read_csv(csv_path)
data["Date"] = pd.to_datetime(data["Date"], errors="coerce")
data.set_index("Date", inplace=True)

# ---------------------------
# STEP 3: Basic analysis
# ---------------------------

print("\n📊 Summary Statistics:")
print(data.describe())

print("\n🌤 Weather Frequency:")
print(data["Weather"].value_counts())

mean_temp = data["Temperature"].mean()
print(f"\n🌡 Mean Temperature: {mean_temp:.2f} °C")

# ---------------------------
# STEP 4: Visualizations
# ---------------------------

# Temperature over time
plt.figure(figsize=(12, 6))
plt.plot(data.index, data["Temperature"], marker="o", color="teal")
plt.title("Temperature Variation Over Time")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.grid(True)
plt.tight_layout()
plt.show()

# Weather condition pie chart
weather_counts = data["Weather"].value_counts()
plt.figure(figsize=(8, 8))
plt.pie(weather_counts.values, labels=weather_counts.index, autopct="%1.1f%%", startangle=140)
plt.title("Weather Conditions Distribution")
plt.show()

# Wind speed histogram
plt.figure(figsize=(10, 5))
sns.histplot(data["WindSpeed"], kde=True, color="coral")
plt.title("Wind Speed Distribution")
plt.xlabel("Wind Speed (km/h)")
plt.tight_layout()
plt.show()
