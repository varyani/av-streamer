import os
import numpy as np
import pcl
import ros_numpy
import rosbag
import sensor_msgs


def convert_pc_msg_to_np(pc_msg):
    pc_msg.__class__ = sensor_msgs.msg._PointCloud2.PointCloud2
    offset_sorted = {f.offset: f for f in pc_msg.fields}
    pc_msg.fields = [f for (_, f) in sorted(offset_sorted.items())]

    pc_array = ros_numpy.point_cloud2.pointcloud2_to_array(pc_msg)
    pc_xyz = pc_array[['x', 'y', 'z', 'intensity']]
    # Flatten the array
    pc_flattened = np.concatenate(pc_xyz)
    # Reshape the flattened array
    pc_np = np.array(pc_flattened.tolist())

    # pc_np = ros_numpy.point_cloud2.pointcloud2_to_xyz_array(pc_msg, remove_nans=True) # works only for xyz co-ordinates
    #pc_pcl = pcl.PointCloud(np.array(pc_np, dtype=np.float32)) # works only for xyz co-ordinates

    pc_pcl = pcl.PointCloud_PointXYZI(np.array(pc_np, dtype=np.float32))
    return pc_np, pc_pcl  # point cloud in numpy and pcl format


# specify the directory where to save the PCD files
output_dir = '/media/nitin/External/Day4/WinonaToMinneapolis/drive_mn_2022-08-18-12-30-35_1_front_ouster_pcd_raw'

# create the output directory if it does not exist
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Use a ros subscriber to run it online

# To run it offline on a rosbag use:
counter = 1
for topic, msg, t in rosbag.Bag(
        '/media/jason/Data/MNCav-Drive-Data-Partial/Day4-Partial/WinonaToMinneapolis/drive_mn_2022-08-18-12-30-35_1.bag').read_messages():
    if topic == "/vehicle/lidar/front_ouster/points":
        print("saving point cloud file ", counter)
        pc_np, pc_pcl = convert_pc_msg_to_np(msg)
        filename = 'point_cloud_{:02d}.pcd'.format(counter)
        filepath = os.path.join(output_dir, filename)
        pcl.save(pc_pcl, filepath)  # save the point cloud to a PCD file
        counter += 1
