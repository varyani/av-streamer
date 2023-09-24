import os
import sys
import time
import requests
import concurrent.futures


def send_file_content(file_path, server_url, counter):
    if os.path.exists(file_path):
        with open(file_path, 'rb') as file:
            file_content = file.read()
            payload = {'counter': counter, 'content': file_content.decode()}  # Convert bytes to str
            response = requests.post(server_url, json=payload)
            print(response.text)


if len(sys.argv) != 2:
    print("Usage: python script.py directory_name")
    sys.exit(1)

directory_name = sys.argv[1]
input_dir = f"/media/nitin/nitin/extracted/{directory_name}"

server_url = "http://15.181.49.40:8080/upload"

counter = 1

while True:
    start_time = time.time()
    print(start_time)
    file_path = f"{input_dir}/point_cloud_{counter:02d}.pcd"
    with concurrent.futures.ThreadPoolExecutor() as executor:
        future = executor.submit(send_file_content, file_path, server_url, counter)
        # Start sending the next file immediately after submitting the current file
        counter += 1
    end_time = time.time()
    time.sleep(max(0.0, 0.1 - (end_time - start_time)))  # Wait for 0.1 seconds before sending the next file (10 scans per second)
