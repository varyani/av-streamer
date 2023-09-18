import open3d as o3d
import numpy as np

# Read the PCD file and extract column names and types
with open("1.pcd", "r") as file:
    lines = file.readlines()

# Find the FIELDS line and extract column names
fields_line = [line for line in lines if line.startswith("FIELDS")][0]
column_names = fields_line.split()[1:]

# Create a mapping of column names to their corresponding indices
column_mapping = {name: index for index, name in enumerate(column_names)}

# Load the point cloud data
pc_np = np.loadtxt("1.pcd", skiprows=11)
xyz = pc_np[:, :3]

# Extract columns range, ambient, ring, reflectivity, t, intensity
range_col = [[i] for i in pc_np[:, column_mapping["range"]]]
ambient_col = [[i] for i in pc_np[:, column_mapping["ambient"]]]
ring_col = [[i] for i in pc_np[:, column_mapping["ring"]]]
reflectivity_col = [[i] for i in pc_np[:, column_mapping["reflectivity"]]]
t_col = [[i] for i in pc_np[:, column_mapping["t"]]]
intensity_col = [[i] for i in pc_np[:, column_mapping["intensity"]]]

# Create a point cloud object
pcd = o3d.t.geometry.PointCloud()
pcd.point["positions"] = o3d.core.Tensor(xyz)
pcd.point["range"] = o3d.core.Tensor(range_col)
pcd.point["ambient"] = o3d.core.Tensor(ambient_col)
pcd.point["ring"] = o3d.core.Tensor(ring_col)
pcd.point["reflectivity"] = o3d.core.Tensor(reflectivity_col)
pcd.point["t"] = o3d.core.Tensor(t_col)
pcd.point["intensity"] = o3d.core.Tensor(intensity_col)

# Downsample the point cloud
downsampled_pcd = pcd.voxel_down_sample(voxel_size=0.5)

# Write the downsampled point cloud to a new PCD file
o3d.t.io.write_point_cloud("downsampled.pcd", downsampled_pcd, write_ascii=True)
