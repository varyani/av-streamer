import open3d as o3d

pcd = o3d.io.read_point_cloud('point_cloud_01.pcd')
downsampled_pcd = o3d.io.read_point_cloud('downsampled.pcd')



vis = o3d.visualization.Visualizer()
vis.create_window()
vis.add_geometry(pcd)
vis.run()
vis.capture_screen_image("original_lidar_data.png")
vis.destroy_window()

vis = o3d.visualization.Visualizer()
vis.create_window()
vis.add_geometry(downsampled_pcd)
vis.run()
vis.capture_screen_image("downsampled_lidar_data.png")
vis.destroy_window()
