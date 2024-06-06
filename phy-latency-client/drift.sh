#!/bin/bash

# NTP server address
ntp_server="143.42.229.154"

# Initialize variables for offset calculation
total_offset=0
count=15

# Run ntpdate command 10 times and sum the offsets
for i in $(seq 1 $count); do
  ntp_output=$(ntpdate -q $ntp_server)
  offset=$(echo "$ntp_output" | grep -oP 'offset \K[-+]?\d+\.\d+')
  stripped_offset=$(echo "$offset" | sed 's/^[+]//')  # Remove leading + sign if present
  total_offset=$(awk "BEGIN {print $total_offset + $stripped_offset}")
  echo "Run #$i, Offset: $stripped_offset"
  sleep 1 # Sleep for 1 second between each run to avoid overwhelming the server
done

# Calculate the average offset
average_offset=$(awk "BEGIN {print $total_offset / $count}")

# Display the average offset with proper formatting
printf "Average Offset: %.6f seconds\n" "$average_offset"
