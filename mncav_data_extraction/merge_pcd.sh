#!/bin/bash

# Define the parent directory (common part)
parent_dir="/media/nitin/nitin/extracted/Day4/WinonaToMinneapolis"
# Define the bag name
bag_name="drive_mn_2022-08-18-12-25-35_0"
# Define the PCD type
pcd_type="voxel_0.5"

# Define the specific subdirectories within the parent directory
srcdir=(
  "${bag_name}_front_ouster_pcd_${pcd_type}"
  "${bag_name}_left_side_ouster_pcd_${pcd_type}"
  "${bag_name}_right_side_ouster_pcd_${pcd_type}"
)

# Define the destination directory
destdir="${bag_name}_merged_pcd_${pcd_type}"

# Create the destination directory if it doesn't exist
if [ ! -d "$parent_dir/$destdir" ]; then
  mkdir -p "$parent_dir/$destdir"
fi

# Initialize the counter
counter=1

# Loop until a file is not found in any of the folders
while true; do
  # Check if the file exists in all three subdirectories
  file_exists=true
  for subdir in "${srcdir[@]}"; do
    file="${parent_dir}/${subdir}/point_cloud_$(printf "%02d" $counter).pcd"
    if [ ! -f "$file" ]; then
      file_exists=false
      break
    fi
  done

  # If the file exists in all subdirectories, concatenate them
  if [ "$file_exists" = true ]; then
    output_file="${parent_dir}/${destdir}/point_cloud_$(printf "%02d" $counter).pcd"
    cat "${parent_dir}/${srcdir[0]}/point_cloud_$(printf "%02d" $counter).pcd" \
        "${parent_dir}/${srcdir[1]}/point_cloud_$(printf "%02d" $counter).pcd" \
        "${parent_dir}/${srcdir[2]}/point_cloud_$(printf "%02d" $counter).pcd" > "$output_file"
    echo "Created $output_file"
    ((counter++))
  else
    break
  fi
done
