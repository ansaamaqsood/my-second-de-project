import requests
import psycopg2
import pandas as pd

# ============================================
# Step 1 — fetch data of multiple cities
# ============================================

cities = ["Karachi", "Lahore", "Islamabad", "Peshawar", "Quetta"]
weather_data = []

for city in cities:
    url = f"https://wttr.in/{city}?format=j1"
    response = requests.get(url)
    data = response.json()
    
    temp = data["current_condition"][0]["temp_C"]
    humidity = data["current_condition"][0]["humidity"]
    weather = data["current_condition"][0]["weatherDesc"][0]["value"]
    
    weather_data.append({
        "city": city,
        "temperature": int(temp),
        "humidity": int(humidity),
        "weather_desc": weather
    })
    print(f"{city} data founded")

print("\n=== ALL CITIES DATA ===")
df = pd.DataFrame(weather_data)
print(df)


# ============================================
# Step 2 — Save in PostgreSQL 
# ============================================

conn = psycopg2.connect(
    host="localhost",
    database="de_practice",
    user="postgres",
    password="postgres123"
)
cursor = conn.cursor()

for row in weather_data:
    cursor.execute("""
        INSERT INTO weather (city, temperature, humidity, weather_desc)
        VALUES (%s, %s, %s, %s)
    """, (row["city"], row["temperature"], row["humidity"], row["weather_desc"]))

conn.commit()
print("\n=== data saved in POSTGRESQL ===")

# ============================================
# Step 3 — Analyze the data
# ============================================

# Hottest city
print("\n=== HOTTEST CITY ===")
print(df.loc[df["temperature"].idxmax(), "city"],
      df["temperature"].max(), "°C")

# Coldest city
print("\n=== COLDEST CITY ===")
print(df.loc[df["temperature"].idxmin(), "city"],
      df["temperature"].min(), "°C")

# Average temperature
print("\n=== AVERAGE TEMPERATURE ===")
print(df["temperature"].mean(), "°C")

# Save to CSV
df.to_csv("weather_report.csv", index=False)
print("\n=== CSV FILE SAVED! ===")

cursor.close()
conn.close()