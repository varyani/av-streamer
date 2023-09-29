import sys
import time
import os
import threading
import json  # Added JSON module
from confluent_kafka import Producer


def delivery_report(err, msg):
    if err is not None:
        print(f'Message delivery failed: {err}')
    else:
        print(f'Message delivered to {msg.topic()} [{msg.partition()}]')


def produce_files(directory_name, topic_name):
    producer_config = {
        'bootstrap.servers': '15.181.49.118:9092',
        'message.max.bytes': 6291456,  # 6 MB
    }

    producer = Producer(producer_config)

    input_dir = f"/media/nitin/nitin/extracted/{directory_name}"

    file_counter = 1

    def flush_periodically():
        while True:
            producer.flush()  # flush asynchronously from the local queue

    flush_thread = threading.Thread(target=flush_periodically)
    flush_thread.daemon = True
    flush_thread.start()

    while True:
        start_time = time.time()
        print(start_time)
        file_name = f"point_cloud_{file_counter:02d}.pcd"
        file_path = os.path.join(input_dir, file_name)
        if os.path.exists(file_path):
            with open(file_path, 'rb') as file:
                file_content = file.read()
                # Create a dictionary to include both file content and file name
                message_value = {
                    'file_name': file_name,
                    'file_content': file_content.decode('utf-8')  # Convert bytes to string
                }
                # Serialize the dictionary to JSON and send it as the message value
                producer.produce(topic=topic_name, value=json.dumps(message_value),
                                 callback=delivery_report)
            file_counter += 1
        else:
            break

        print("file published ", file_name)
        end_time = time.time()
        time.sleep(max(0.0, 0.1 - (end_time - start_time)))


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python producer.py <directory_name>")
        sys.exit(1)

    directory_name = sys.argv[1]
    topic_name = "point_cloud_topic"

    produce_files(directory_name, topic_name)
