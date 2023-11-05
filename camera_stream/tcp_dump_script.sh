#!/bin/bash

sudo tcpdump -i enp2s0f0 'ip src host 128.101.125.149 and ip dst host 15.181.49.118' > ../tcpdump_results_vehicle/tcpdump_client.csv

sudo tcpdump -i ens5 'ip src host 128.101.125.149 and ip dst host 172.31.115.233' > ../tcpdump_results_vehicle/tcpdump_client.csv