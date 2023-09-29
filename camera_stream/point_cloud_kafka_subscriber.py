from confluent_kafka import Consumer, KafkaError
import json
import time
import csv

# Initialize a counter for the CSV filename
csv_counter = 1
csv_filename = None


def generate_csv_filename():
    global csv_counter
    global csv_filename
    csv_filename = f'../results/point_cloud_receiver_stats_{csv_counter}.csv'
    csv_counter += 1


def consume_files(topic_name):
    global counter
    consumer_config = {
        'bootstrap.servers': '15.181.49.118:9092',
        'group.id': 'my_consumer_group',
        'auto.offset.reset': 'earliest',
        'fetch.message.max.bytes': 6291456,  # 6 MB
    }

    consumer = Consumer(consumer_config)
    consumer.subscribe([topic_name])

    while True:
        msg = consumer.poll(1.0)

        if msg is None:
            continue

        if msg.error():
            if msg.error().code() == KafkaError._PARTITION_EOF:
                continue
            else:
                print(f'Error: {msg.error()}')
                break

        try:
            # Parse the JSON message value
            message_value = json.loads(msg.value())
            # Extract the file name
            file_name = message_value.get('file_name', 'Unknown')
            current_time = time.time()

            # Check if the file name is "point_cloud_01.pcd"
            if file_name == "point_cloud_01.pcd":
                first_pcd_available_time = current_time
                pcd_available_time = current_time
                ideal_display_time = current_time
                actual_display_time = current_time
                count = 1
                generate_csv_filename()
                with open(csv_filename, mode='w', newline='') as csv_file:
                    writer = csv.writer(csv_file)
                    writer.writerow(
                        ["File Name", "Point Cloud Available Time", "Ideal Display Time", "Actual Display Time"])
            else:
                pcd_available_time = time.time()
                ideal_display_time = first_pcd_available_time + (count * 0.1)
                actual_display_time = pcd_available_time if pcd_available_time > ideal_display_time else ideal_display_time
                count += 1

            with open(csv_filename, mode='a', newline='') as csv_file:
                writer = csv.writer(csv_file)
                writer.writerow([file_name, pcd_available_time, ideal_display_time, actual_display_time])

        except json.JSONDecodeError as e:
            print(f'Error decoding JSON message: {e}')


if __name__ == '__main__':
    topic_name = "point_cloud_topic"
    consume_files(topic_name)
