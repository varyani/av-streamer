import cv2
import time
import datetime
import csv

rtsp_url = "rtsp://15.181.49.210:8554/mystream?tcp"
fps = 30  # Frames per second

while True:
    cap = cv2.VideoCapture(rtsp_url)

    if not cap.isOpened():
        print("Error: Could not open RTSP stream. Retrying...")
        time.sleep(0.01)
        continue

    frame_download_times = []
    ideal_playback_times = []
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
            ideal_playback_times.append(current_time)
            frame_download_times.append(current_time)
            initial_playback_time = current_time

        else:
            frame_number += 1
            ideal_playback_time = initial_playback_time - initial_stream_timestamp + float(frame_number / fps)
            ideal_playback_times.append(ideal_playback_time)
            frame_download_times.append(current_time)
            frame_numbers.append(frame_number)

        readable_actual_time = datetime.datetime.fromtimestamp(current_time).strftime('%Y-%m-%d %H:%M:%S.%f')
        print(f"Frame Number: {frame_number}, Actual Playback Time: {readable_actual_time}")


        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    with open('../results/receiver_stats.csv', 'w', newline='') as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow(['Frame Number', 'Frame Download Time', 'Ideal Playback Time'])
        for i in range(len(frame_numbers)):
            csvwriter.writerow([frame_numbers[i], frame_download_times[i], ideal_playback_times[i]])

    print("Playback times saved to receiver_stats.csv")
    break
