#!/bin/bash

# Kill the remote screen session
ssh -i ../.ssh/teleop ubuntu@15.181.49.118 "screen -X -S remote_tcpdump_session quit"

# Kill the local screen session
screen -X -S local_tcpdump_session quit
