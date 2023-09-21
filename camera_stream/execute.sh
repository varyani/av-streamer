#!/bin/bash

folder_name="Day4/WinonaToMinneapolis"
bag_name="drive_mn_2022-08-18-12-25-35_0"

commands=(
    "./stream_video.sh ${folder_name}/${bag_name}_cam_f_videos h264 tcp"
    "./stream_video.sh ${folder_name}/${bag_name}_cam_f_videos h265 tcp"
    "./stream_video.sh ${folder_name}/${bag_name}_cam_f_videos mjpeg tcp"
    "./stream_video.sh ${folder_name}/${bag_name}_merged_videos_fl_f_fr h264 tcp"
    "./stream_video.sh ${folder_name}/${bag_name}_merged_videos_fl_f_fr h265 tcp"
    "./stream_video.sh ${folder_name}/${bag_name}_merged_videos_fl_f_fr mjpeg tcp"
    "python3 point_cloud_http_client.py ${folder_name}/${bag_name}_front_ouster_pcd_raw"
    "python3 point_cloud_http_client.py ${folder_name}/${bag_name}_front_ouster_pcd_voxel_0.1"
    "python3 point_cloud_http_client.py ${folder_name}/${bag_name}_front_ouster_pcd_voxel_0.5"
    "python3 point_cloud_merged_http_client.py ${folder_name}/${bag_name}_front_ouster_pcd_raw ${folder_name}/${bag_name}_left_side_ouster_pcd_raw ${folder_name}/${bag_name}_right_side_ouster_pcd_raw"
    "python3 point_cloud_merged_http_client.py ${folder_name}/${bag_name}_front_ouster_pcd_voxel_0.1 ${folder_name}/${bag_name}_left_side_ouster_pcd_voxel_0.1 ${folder_name}/${bag_name}_right_side_ouster_pcd_voxel_0.1"
    "python3 point_cloud_merged_http_client.py ${folder_name}/${bag_name}_front_ouster_pcd_voxel_0.5 ${folder_name}/${bag_name}_left_side_ouster_pcd_voxel_0.5 ${folder_name}/${bag_name}_right_side_ouster_pcd_voxel_0.5"
)


if [[ "$1" =~ ^[1-9]|10|11|12$ ]]; then
    echo "--------------------------------------------------------" >> ../results_client/timestamps.txt
    echo "$(date +"%Y-%m-%d %H:%M:%S") - Started command: ${commands[$1-1]}"
    echo "$(date +"%Y-%m-%d %H:%M:%S") - Started command: ${commands[$1-1]}" >> ../results_client/timestamps.txt
    ${commands[$1-1]} >> ../results_client/command_$1.txt 2>&1
    echo "$(date +"%Y-%m-%d %H:%M:%S") - Completed command: ${commands[$1-1]}"
    echo "$(date +"%Y-%m-%d %H:%M:%S") - Completed command: ${commands[$1-1]}" >> ../results_client/timestamps.txt
    echo "--------------------------------------------------------" >> ../results_client/timestamps.txt
else
    echo "Usage: $0 <integer>"
    echo "Please provide an integer argument between 1 and 12."
fi