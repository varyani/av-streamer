import socket
import os
import time

# Client settings
server_host = '15.181.49.118'
server_port = 12355
buffer_size = 1024

# Client files directory
directory_name = "Day4/WinonaToMinneapolis/drive_mn_2022-08-18-12-25-35_0_front_ouster_pcd_raw"

# Connect to the server
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((server_host, server_port))

file_counter = 1
file_path = f"/media/nitin/nitin/extracted/{directory_name}/point_cloud_{file_counter:02d}.pcd"

# Send files to the server
while os.path.exists(file_path):
    start_time = time.time()  # Record the start time
    print(f"File transmit time: {start_time}")
    with open(file_path, 'rb') as file:
        data = file.read(buffer_size)
        while data:
            client_socket.send(data)
            data = file.read(buffer_size)


    end_time = time.time()  # Record the end time
    time_diff=(end_time-start_time)
    time.sleep(max(0.0,0.1-time_diff)) # Introduce a 0.1 ms delay here
    print(f"File sent {file_counter}")


    file_counter += 1
    file_path = f"/media/nitin/nitin/extracted/{directory_name}/point_cloud_{file_counter:02d}.pcd"

# Close the client socket
client_socket.close()
