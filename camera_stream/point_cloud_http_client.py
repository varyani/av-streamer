import os
import sys
import time
import requests

if len(sys.argv) != 2:
    print("Usage: python script.py directory_name")
    sys.exit(1)

directory_name = sys.argv[1]
input_dir = f"/media/nitin/nitin/extracted/{directory_name}"

server_url = "http://15.181.49.210:8080/upload"

counter = 1

while True:
    file_path = f"{input_dir}/point_cloud_{counter:02d}.pcd"
    if os.path.exists(file_path):
        with open(file_path, 'rb') as file:
            files = {'file': (f'point_cloud_{counter:02d}.pcd', file)}
            response = requests.post(server_url, files=files)
            print(response.text)
        counter += 1
    else:
        print(f"File {file_path} does not exist.")
        break

    time.sleep(0.1)  # Adjust sleep duration to control the rate (0.1 s = 10 LIDAR scans per second)
