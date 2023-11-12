import socket
import os
import time
import sys

# Client settings
server_host = '15.181.49.118'
server_port = 12356
buffer_size = 1024

# Check if the directory name is provided as a command-line argument
if len(sys.argv) != 2:
    print("Usage: python client.py <directory_name>")
    sys.exit(1)

directory_name = sys.argv[1]

# Connect to the server
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((server_host, server_port))

file_counter = 1
file_path = f"/media/nitin/nitin/extracted/{directory_name}/point_cloud_{file_counter:02d}.pcd"

print(f"Point Cloud File Number, File Transmission Beginning Time")
# Send files to the server
while os.path.exists(file_path):
    start_time = time.time()  # Record the start time
    with open(file_path, 'rb') as file:
        data = file.read(buffer_size)
        while data:
            client_socket.send(data)
            data = file.read(buffer_size)
        client_socket.send(b'\x01')
    end_time = time.time()  # Record the end time
    time_diff = (end_time - start_time)
    time.sleep(max(0.0, 0.1 - time_diff))  # Introduce a 0.1 ms delay here
    print(f"{file_counter},{start_time}")

    file_counter += 1
    file_path = f"/media/nitin/nitin/extracted/{directory_name}/point_cloud_{file_counter:02d}.pcd"

# Close the client socket
client_socket.close()
