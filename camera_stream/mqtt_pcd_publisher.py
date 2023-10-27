import os
import time
import paho.mqtt.client as mqtt
import argparse
import json

# MQTT Broker settings
MQTT_BROKER_HOST = "15.181.49.118"  # Replace with your MQTT broker's IP address
MQTT_BROKER_PORT = 1883
MQTT_TOPIC = "file_transfer"

# Connect to the MQTT broker with a persistent session
client_id = "teleop-av-5g"  # Replace with your unique client ID
client = mqtt.Client(client_id=client_id, clean_session=False)
client.connect(MQTT_BROKER_HOST, MQTT_BROKER_PORT)


# Initialize file_counter
file_counter = 1

# Function to send a file via MQTT
def send_file(file_path):
    with open(file_path, "rb") as file:
        file_contents = file.read()
        # Create a dictionary with the file name and contents
        data = {
            "file_name": file_name,
            "file_contents": file_contents.decode('utf-8')
        }

        # Serialize the dictionary to JSON and publish it as the message payload
        payload = json.dumps(data)

        # Publish with QoS 2 to ensure each message is received exactly once
        client.publish(MQTT_TOPIC, payload=payload, qos=2, retain=True)


# Parse command-line arguments
parser = argparse.ArgumentParser()
parser.add_argument("directory_name", help="Name of the directory containing files to send")
args = parser.parse_args()

# Directory containing files to send
directory_name = args.directory_name
FILES_FOLDER = f"/media/nitin/nitin/extracted/{directory_name}"
client.loop_start()
# Main loop for sending files
while True:
    file_name = f"point_cloud_{file_counter:02d}.pcd"
    file_path = os.path.join(FILES_FOLDER, file_name)

    if not os.path.exists(file_path):
        # Check if the file doesn't exist
        print(f"File not found: {file_path}")
        break  # Terminate the loop if the file doesn't exist
    else:
        start_time = time.time()
        send_file(file_path)
        end_time = time.time()
        print(f"File sent: {file_name}")
        print(f"time taken: {end_time - start_time}")
        file_counter += 1

    time.sleep(max(0.0, 0.1 - (end_time - start_time)))

client.loop_stop()  # Stop network loop before disconnecting
client.disconnect()  # Disconnect from the broker after all messages have been delivered
