import os
import time
import requests

folder_name = "/media/nitin/nitin/extracted/Day4/WinonaToMinneapolis/drive_mn_2022-08-18-12-25-35_0_front_ouster_pcd_raw"
server_url = "http://15.181.49.210:8080/upload"

counter = 1

while True:
    file_path = f"{folder_name}/point_cloud_{counter:02d}.pcd"
    if os.path.exists(file_path):
        with open(file_path, 'rb') as file:
            files = {'file': (f'point_cloud_{counter:02d}.pcd', file)}
            response = requests.post(server_url, files=files)
            print(response.text)
        counter += 1
    else:
        print(f"File {file_path} does not exist.")

    time.sleep(0.1)  # Adjust sleep duration to control the rate (0.1 s = 10 LIDAR scans per second)

