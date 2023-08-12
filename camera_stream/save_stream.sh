#!/bin/bash

timestamp=$(date +%Y_%m_%d_%H_%M_%S)

while true; do
    ffmpeg -i rtsp://15.181.49.210:8554/mystream -c:v copy -c:a copy "saved-video_${timestamp}.mp4"
    echo "Stream playback stopped. Waiting to reconnect..."
    sleep 0.01  # Add a delay before attempting to reconnect
done
