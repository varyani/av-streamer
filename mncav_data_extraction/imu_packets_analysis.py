import rospy
from ouster.client import SensorInfo,LidarMode
from ouster_ros.msg import PacketMsg
from ouster import client


def imu_callback(msg):
    imu_packet = client.ImuPacket(msg.buf, SensorInfo.from_default(LidarMode.MODE_1024x10))
    print("Received imu:")
    print("===================")
    print(f"System timestamp: {imu_packet.sys_ts}") #nanoseconds
    print(f"Accelerometer read time: {imu_packet.accel_ts}") #nanoseconds
    print(f"Gyro read time: {imu_packet.gyro_ts}")  # nanoseconds
    print(f"Acceleration: {imu_packet.accel}")
    print(f"Angular velocity: {imu_packet.angular_vel}")  # deg/second
    print("===================")

def main():
    rospy.init_node('imu_data_subscriber')

    imu_packet_topic = '/vehicle/lidar/front_ouster/imu_packets'
    rospy.Subscriber(imu_packet_topic, PacketMsg, imu_callback)


    rospy.spin()

if __name__ == '__main__':
    main()
