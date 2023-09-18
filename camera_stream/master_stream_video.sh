#!/bin/bash

directory_names=("drive_mn_2022-08-18-12-25-35_0_cam_f_videos" "drive_mn_2022-08-18-12-25-35_0_cam_fl_videos" "drive_mn_2022-08-18-12-25-35_0_cam_fr_videos" "drive_mn_2022-08-18-12-25-35_0_merged_videos_fl_f_fr")
video_formats=("h264" "h265" "mjpeg")
transport_protocols=("tcp")

for directory_name in "${directory_names[@]}"; do
  for format in "${video_formats[@]}"; do
    for protocol in "${transport_protocols[@]}"; do
      echo "Executing command: ./stream_video.sh $directory_name $format $protocol"
      ./stream_video.sh "$directory_name" "$format" "$protocol"
      echo "--------------------------------------"
    done
  done
done
