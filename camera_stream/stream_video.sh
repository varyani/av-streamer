#!/bin/bash

# Check if a video name was provided as a command-line argument
if [ "$#" -ne 1 ]; then
    echo "Usage: $0 input_file"
    exit 1
fi

input_file="$1"
output_url="rtsp://15.181.49.210:8554/mystream"

ffmpeg -re -i "$input_file" -c copy -f rtsp "$output_url"
