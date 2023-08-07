#!/bin/bash

input_dir="../../camera_data_analysis/videos_day4_bag0_cam_f/"
output_url="rtsp://15.181.49.210:8554/mystream"

if [[ $# -ne 2 ]]; then
  echo "Usage: $0 <video_format> <transport_protocol>"
  echo "Supported video formats: h264, h265, mjpeg"
  echo "Supported transport protocols: udp, tcp"
  exit 1
fi

# Set input file based on video format
case $1 in
  h264)
    input_file="${input_dir}output_h264.mp4"
    ;;
  h265)
    input_file="${input_dir}output_h265.mp4"
    ;;
  mjpeg)
    input_file="${input_dir}output_mjpeg.avi"
    ;;
  *)
    echo "Invalid video format. Supported formats: h264, h265, mjpeg"
    exit 1
    ;;
esac

# Check if the transport protocol is valid
if [[ $2 != "udp" && $2 != "tcp" ]]; then
  echo "Invalid transport protocol. Supported protocols: udp, tcp"
  exit 1
fi

ffmpeg -re -i "$input_file" -c copy -rtsp_transport "$2" -f rtsp "$output_url"
