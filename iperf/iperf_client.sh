#!/bin/bash

if [ $# -ne 1 ]; then
  echo "Usage: $0 <test_number>"
  exit 1
fi

test_number="$1"

output_file="iperf_results_$(printf "%02d" "$test_number").txt"

iperf3 -c 15.181.49.118 -b 500M -t 300 -i 1 | tee "$output_file"
