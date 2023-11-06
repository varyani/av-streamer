#!/bin/bash

# Check for the correct number of command-line arguments
if [ "$#" -ne 2 ]; then
    echo "Usage: $0 <output_filename> <src_ip_address>"
    exit 1
fi

output_filename="$1"
src_ip_address=$(curl -s ifconfig.me) # get public ip address 
remote_output="/home/ubuntu/Projects/av-streamer/tcp_dump_server_results/${output_filename}.txt"

# Start a detached screen session for the remote ssh command with the specified output filename and IP address
ssh -i ../.ssh/teleop ubuntu@15.181.49.118 "screen -dmS remote_tcpdump_session bash -c 'sudo tcpdump -i ens5 \"(ip src host $src_ip_address and ip dst host 172.31.115.233) or (ip src host 172.31.115.233 and ip dst host $src_ip_address)\" | tee $remote_output'"
