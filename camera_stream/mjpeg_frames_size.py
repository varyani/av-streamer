import pandas as pd
import os

# Read CSV file
csv_file = "camera_stream/exp3_size.csv"
df = pd.read_csv(csv_file)

# Define directory name
directory_name = "mjpeg_video_frame_size"

# Define the output directory
output_directory = f"/media/nitin/nitin/extracted/{directory_name}"

# Create the directory if it doesn't exist
os.makedirs(output_directory, exist_ok=True)

# Initialize file counter
file_counter = 1

# Iterate over each row in the DataFrame
for index, row in df.iterrows():
    # Get frame size
    frame_size = row['frame_size(bytes)']

    # Create file path
    file_path = os.path.join(output_directory, f"frame1_{file_counter:02d}.txt")

    # Create file with frame size
    with open(file_path, 'wb') as f:
        f.write(b'\x00' * frame_size)  # Writing dummy data of size frame_size
        f.write(b'\x01')
    # Increment file counter
    file_counter += 1

print("Files created successfully.")
