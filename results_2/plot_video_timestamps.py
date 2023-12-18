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

df["Actual Playback Time"] = df["Actual Playback Time"].apply(lambda x: datetime.fromtimestamp(x))
df["Ideal Playback Time"] = df["Ideal Playback Time"].apply(lambda x: datetime.fromtimestamp(x))

plt.figure(figsize=(10, 6))
plt.plot(df["Frame Number"], df["Actual Playback Time"], label="Actual Playback Time", linestyle='-', color='green')
plt.plot(df["Frame Number"], df["Ideal Playback Time"], label="Ideal Playback Time", linestyle='--', color='orange')
plt.xlabel("Frame Number")
plt.ylabel("Time")
plt.title("Actual & Ideal Playback Time vs Frame Number")
plt.legend()
plt.grid(True)

plt.gca().yaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter("%H:%M:%S"))

png_file_name = csv_file_name.replace(".csv", ".png")

plt.savefig(png_file_name)
print(f"Saved figure as '{png_file_name}'")

