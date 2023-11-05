#!/bin/bash

# Check for the correct number of command-line arguments
if [ "$#" -ne 1 ]; then
    echo "Usage: $0 <output_filename>"
    exit 1
fi

output_filename="$1"
remote_output="/home/ubuntu/Projects/av-streamer/tcp_dump_server_results/${output_filename}.txt"

# Start a detached screen session for the remote ssh command with the specified output filename
ssh -i ../.ssh/teleop ubuntu@15.181.49.118 "screen -dmS remote_tcpdump_session bash -c 'sudo tcpdump -i ens5 \"ip src host 128.101.125.149 and ip dst host 172.31.115.233\" | tee $remote_output'"

