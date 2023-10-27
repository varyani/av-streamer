import socket
import sys
import time
import csv
import os

# Server settings
host = '0.0.0.0'
port = 12355
buffer_size = 1024
csv_filename = None
first_pcd_available_time = 0
csv_data = []

# Create a socket and bind it to the host and port
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((host, port))

def generate_csv_filename():
    global csv_filename
    csv_counter = 1
    csv_filename = f'../results/point_cloud_receiver_stats_{csv_counter}.csv'
    # Check if the file exists
    while os.path.isfile(csv_filename):
        csv_counter += 1  # Increment the counter if the file exists
        csv_filename = f'../results/point_cloud_receiver_stats_{csv_counter}.csv'

try:
    # Listen for incoming connections
    server_socket.listen(1)
    print(f"Server is listening on {host}:{port}")

    while True:
        # Accept a client connection
        client_socket, client_address = server_socket.accept()
        print(f"Accepted connection from {client_address}")

        counter = 1
        while True:
            data = client_socket.recv(buffer_size)
            if not data:
                break
            if "# .PCD" in data.decode('utf-8'):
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
                counter += 1


        # Write the data to a CSV file
        generate_csv_filename()
        with open(csv_filename, mode='w', newline='') as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(["File Number", "Point Cloud Available Time", "Ideal Display Time", "Actual Display Time"])
            writer.writerows(csv_data)

    print(f"Data written to {csv_filename}")

except KeyboardInterrupt:
    print("Ctrl+C pressed. Closing sockets...")

finally:
    # Close the client socket and server socket
    client_socket.close()
    server_socket.close()


    sys.exit(0)
