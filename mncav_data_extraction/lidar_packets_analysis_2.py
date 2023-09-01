import rospy
from ouster.client import SensorInfo, LidarMode, LidarPacket
from ouster_ros.msg import PacketMsg

# Initialize variables to store lidar packets
lidar_packets = []
frame_id = None
start_processing = False


def lidar_packet_callback(msg):
    global lidar_packets, frame_id, start_processing

    # Create a LidarPacket object from the received data
    lidar_packet = LidarPacket(msg.buf, SensorInfo.from_default(LidarMode.MODE_1024x10))


    if lidar_packet.measurement_id[0] == 0:
        frame_id = lidar_packet.frame_id


    # Check if the packet has the same frame id as previous packets
    if lidar_packet.frame_id == frame_id:
        # Add the packet to the list of packets
        lidar_packets.append(lidar_packet)

        # Check if we have received 64 packets
        if len(lidar_packets) == 64:
            print(frame_id)
            lidar_packets = []
            frame_id = None


def main():
    rospy.init_node('lidar_data_subscriber')

    lidar_packet_topic = '/vehicle/lidar/front_ouster/lidar_packets'
    rospy.Subscriber(lidar_packet_topic, PacketMsg, lidar_packet_callback)

    rospy.spin()


if __name__ == '__main__':
    main()
