import socket

def start_server(server_ip, server_port):
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((server_ip, server_port))
    server_socket.listen(1)  # Listen for one incoming connection at a time

    print(f"Server is listening on {server_ip}:{server_port}")

    while True:
        client_socket, client_address = server_socket.accept()
        print(f"Connection established with {client_address}")

        # Receive data from the client
        file_data = b''
        while True:
            chunk = client_socket.recv(4096)
            if not chunk:
                break
            file_data += chunk

        # Split the received data into file name and content
        # parts = file_data.split(b'\0')
        # if len(parts) == 2:
        #     file_name = parts[0].decode()
        #     print(f"Received file: {file_name}")
        # else:
        #     print("Received invalid data")
        print("received file")

        client_socket.close()

if __name__ == '__main__':
    server_ip = "0.0.0.0"  # Set the server IP address here (0.0.0.0 listens on all available network interfaces)
    server_port = 12347  # Set the server port to match the client

    start_server(server_ip, server_port)
