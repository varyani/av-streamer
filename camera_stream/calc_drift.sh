#!/bin/bash

# Ensure chrony is installed
if ! command -v chronyc &> /dev/null; then
    echo "Chrony is not installed. Please install it using: sudo apt-get install chrony"
    exit 1
fi

# Synchronize the clock with NTP servers
sudo chronyd -q 'server 0.pool.ntp.org iburst'

# Get the clock tracking information
tracking_info=$(chronyc tracking)

# Extract the clock drift
clock_drift=$(echo "$tracking_info" | grep '^Frequency' | awk '{print $3}')

echo "Clock drift: $clock_drift ppm (parts per million)"
