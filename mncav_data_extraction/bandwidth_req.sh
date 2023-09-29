#!/bin/bash

parent_dir="/media/nitin/nitin/extracted/Day4/WinonaToMinneapolis"

folders=(
    "drive_mn_2022-08-18-12-25-35_0_front_ouster_pcd_raw"
    "drive_mn_2022-08-18-12-25-35_0_left_side_ouster_pcd_raw"
    "drive_mn_2022-08-18-12-25-35_0_right_side_ouster_pcd_raw"
    "drive_mn_2022-08-18-12-25-35_0_merged_pcd_raw"
    "drive_mn_2022-08-18-12-25-35_0_front_ouster_pcd_voxel_0.1"
    "drive_mn_2022-08-18-12-25-35_0_left_side_ouster_pcd_voxel_0.1"
    "drive_mn_2022-08-18-12-25-35_0_right_side_ouster_pcd_voxel_0.1"
    "drive_mn_2022-08-18-12-25-35_0_merged_pcd_voxel_0.1"
    "drive_mn_2022-08-18-12-25-35_0_left_side_ouster_pcd_voxel_0.5"
    "drive_mn_2022-08-18-12-25-35_0_front_ouster_pcd_voxel_0.5"
    "drive_mn_2022-08-18-12-25-35_0_right_side_ouster_pcd_voxel_0.5"
    "drive_mn_2022-08-18-12-25-35_0_merged_pcd_voxel_0.5"
)


for folder in "${folders[@]}"; do

    folder_path="$parent_dir/$folder"

    cd "$folder_path" || continue

    echo "Folder: $folder"
    echo


    size=$(du -sb | cut -f1)
    echo "Size: $size bytes"
    echo

    file_count=$(find . -type f | wc -l)
    echo "File Count: $file_count"
    echo

    echo "Contents of point_cloud_01.pcd (first 15 lines):"
    head -n 15 point_cloud_01.pcd
    echo

    cd "$parent_dir"
done