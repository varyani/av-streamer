from flask import Flask, request
import time
import csv

app = Flask(__name__)

global counter
counter = 1

csv_filename = '../results/point_cloud_receiver_stats.csv'
with open(csv_filename, mode='w', newline='') as csv_file:
    writer = csv.writer(csv_file)
    writer.writerow(["Point Cloud Number", "Point Cloud Available Time", "Ideal Display Time", "Actual Display Time"])

@app.route('/upload', methods=['POST'])
def upload_file():
    global counter
    file = request.files['file'] # point cloud file is not saved on disk
    if file:
        current_time = time.time()
        pc_avail_time = current_time
        ideal_display_time = current_time + (counter - 1) * 0.1
        actual_display_time = pc_avail_time if pc_avail_time > ideal_display_time else ideal_display_time

        with open(csv_filename, mode='a', newline='') as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow([counter, pc_avail_time, ideal_display_time, actual_display_time])

        counter += 1
        print("file received",file.filename)
        return f"file {file.filename} uploaded"
    return 'No file received.'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
