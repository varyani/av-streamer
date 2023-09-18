#!/bin/bash

dir_name="/media/nitin/nitin/extracted/Day4/WinonaToMinneapolis"
bag_name="drive_mn_2022-08-18-12-25-35_0"

format="mp4"
special_parameters=""


for video_type in h264 h265 mjpeg
do
  if [ "$video_type" == "h264" ]; then
    format="mp4"
    codec="libx264"
    special_parameters=""
  elif [ "$video_type" == "h265" ]; then
    format="mp4"
    codec="libx265"
    special_parameters=""
  elif [ "$video_type" == "mjpeg" ]; then
    format="avi"
    codec="mjpeg"
    special_parameters="-q:v 1 -huffman default"
  fi

  input_files=(
    "${dir_name}/${bag_name}_cam_fl_videos/output_${video_type}.${format}"
    "${dir_name}/${bag_name}_cam_f_videos/output_${video_type}.${format}"
    "${dir_name}/${bag_name}_cam_fr_videos/output_${video_type}.${format}"
  )

  if [ ! -d "${dir_name}/${bag_name}_merged_videos" ]; then
    mkdir "${dir_name}/${bag_name}_merged_videos"
  fi

  echo "ffmpeg -i "${input_files[0]}" -i "${input_files[1]}" -i "${input_files[2]}" -filter_complex "hstack=inputs=3" -c:v $codec $special_parameters "${dir_name}/${bag_name}_merged_videos/output_merged_cam_${video_type}_f_fl_fr.${format}""
  ffmpeg -i "${input_files[0]}" -i "${input_files[1]}" -i "${input_files[2]}" -filter_complex "hstack=inputs=3" -c:v $codec $special_parameters "${dir_name}/${bag_name}_merged_videos/output_merged_cam_${video_type}_f_fl_fr.${format}"
done
