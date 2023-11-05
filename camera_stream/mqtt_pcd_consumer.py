import os
import paho.mqtt.client as mqtt
import time
import csv
import json

# MQTT Broker settings
MQTT_BROKER_HOST = "localhost"  # Replace with your MQTT broker's IP address
MQTT_BROKER_PORT = 1883
MQTT_TOPIC = "file_transfer"
counter = 1
# Directory to save received files
RECEIVED_FILES_FOLDER = "/home/ubuntu/Projects/av-streamer/data"
csv_filename = None
first_pcd_available_time = 0

# Create the directory if it doesn't exist
if not os.path.exists(RECEIVED_FILES_FOLDER):
    os.makedirs(RECEIVED_FILES_FOLDER)


def generate_csv_filename():
    global csv_filename
    csv_counter=1
    csv_filename = f'../results/point_cloud_receiver_stats_{csv_counter}.csv'
    # Check if the file exists
    while os.path.isfile(csv_filename):
        csv_counter += 1  # Increment the counter if the file exists
        csv_filename = f'../results/point_cloud_receiver_stats_{csv_counter}.csv'


# Callback function to handle received MQTT messages
def on_message(client, userdata, message):
    global counter
    global first_pcd_available_time

    # file.write(message.payload)
    data = json.loads(message.payload)  # Deserialize the JSON payload
    file_name = data["file_name"]

    current_time = time.time()
    print(file_name)
    if file_name == "point_cloud_01.pcd":
        first_pcd_available_time = current_time
        pcd_available_time = current_time
        ideal_display_time = current_time
        actual_display_time = current_time
        generate_csv_filename()
        counter=1
        with open(csv_filename, mode='w', newline='') as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(
                ["File Name", "Point Cloud Available Time", "Ideal Display Time", "Actual Display Time"])
    else:
        pcd_available_time = current_time
        ideal_display_time = first_pcd_available_time + ((counter - 1) * 0.1)
        actual_display_time = pcd_available_time if pcd_available_time > ideal_display_time else ideal_display_time

    with open(csv_filename, mode='a', newline='') as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow([file_name, pcd_available_time, ideal_display_time, actual_display_time])
    print(f"Received file {file_name}")
    counter += 1

# Create an MQTT client with a unique client ID and a persistent session
client = mqtt.Client()
client.on_message = on_message

# Connect to the MQTT broker
client.connect(MQTT_BROKER_HOST, MQTT_BROKER_PORT)
client.subscribe(MQTT_TOPIC, qos=2)  # Subscribe with QoS 2

# Start the MQTT client loop to listen for messages
client.loop_forever()

