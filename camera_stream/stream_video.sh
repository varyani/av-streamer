#!/bin/bash

if [[ $# -ne 3 ]]; then
  echo "Usage: $0 <directory_name> <video_format> <transport_protocol>"
  echo "example: ./stream_video.sh drive_mn_2022-08-18-12-25-35_0_merged_videos_fl_f_fr h264 tcp"
  echo "Supported video formats: h264, h265, mjpeg"
  echo "Supported transport protocols: udp, tcp"
  exit 1
fi

directory_name="$1"
input_dir="/media/nitin/nitin/extracted/Day4/WinonaToMinneapolis/$directory_name"
output_url="rtsp://15.181.49.210:8554/mystream"

case $2 in
  h264)
    input_file="${input_dir}/output_h264.mp4"
    ;;
  h265)
    input_file="${input_dir}/output_h265.mp4"
    ;;
  mjpeg)
    input_file="${input_dir}/output_mjpeg.avi"
    ;;
  *)
    echo "Invalid video format. Supported formats: h264, h265, mjpeg"
    exit 1
    ;;
esac

if [[ $3 != "udp" && $3 != "tcp" ]]; then
  echo "Invalid transport protocol. Supported protocols: udp, tcp"
  exit 1
fi


log_file="../results_client/timestamps.txt"

echo "Bash command: $0 $1 $2 $3" >> "$log_file"
echo "FFmpeg Command: ffmpeg -re -i \"$input_file\" -c copy -rtsp_transport \"$3\" -f rtsp \"$output_url\"" >> "$log_file"

start_time=$(date +"%Y-%m-%d %H:%M:%S")
echo "Start Time: $start_time" >> "$log_file"
#ffmpeg -re -i "$input_file" -c copy -rtsp_transport "$3" -f rtsp "$output_url"

end_time=$(date +"%Y-%m-%d %H:%M:%S")
echo "End Time: $end_time" >> "$log_file"
echo "--------------------------------------" >> "$log_file"