import sys
import time
import os
import socket
import concurrent.futures

def send_file_content(server_ip, server_port, directory_name):
    input_dir = f"/media/nitin/nitin/extracted/{directory_name}"  # Change the path as needed

    file_counter = 1
    files_to_send = []

    while True:
        file_name = f"point_cloud_{file_counter:02d}.pcd"
        file_path = os.path.join(input_dir, file_name)
        if os.path.exists(file_path):
            files_to_send.append(file_path)
            file_counter += 1
        else:
            break

    with concurrent.futures.ThreadPoolExecutor() as executor:
        for file_path in files_to_send:
            executor.submit(send_file, server_ip, server_port, file_path)
            time.sleep(0.1)  # Add a 0.1-second delay before starting the next thread

def send_file(server_ip, server_port, file_path):
    with open(file_path, 'rb') as file:
        file_content = file.read()
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((server_ip, server_port))
        client_socket.sendall(file_content)
        client_socket.close()
        print("File sent:", file_path)

if __name__ == '__main__':
    if len(sys.argv) != 4:
        print("Usage: python script.py server_ip server_port directory_name")
        sys.exit(1)

    server_ip = sys.argv[1]  # First command line argument: server IP address
    server_port = int(sys.argv[2])  # Second command line argument: server port
    directory_name = sys.argv[3]  # Third command line argument: directory name

    send_file_content(server_ip, server_port, directory_name)
