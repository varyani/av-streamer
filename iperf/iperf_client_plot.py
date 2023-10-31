import re
import matplotlib.pyplot as plt

# Specify the input text file
text_file = "iperf-tmobile-loop3-client-exp3.txt"

# Read the data from the text file
with open(text_file, "r") as file:
    iperf_data = file.read()

# Extract the base name of the text file without the extension
base_name = text_file.split('.')[0]

# Define a regular expression to extract the last part of the interval and bitrates
interval_pattern = r'\[\s*\d+\]\s+\d+\.\d+-\d+\.\d+\s+sec\s+\d+\.\d+\s+MBytes\s+(\d+\.\d+)\s+Mbits/sec'

# Initialize lists to store bitrates
bitrates = []

# Find all matches in the data
matches = re.findall(interval_pattern, iperf_data)

# Extract and format the data
for rate in matches:
    bitrates.append(float(rate))

# Generate x-axis labels as placeholders
intervals = [f'{i+1}' for i in range(len(bitrates))]

# Plot the data
plt.figure(figsize=(12, 6))
plt.plot(intervals, bitrates, marker='o', linestyle='-')
plt.title("iperf Bitrate Over Time")
plt.xlabel("Time Interval")
plt.ylabel("Bitrate (Mbits/sec)")

# Adjust the x-axis labels to skip some for better readability
skip_n = 10
plt.xticks(range(0, len(intervals), skip_n), intervals[::skip_n], rotation=45)
plt.grid(True)

# Save the plot as a PNG image using the base name of the text file
png_file = f"{base_name}.png"
plt.tight_layout()
plt.savefig(png_file)

# Show the plot (optional)
plt.show()
