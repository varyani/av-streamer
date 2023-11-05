#!/bin/bash

# Get the username of the current user
current_user=$(whoami)

# Get a list of all groups from /etc/group
groups=$(cut -d: -f1 /etc/group)

# Loop through the groups and add the user to each group
for group in $groups
do
  sudo usermod -a -G $group $current_user
done
