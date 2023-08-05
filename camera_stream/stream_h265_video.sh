#!/bin/bash

input_file="../../camera_data_analysis/videos_day4_bag0_cam_f/output_h265.mp4"
output_url="rtsp://15.181.49.210:8554/mystream"

ffmpeg -re -i "$input_file" -c copy -f rtsp "$output_url"

