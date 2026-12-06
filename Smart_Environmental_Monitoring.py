
import random
import pandas as pd
import matplotlib.pyplot as plt

# Smart Environmental Monitoring System

readings = []

print("SMART ENVIRONMENTAL MONITORING SYSTEM")

# Simulate sensor readings
for i in range(10):

    temperature = round(random.uniform(20, 40), 2)
    humidity = round(random.uniform(30, 90), 2)

    if temperature > 35 or humidity > 80:
        status = "Warning"
    else:
        status = "Normal"

    readings.append({
        "Reading": i + 1,
        "Temperature": temperature,
        "Humidity": humidity,
        "Status": status
    })

# Store data
df = pd.DataFrame(readings)
df.to_csv("environment_data.csv", index=False)

# Display sensor readings
print("\nSensor Readings:")
print(df.to_string(index=False))

# Calculate summary
print("\nMONITORING DASHBOARD")
print("Total Readings:", len(df))
print("Average Temperature:", round(df["Temperature"].mean(), 2))
print("Average Humidity:", round(df["Humidity"].mean(), 2))
print("Normal Readings:", (df["Status"] == "Normal").sum())
print("Warning Readings:", (df["Status"] == "Warning").sum())

# Temperature Graph
plt.figure(figsize=(8, 4))
plt.plot(df["Reading"], df["Temperature"], marker="o")
plt.title("Temperature Monitoring")
plt.xlabel("Reading")
plt.ylabel("Temperature (C)")
plt.grid(True)
plt.savefig("temperature_graph.png")
plt.show()

# Humidity Graph
plt.figure(figsize=(8, 4))
plt.plot(df["Reading"], df["Humidity"], marker="o")
plt.title("Humidity Monitoring")
plt.xlabel("Reading")
plt.ylabel("Humidity (%)")
plt.grid(True)
plt.savefig("humidity_graph.png")
plt.show()

print("\nMonitoring Completed!")
