#!/bin/bash


input_folder="/media/nitin/nitin/extracted/Day4/WinonaToMinneapolis/drive_mn_2022-08-18-12-25-35_0_front_ouster_pcd_raw"
output_file="stream_data.mp4"

list_file="file_list.txt"

mkdir -p "$(dirname "$output_file")"

file_counter=1

input_file="$input_folder/point_cloud_01.ply"

while [ -f "$input_file" ]; do
    echo "file '$input_file'" >> "$list_file"
    ((file_counter++))
    input_file="$input_folder/point_cloud_$(printf "%02d" $file_counter).ply"
done

ffmpeg -i "$list_file" -c:v libx264 -vf fps=fps=10 "$output_file"

rm "$list_file"

echo "Conversion completed. Output file: $output_file"
