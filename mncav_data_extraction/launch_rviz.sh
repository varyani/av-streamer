#!/bin/bash
#rviz -d front_ouster.rviz  #uncomment for visualization
mkdir /media/nitin/External/Day4/WinonaToMinneapolis/drive_mn_2022-08-18-12-25-35_0_front_ouster_pcd_raw
cd /media/nitin/External/Day4/WinonaToMinneapolis/drive_mn_2022-08-18-12-25-35_0_front_ouster_pcd_raw && rosrun pcl_ros pointcloud_to_pcd input:=/vehicle/lidar/front_ouster/points
