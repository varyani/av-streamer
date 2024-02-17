#!/bin/bash

folder_name="Day4/WinonaToMinneapolis"
bag_name="drive_mn_2022-08-18-12-25-35_0"

# $1 is command no and $2 is provider

commands=(
    "./stream_video.sh ${folder_name}/${bag_name}_cam_f_videos h264 tcp"
    "./stream_video.sh ${folder_name}/${bag_name}_cam_f_videos h265 tcp"
    "./stream_video.sh ${folder_name}/${bag_name}_cam_f_videos mjpeg tcp"
    "./stream_video.sh ${folder_name}/${bag_name}_merged_videos_fl_f_fr h264 tcp"
    "./stream_video.sh ${folder_name}/${bag_name}_merged_videos_fl_f_fr h265 tcp"
    "./stream_video.sh ${folder_name}/${bag_name}_merged_videos_fl_f_fr mjpeg tcp"
    "python3 tcp_client_pcd.py ${folder_name}/${bag_name}_front_ouster_pcd_raw"
    "python3 tcp_client_pcd.py ${folder_name}/${bag_name}_front_ouster_pcd_voxel_0.1"
    "python3 tcp_client_pcd.py ${folder_name}/${bag_name}_front_ouster_pcd_voxel_0.5"
    "python3 tcp_client_pcd.py ${folder_name}/${bag_name}_merged_pcd_raw"
    "python3 tcp_client_pcd.py ${folder_name}/${bag_name}_merged_pcd_voxel_0.1"
    "python3 tcp_client_pcd.py ${folder_name}/${bag_name}_merged_pcd_voxel_0.5"
)




if [[ "$1" =~ ^[1-6]$ ]]; then
    video_type=$(echo "${commands[$1-1]}" | awk -F' ' '{print $3}')
    sensor_type=$(echo "${commands[$1-1]}" | awk -F' ' '{print $2}'| sed 's/\//_/g')
    echo "--------------------------------------------------------" >> ../results_client/timestamps.txt
    echo "$(date +"%Y-%m-%d %H:%M:%S") - Started command: ${commands[$1-1]}"
    echo "$(date +"%Y-%m-%d %H:%M:%S") - Started command: ${commands[$1-1]}" >> ../results_client/timestamps.txt
    ${commands[$1-1]} 2>&1 | tee ../results_client/vehicle_ffmpeg_"$sensor_type"_"$video_type"_"$2".txt
    echo "${commands[$1-1]} 2>&1 | tee ../results_client/vehicle_ffmpeg_"$sensor_type"_"$video_type"_"$2".txt"
    echo "$(date +"%Y-%m-%d %H:%M:%S") - Completed command: ${commands[$1-1]}"
    echo "$(date +"%Y-%m-%d %H:%M:%S") - Completed command: ${commands[$1-1]}" >> ../results_client/timestamps.txt
    echo "--------------------------------------------------------" >> ../results_client/timestamps.txt
fi



if [[ "$1" =~ ^[7-9]|10|11|12$ ]]; then
    sensor_type=$(echo "${commands[$1-1]}" | awk -F' ' '{print $3}'| sed 's/\//_/g')
    echo "--------------------------------------------------------" >> ../results_client/timestamps.txt
    echo "$(date +"%Y-%m-%d %H:%M:%S") - Started command: ${commands[$1-1]}"
    echo "$(date +"%Y-%m-%d %H:%M:%S") - Started command: ${commands[$1-1]}" >> ../results_client/timestamps.txt
    ${commands[$1-1]} 2>&1 | tee ../results_client/vehicle_pcdstreamer_"$sensor_type"_"$2".csv
    echo "${commands[$1-1]} 2>&1 | tee ../results_client/vehicle_pcdstreamer_"$sensor_type"_"$2".csv"
    echo "$(date +"%Y-%m-%d %H:%M:%S") - Completed command: ${commands[$1-1]}"
    echo "$(date +"%Y-%m-%d %H:%M:%S") - Completed command: ${commands[$1-1]}" >> ../results_client/timestamps.txt
    echo "--------------------------------------------------------" >> ../results_client/timestamps.txt
fi