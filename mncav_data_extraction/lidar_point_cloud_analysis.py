import os
import numpy as np
import ros_numpy
import rosbag
import sensor_msgs
import open3d as o3d
import sys

def convert_pc_msg_to_np(pc_msg):
    pc_msg.__class__ = sensor_msgs.msg._PointCloud2.PointCloud2
    offset_sorted = {f.offset: f for f in pc_msg.fields}
    pc_msg.fields = [f for (_, f) in sorted(offset_sorted.items())]
    pc_array = ros_numpy.point_cloud2.pointcloud2_to_array(pc_msg)
    pc_flattened = np.concatenate(pc_array)
    pc_np = np.array(pc_flattened.tolist())

    xyz = pc_np[:, 0:3]
    intensity = [[i] for i in pc_np[:, 3]]
    t = [[i] for i in pc_np[:, 4]]
    reflectivity = [[i] for i in pc_np[:, 5]]
    ring = [[i] for i in pc_np[:, 6]]
    ambient = [[i] for i in pc_np[:, 7]]
    range = [[i] for i in pc_np[:, 8]]

    pcd = o3d.t.geometry.PointCloud()
    pcd.point["positions"] = o3d.core.Tensor(xyz)
    pcd.point["intensity"] = o3d.core.Tensor(intensity)
    pcd.point["t"] = o3d.core.Tensor(t)
    pcd.point["reflectivity"] = o3d.core.Tensor(reflectivity)
    pcd.point["ring"] = o3d.core.Tensor(ring)
    pcd.point["ambient"] = o3d.core.Tensor(ambient)
    pcd.point["range"] = o3d.core.Tensor(range)
    return pc_np, pcd

if len(sys.argv) != 3:
    print("Usage: python your_script.py <ouster_name> <bag_name>")
    print("example: python lidar_point_cloud_analysis.py front_ouster drive_mn_2022-08-18-12-25-35_0")
    sys.exit(1)

ouster_name = sys.argv[1]
bag_name = sys.argv[2]

if ouster_name in ["front_ouster", "left_side_ouster", "right_side_ouster"]:
    ros_topic = f"/vehicle/lidar/{ouster_name}/points"
else:
    print("Invalid ouster name. Please provide one of: front_ouster, left_side_ouster, right_side_ouster.")
    sys.exit(1)


output_dir_raw = f'/media/nitin/nitin/extracted/Day4/WinonaToMinneapolis/{bag_name}_{ouster_name}_pcd_raw'
if not os.path.exists(output_dir_raw):
    os.makedirs(output_dir_raw)

output_dir_voxel_half = f'/media/nitin/nitin/extracted/Day4/WinonaToMinneapolis/{bag_name}_{ouster_name}_pcd_voxel_0.5'
if not os.path.exists(output_dir_voxel_half):
    os.makedirs(output_dir_voxel_half)

output_dir_voxel_one_tenth = f'/media/nitin/nitin/extracted/Day4/WinonaToMinneapolis/{bag_name}_{ouster_name}_pcd_voxel_0.1'
if not os.path.exists(output_dir_voxel_one_tenth):
    os.makedirs(output_dir_voxel_one_tenth)

counter = 1


for topic, msg, t in rosbag.Bag(
    f'/media/nitin/nitin/rosbag/Day4/WinonaToMinneapolis/{bag_name}.bag').read_messages():
    if topic == ros_topic:
        pc_np, pcd = convert_pc_msg_to_np(msg)

        print("saving raw point cloud file ", counter)
        # filename = 'point_cloud_{:02d}.pcd'.format(counter)
        # filepath = os.path.join(output_dir_raw, filename)
        # o3d.t.io.write_point_cloud(filepath, pcd, write_ascii=True)

        filename = 'point_cloud_{:02d}.ply'.format(counter)
        filepath = os.path.join(output_dir_raw, filename)
        o3d.t.io.write_point_cloud(filepath, pcd, write_ascii=True)

        downsampled_pcd = pcd.voxel_down_sample(voxel_size=0.5)
        print("saving downsampled voxel point cloud file (0.5 voxel size) ", counter)
        # filename = 'point_cloud_downsampled_half_{:02d}.pcd'.format(counter)
        # filepath = os.path.join(output_dir_voxel_half, filename)
        # o3d.t.io.write_point_cloud(filepath, downsampled_pcd, write_ascii=True)
        # print("compression ratio", downsampled_pcd.point["positions"].shape[0] / pcd.point["positions"].shape[0])

        filename = 'point_cloud_downsampled_half_{:02d}.ply'.format(counter)
        filepath = os.path.join(output_dir_voxel_half, filename)
        o3d.t.io.write_point_cloud(filepath, downsampled_pcd, write_ascii=True)

        downsampled_pcd_2 = pcd.voxel_down_sample(voxel_size=0.1)
        print("saving downsampled voxel point cloud file (0.1 voxel size) ", counter)
        # filename = 'point_cloud_downsampled_one_tenth_{:02d}.pcd'.format(counter)
        # filepath = os.path.join(output_dir_voxel_one_tenth, filename)
        # o3d.t.io.write_point_cloud(filepath, downsampled_pcd_2, write_ascii=True)
        # print("compression ratio", downsampled_pcd_2.point["positions"].shape[0] / pcd.point["positions"].shape[0])

        filename = 'point_cloud_downsampled_one_tenth_{:02d}.ply'.format(counter)
        filepath = os.path.join(output_dir_voxel_one_tenth, filename)
        o3d.t.io.write_point_cloud(filepath, downsampled_pcd_2, write_ascii=True)


        # Create an Open3D visualizer
        # vis = o3d.visualization.Visualizer()
        # vis.create_window()
        # pcd_xyz = o3d.geometry.PointCloud()
        # positions = pcd.point["positions"].cpu().numpy()
        # pcd_xyz.points = o3d.utility.Vector3dVector(positions)
        # vis.add_geometry(pcd_xyz)
        # vis.run()
        # filename = 'point_cloud_{:02d}.png'.format(counter)
        # filepath = os.path.join(output_dir_raw, filename)
        # vis.capture_screen_image(filepath)
        # vis.destroy_window()
        
        counter += 1

