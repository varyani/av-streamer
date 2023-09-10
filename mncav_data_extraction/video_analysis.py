import sys
import rospy
from sensor_msgs.msg import CompressedImage, CameraInfo
import cv2
import numpy as np
import subprocess
import os

def get_folder_names(folder_name, bag, sensor):

    raw_data_folder = os.path.join(folder_name, f'{bag}_{sensor}_raw_data')
    video_folder = os.path.join(folder_name, f'{bag}_{sensor}_videos')
    return raw_data_folder, video_folder


frames = []

def image_callback(msg):
    global frames
    np_arr = np.frombuffer(msg.data, np.uint8)
    frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
    frames.append(frame)

def camera_info_callback(msg):
    camera_info_fields = CameraInfo.__slots__
    print("Camera Info:")
    print("============")
    for field in camera_info_fields:
        print(f"{field}:", getattr(msg, field))
    print("===================")

def main():
    if len(sys.argv) != 5:
        print("Usage: python3 script_name.py <folder_name> <bag> <sensor> <frame_rate>")
        print("Example: python3 video_analysis.py /media/nitin/nitin/extracted/Day4/WinonaToMinneapolis drive_mn_2022-08-18-12-25-35_0 cam_f 30")
        return

    folder_name, bag, sensor, frame_rate = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])

    rospy.init_node('image_subscriber')

    image_topic = f'/vehicle/camera/{sensor}/image_raw/compressed'
    camera_info_topic = f'/vehicle/camera/{sensor}/camera_info'
    rospy.Subscriber(image_topic, CompressedImage, image_callback)
    rospy.Subscriber(camera_info_topic, CameraInfo, camera_info_callback)

    # Wait for 330 seconds (5 minutes and 30 seconds)
    rospy.sleep(330)

    raw_data_folder, video_folder = get_folder_names(folder_name, bag, sensor)

    if not os.path.exists(raw_data_folder):
        os.makedirs(raw_data_folder)

    print("Writing raw video frames to disk. Please wait !!")
    for i, frame in enumerate(frames):
        cv2.imwrite(os.path.join(raw_data_folder, f'frame_{i:04d}.jpg'), frame)

    if not os.path.exists(video_folder):
        os.makedirs(video_folder)

    print("Generating videos ...")
    subprocess.call(['ffmpeg', '-framerate', str(frame_rate), '-i', os.path.join(raw_data_folder, 'frame_%04d.jpg'), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', os.path.join(video_folder, 'output_h264.mp4')])
    subprocess.call(['ffmpeg', '-framerate', str(frame_rate), '-i', os.path.join(raw_data_folder, 'frame_%04d.jpg'), '-c:v', 'libx265', '-pix_fmt', 'yuv420p', os.path.join(video_folder, 'output_h265.mp4')])
    subprocess.call(['ffmpeg', '-framerate', str(frame_rate), '-i', os.path.join(raw_data_folder, 'frame_%04d.jpg'), '-c:v', 'mjpeg', '-q:v', '1','-huffman', 'default', os.path.join(video_folder, 'output_mjpeg.avi')])
    print("Task completed")
    rospy.spin()

if __name__ == '__main__':
    main()
