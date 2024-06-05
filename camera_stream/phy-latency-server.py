import socket
import pandas as pd
import time
from datetime import datetime

# Server setup
HOST = '0.0.0.0'  # Standard loopback interface address (localhost)
PORT = 65432  # Port to listen on (non-privileged ports are > 1023)
DELIMITER = b'#'


def save_dataframe(df):
    df.to_csv('received_files_log.csv', index=False)


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print("Server listening on {}:{}".format(HOST, PORT))
    conn, addr = s.accept()
    with conn:
        print('Connected by', addr)
        df = pd.DataFrame(columns=['File', 'Timestamp'])
        buffer = b''
        last_received_time = time.time()

        while True:
            data = conn.recv(4096)
            buffer += data
            while DELIMITER in buffer:
                file_data, buffer = buffer.split(DELIMITER, 1)
                if file_data:
                    timestamp = datetime.now()
                    filename = f"{len(df) + 1}.txt"
                    print("received_file",filename)
                    new_row = pd.DataFrame({'File': [filename], 'Receive timestamp': [timestamp]})
                    df = pd.concat([df, new_row], ignore_index=True)
                    last_received_time = time.time()

            if time.time() - last_received_time > 15:
                save_dataframe(df)
                break

        save_dataframe(df)
        print("Dataframe saved. Exiting...")
