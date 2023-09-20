#!/bin/bash

log_timestamp() {
    echo "$(date +"%Y-%m-%d %H:%M:%S") - $1" >> timestamps.txt
}

# Clear the timestamps.txt file before starting
> timestamps.txt


log_timestamp "Script started"

directory_names=(
    "drive_mn_2022-08-18-12-25-35_0_cam_f_videos"
    "drive_mn_2022-08-18-12-25-35_0_merged_videos_fl_f_fr"
)

video_formats=("h264" "h265" "mjpeg")
transport_protocols=("tcp")

for directory_name in "${directory_names[@]}"; do
    for format in "${video_formats[@]}"; do
        for protocol in "${transport_protocols[@]}"; do
            log_timestamp "Executing command: ./stream_video.sh $directory_name $format $protocol"
            ./stream_video.sh "$directory_name" "$format" "$protocol"
            log_timestamp "--------------------------------------"
            sleep 10
        done
    done
done

directories=(
    "drive_mn_2022-08-18-12-25-35_0_front_ouster_pcd_raw"
    "drive_mn_2022-08-18-12-25-35_0_front_ouster_pcd_voxel_0.1"
    "drive_mn_2022-08-18-12-25-35_0_front_ouster_pcd_voxel_0.5"
)

base_directory="Day4/WinonaToMinneapolis/"
python_script="point_cloud_http_client.py"

for directory in "${directories[@]}"; do
    full_directory="${base_directory}${directory}"
    log_timestamp "Running Python script: $python_script $full_directory"
    python "$python_script" "$full_directory"
    log_timestamp "--------------------------------------"
done


python_script="point_cloud_merged_http_client.py"


dirs=(
  "drive_mn_2022-08-18-12-25-35_0_front_ouster_pcd_raw"
  "drive_mn_2022-08-18-12-25-35_0_left_side_ouster_pcd_raw"
  "drive_mn_2022-08-18-12-25-35_0_right_side_ouster_pcd_raw"
  "drive_mn_2022-08-18-12-25-35_0_front_ouster_pcd_voxel_0.1"
  "drive_mn_2022-08-18-12-25-35_0_left_side_ouster_pcd_voxel_0.1"
  "drive_mn_2022-08-18-12-25-35_0_right_side_ouster_pcd_voxel_0.1"
  "drive_mn_2022-08-18-12-25-35_0_front_ouster_pcd_voxel_0.5"
  "drive_mn_2022-08-18-12-25-35_0_left_side_ouster_pcd_voxel_0.5"
  "drive_mn_2022-08-18-12-25-35_0_right_side_ouster_pcd_voxel_0.5"
)


for ((i = 0; i < ${#dirs[@]}; i += 3)); do
  dir1="${base_directory}${dirs[i]}"
  dir2="${base_directory}${dirs[i+1]}"
  dir3="${base_directory}${dirs[i+2]}"
  log_timestamp "Running Python script: $python_script $dir1 $dir2 $dir3"
  python "$python_script" "$dir1" "$dir2" "$dir3"
  log_timestamp "--------------------------------------"
done


log_timestamp "Script stopped"
