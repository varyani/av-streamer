# av-streamer: Teleoperation Testbed for Autonomous Vehicles over 5G

Scripts for streaming recorded autonomous-vehicle sensor data (LiDAR point clouds and camera video) from a client over a 5G phone connection to a cloud server, and logging timing at the sender and receiver.

<img src="https://github.com/varyani/av-streamer/assets/34401745/a68445ad-ea94-463d-96db-79bffc4e92ee" alt="Testbed setup" width="300"/>

By Nitin Varyani

## Citation

If you use this code, please cite:

R. A. K. Fezeu, J. Carpenter, R. Zende, S. G. L. Divakarla, **Nitin Varyani**, F. Bilal, S. Sleder, N. Naik, D. Joly, E. Ramadan, A. K. Gurumadaiah, and Z.-L. Zhang, "**Teleoperating Autonomous Vehicles Over Commercial 5G Networks: Are We There Yet?**," *IEEE/ACM Transactions on Networking*. [https://ieeexplore.ieee.org/document/11494127](https://ieeexplore.ieee.org/document/11494127)

## What the code does

- **Video:** `camera_stream/stream_video.sh` sends an H.264, H.265 or MJPEG file to an RTSP server (MediaMTX) with ffmpeg over TCP or UDP. `video_player.py` reads the stream (over TCP by default) and logs frame arrival times against the ideal 30 fps playback time.
- **Point clouds:** `tcp_client_pcd.py` and `udp_client_pcd.py` send `.pcd` files at 10 Hz. `tcp_server_pcd.py` and `udp_server_pcd.py` log arrival times against the ideal 10 Hz display time.
- **Experiments:** `execute.sh`, `execute_2.sh` (TCP) and `execute_3.sh` (UDP) run 12 experiments each: 6 video and 6 point-cloud (raw and voxel-downsampled). `execute_master.sh` runs the TCP set.
- **Data preparation:** `mncav_data_extraction/` extracts point clouds, video, IMU and LiDAR packets from ROS bags and downsamples point clouds with 0.1 m and 0.5 m voxels.
- **Network tests:** `iperf/` runs iperf3 throughput tests and plots them. `phy-latency-client/` and `camera_stream/phy-latency-server.py` run a TCP latency test. `camera_stream/tcpdump_start.sh` and `tcpdump_stop.sh` capture packets on the server over SSH.
- **Plotting:** `results/plot_pcd_timestamp.py` and `results/plot_video_timestamps.py` plot the receiver CSVs.

## Usage

1. Extract data from a bag file with `mncav_data_extraction/`.
2. On the server, start MediaMTX (`mediamtx/`) and a receiver (`udp_server_pcd.py`, `tcp_server_pcd.py` or `video_player.py`).
3. On the client, run `./execute_master.sh` (TCP) or `./execute_3.sh <1-12> <name>` (UDP).
4. Plot a receiver CSV: `python3 results/plot_pcd_timestamp.py <csv>`.

## Requirements

Python 3 (`numpy`, `pandas`, `matplotlib`, `opencv-python`, `open3d`), `ffmpeg`, `iperf3`, `tcpdump`, `chrony`, ROS (for extraction).
