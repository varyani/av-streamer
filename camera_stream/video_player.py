import cv2
import time
import datetime
import csv

rtsp_url = "rtsp://15.181.49.118:8554/mystream?tcp"
fps = 30
csv_counter = 1

while True:
    cap = cv2.VideoCapture(rtsp_url)

    if not cap.isOpened():
        print("Error: Could not open RTSP stream. Retrying...")
        time.sleep(0.1)
        continue

    frame_available_times = []
    ideal_playback_times = []
    actual_playback_times = []
    frame_numbers = []

    initial_stream_timestamp = None

    while True:
        ret, frame = cap.read()

        if not ret:
            print("Error: Unable to read frame from RTSP stream.")
            break

        current_time = time.time()

        if initial_stream_timestamp is None:
            initial_stream_timestamp = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000.0
            frame_number = int(initial_stream_timestamp * fps)
            frame_numbers.append(frame_number)
            frame_available_times.append(current_time)
            ideal_playback_times.append(current_time)
            initial_playback_time = current_time
            actual_playback_times.append(current_time)

        else:
            frame_number += 1
            ideal_playback_time = initial_playback_time - initial_stream_timestamp + float(frame_number / fps)
            ideal_playback_times.append(ideal_playback_time)
            frame_available_times.append(current_time)
            frame_numbers.append(frame_number)
            actual_playback_time = current_time if current_time > ideal_playback_time else ideal_playback_time
            actual_playback_times.append(actual_playback_time)

        readable_available_time = datetime.datetime.fromtimestamp(current_time).strftime('%Y-%m-%d %H:%M:%S.%f')
        print(f"Frame Number: {frame_number}, Frame Available Time: {readable_available_time}")

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    csv_filename = f'../results/video_receiver_stats_{csv_counter:02d}.csv'
    with open(csv_filename, 'w', newline='') as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow(['Frame Number', 'Frame Available Time', 'Ideal Playback Time', 'Actual Playback Time'])
        for i in range(len(frame_numbers)):
            csvwriter.writerow(
                [frame_numbers[i], frame_available_times[i], ideal_playback_times[i], actual_playback_times[i]])

    print(f"Frame available times saved to {csv_filename}")

    csv_counter += 1
