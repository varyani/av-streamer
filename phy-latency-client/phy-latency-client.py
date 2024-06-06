import socket
import os
import time
import pandas as pd

# Client setup
HOST = '15.181.49.223'  # The server's hostname or IP address
PORT = 65432  # The port used by the server
DELIMITER = b'#'






# DataFrame to store send_time for each file
send_time_df = pd.DataFrame(columns=['File', 'Send Time'])

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))

    i = 1
    while i<=10:
        begin_time=time.time()
        filename = f"{i}.txt"
        if not os.path.exists(filename):
            print(f"File {filename} does not exist. Exiting...")
            break

        start_time = time.time()  # Record the start time
        with open(filename, 'rb') as f:
            data = f.read()
            s.sendall(data + DELIMITER)
        end_time = time.time()  # Record the end time
        send_time=end_time-start_time
        print(f"Sent {filename}. Time taken: {send_time:.6f} seconds")

        # Append send_time to DataFrame
        send_time_df = pd.concat([send_time_df, pd.DataFrame({'File': [filename], 'Transmission Start Time':[start_time], 'Transmit Time': [send_time]})],
                                 ignore_index=True)
        final_time=time.time()
        # Subtract the time taken to send the file from the sleep time
        sleep_time = max(1 - (final_time-begin_time), 0)  # Ensure sleep time is non-negative
        time.sleep(sleep_time)  # Sleep for the adjusted time
        i += 1

# Save DataFrame to CSV
send_time_df.to_csv('send_time_log.csv', index=False)
print("Send time DataFrame saved to send_time_log.csv.")
