import socket
import sys
import time
import csv
import os

# Server settings
host = '0.0.0.0'
port = 12358
buffer_size = 1024
csv_filename = None
first_pcd_available_time = 0
csv_data = []

# Create a UDP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind((host, port))

def generate_csv_filename():
    global csv_filename
    csv_counter = 1
    csv_filename = f'../results/udp_point_cloud_receiver_stats_{csv_counter}.csv'
    # Check if the file exists
    while os.path.isfile(csv_filename):
        csv_counter += 1  # Increment the counter if the file exists
        csv_filename = f'../results/udp_point_cloud_receiver_stats_{csv_counter}.csv'

try:
    print(f"Server is listening on {host}:{port}")

    while True:
        # Receive data from clients
        server_socket.settimeout(None)
        counter = 1
        csv_data = []
        data, client_address = server_socket.recvfrom(buffer_size)
        server_socket.settimeout(15.0)
        while True:
            try:
                if b'\x01' in data:
                    current_time = time.time()
                    if counter == 1:
                        first_pcd_available_time = current_time
                        pcd_available_time = current_time
                        ideal_display_time = current_time
                        actual_display_time = current_time
                    else:
                        pcd_available_time = current_time
                        ideal_display_time = first_pcd_available_time + ((counter - 1) * 0.1)
                        actual_display_time = pcd_available_time if pcd_available_time > ideal_display_time else ideal_display_time

                    csv_data.append([counter, pcd_available_time, ideal_display_time, actual_display_time])
                    print(counter)
                    counter += 1

                # Receive the next packet
                data, _ = server_socket.recvfrom(buffer_size)

            except socket.timeout:
                print("No data received within the last 15 seconds.")
                break

        # Write the data to a CSV file
        generate_csv_filename()
        with open(csv_filename, mode='w', newline='') as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(["File Number", "Point Cloud Available Time", "Ideal Display Time", "Actual Display Time"])
            writer.writerows(csv_data)

        print(f"Data written to {csv_filename}")

except KeyboardInterrupt:
    print("Ctrl+C pressed. Closing socket...")
    server_socket.close()
    sys.exit(0)
