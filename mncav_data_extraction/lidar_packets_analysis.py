import rospy
from ouster.client import SensorInfo, LidarMode, LidarPacket
from ouster_ros.msg import PacketMsg

def lidar_packet_callback(msg):
    print("Received lidar:")
    print("===================")
    print(f'  lidar packet length= {len(msg.buf)}')
    lidar_packet = LidarPacket(msg.buf, SensorInfo.from_default(LidarMode.MODE_1024x10))
    print(f' timestamps = {lidar_packet.timestamp}')
    print(f' measurement ids = {lidar_packet.measurement_id}')
    print(f' frame id = {lidar_packet.frame_id}')



def main():
    rospy.init_node('imu_data_subscriber')

    imu_packet_topic = '/vehicle/lidar/front_ouster/lidar_packets'
    rospy.Subscriber(imu_packet_topic, PacketMsg, lidar_packet_callback)

    rospy.spin()


if __name__ == '__main__':
    main()
