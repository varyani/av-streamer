import re
import csv
import pandas as pd

# File path for the timestamps file
timestamps_file_path = "/home/nitin/av-streamer/results_client/loop2/timestamps_loop2_exp1.txt"

# File path for the CSV file
csv_file_path = "/home/nitin/av-streamer/results/tmobile-loop2/video_receiver_stats_01.csv"

# File path for the FFmpeg output file
ffmpeg_output_file_path = "/home/nitin/av-streamer/results_client/loop2/command_1.txt"

# Define a regular expression to match the Start Time in the first entry of the timestamps file
start_time_regex = r"Start Time: (\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})"

# Initialize variables to store the Start Time, frame data, and FFmpeg data
start_time = None
frame_numbers = []
frame_available_times = []
frame_time_pairs = []

# Read the timestamps file and search for the Start Time
with open(timestamps_file_path, 'r') as timestamps_file:
    text = timestamps_file.read()
    start_time_match = re.search(start_time_regex, text)
    if start_time_match:
        start_time = start_time_match.group(1)

# Extract frame numbers and frame available times from the CSV file
with open(csv_file_path, newline='') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        frame_number = int(row['Frame Number'])
        frame_time = float(row['Frame Available Time'])
        frame_numbers.append(frame_number)
        frame_available_times.append(frame_time)

# Read FFmpeg output from the file
with open(ffmpeg_output_file_path, 'r') as ffmpeg_output_file:
    ffmpeg_output = ffmpeg_output_file.read()

# Define regular expressions to match frame and time information in FFmpeg output
frame_regex = r"frame=\s+(\d+)\s+fps"
time_regex = r"time=(-?[\d:.]+)"


# Find all matches for frame and time information
frame_matches = re.findall(frame_regex, ffmpeg_output)
time_matches = re.findall(time_regex, ffmpeg_output)
reduced_frame_matches = [str(int(frame) - 1) for frame in frame_matches]

# Zip the matches together to get frame numbers and corresponding times
frame_time_pairs = list(zip(frame_matches, time_matches))

# Print the extracted data
print(f"Start Time: {start_time}")

# Create a DataFrame with columns 'Frame Number' and 'Frame Available Time'
csv_df = pd.DataFrame({'Frame Number': frame_numbers, 'Frame Available Time': frame_available_times})

# Create a DataFrame with columns 'Frame Number' and 'Time'
ffmpeg_df = pd.DataFrame({'Frame Number': reduced_frame_matches, 'Time': time_matches})


ffmpeg_df['Frame Number'] = ffmpeg_df['Frame Number'].astype(int)

# Convert 'Start Time' to pandas datetime format
start_time = pd.to_datetime(start_time)

# Extract the time part from 'FFmpeg["time"]'
ffmpeg_df['Time'] = pd.to_timedelta(ffmpeg_df['Time'])

# Combine the date part of 'Start Time' with the time extracted from 'FFmpeg["time"]'
ffmpeg_df['Time'] = start_time + ffmpeg_df['Time']


# Merge the DataFrames based on the 'Frame Number' column
combined_df = csv_df.merge(ffmpeg_df, on='Frame Number', how='left')

pass