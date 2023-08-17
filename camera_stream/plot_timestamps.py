import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime


csv_file_path = "/home/ubuntu/Projects/av-streamer/results/receiver_stats.csv"
df = pd.read_csv(csv_file_path)


df["Frame Download Time"] = df["Frame Download Time"].apply(lambda x: datetime.fromtimestamp(x))
df["Ideal Playback Time"] = df["Ideal Playback Time"].apply(lambda x: datetime.fromtimestamp(x))


plt.figure(figsize=(10, 6))
plt.plot(df["Frame Number"], df["Frame Download Time"], label="Frame Download Time", linestyle='-', color='green')
plt.plot(df["Frame Number"], df["Ideal Playback Time"], label="Ideal Playback Time", linestyle='--', color='orange')
plt.xlabel("Frame Number")
plt.ylabel("Time")
plt.title("Frame Download Time & Ideal Playback Time vs Frame Number")
plt.legend()
plt.grid(True)

plt.gca().yaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter("%H:%M:%S"))

plt.savefig("/home/ubuntu/Projects/av-streamer/results/receiver_stats.png")
