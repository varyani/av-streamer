from flask import Flask, request
import time
import csv
import os

app = Flask(__name__)

# Initialize a counter for the CSV filename
csv_counter = 1
csv_filename = None

def generate_csv_filename():
    global csv_counter
    global csv_filename
    csv_filename = f'../results/point_cloud_receiver_stats_{csv_counter}.csv'
    csv_counter += 1

@app.route('/upload', methods=['POST'])
def upload_file():
    data = request.get_json()
    if data and 'content' in data:
        content = data['content']
        counter = data['counter']
        if counter == 1:
            generate_csv_filename()

            with open(csv_filename, mode='w', newline='') as csv_file:
                writer = csv.writer(csv_file)
                writer.writerow(
                ["File Number", "Point Cloud Available Time", "Ideal Display Time", "Actual Display Time"])

        current_time = time.time()
        pc_avail_time = current_time
        ideal_display_time = current_time + (csv_counter - 1) * 0.1
        actual_display_time = pc_avail_time if pc_avail_time > ideal_display_time else ideal_display_time

        with open(csv_filename, mode='a', newline='') as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow([counter, pc_avail_time, ideal_display_time, actual_display_time])


        return f"File {counter} content uploaded"

    return 'No file content received.'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
