import os
import sys
import time
import requests

if len(sys.argv) != 4:
    print("Usage: python script.py dir1 dir2 dir3")
    sys.exit(1)

directories = sys.argv[1:4]
server_url = "http://15.181.49.210:8080/upload"
counter = 1
file_found = False  # Initialize a flag to check if the file exists in any directory

while True:
    for directory_name in directories:
        input_dir = f"/media/nitin/nitin/extracted/{directory_name}"
        file_path = f"{input_dir}/point_cloud_{counter:02d}.pcd"
        if os.path.exists(file_path):
            with open(file_path, 'rb') as file:
                files = {'file': (f'point_cloud_{counter:02d}.pcd', file)}
                response = requests.post(server_url, files=files)
                print(response.text)
            file_found = True
        else:
            print(f"File {file_path} does not exist.")

    # If no files were found in any directory, exit the loop
    if not file_found:
        break
    counter += 1
    time.sleep(0.1)
