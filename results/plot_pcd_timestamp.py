import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime
import sys

if len(sys.argv) != 2:
    print("Usage: python3 script.py <csv_file_name>")
    sys.exit(1)

csv_file_name = sys.argv[1]

try:
    df = pd.read_csv(csv_file_name)
except FileNotFoundError:
    print(f"File '{csv_file_name}' not found.")
    sys.exit(1)

df["point_cloud_number"] = df["File Name"].str.extract(r'(\d+)\.pcd$').astype(int)
df["Actual Display Time"] = df["Actual Display Time"].apply(lambda x: datetime.fromtimestamp(x))
df["Ideal Display Time"] = df["Ideal Display Time"].apply(lambda x: datetime.fromtimestamp(x))

plt.figure(figsize=(10, 6))
plt.plot(df["point_cloud_number"], df["Actual Display Time"], label="Actual Display Time", linestyle='-', color='green')
plt.plot(df["point_cloud_number"], df["Ideal Display Time"], label="Ideal Display Time", linestyle='--', color='orange')
plt.xlabel("point_cloud_number")
plt.ylabel("Time")
plt.title("Actual & Ideal Display Time vs point_cloud_number")
plt.legend()
plt.grid(True)

plt.gca().yaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter("%H:%M:%S"))

png_file_name = csv_file_name.replace(".csv", ".png")

plt.savefig(png_file_name)
print(f"Saved figure as '{png_file_name}'")
