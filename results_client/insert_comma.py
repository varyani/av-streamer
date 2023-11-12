# Read the original text file
with open("vehicle_pcdstreamer_Day4_WinonaToMinneapolis_drive_mn_2022-08-18-12-25-35_0_front_ouster_pcd_voxel_0.5_.csv", "r") as file:
    lines = file.readlines()

# Create a new CSV file and write the updated content
with open("vehicle_pcdstreamer_Day4_WinonaToMinneapolis_drive_mn_2022-08-18-12-25-35_0_front_ouster_pcd_voxel_0.5_.csv", "w") as csv_file:
    # Write the header (first row) as is
    csv_file.write(lines[0])

    # Process the rest of the rows, replacing spaces with commas
    for line in lines[1:]:
        updated_line = line.replace(' ', ',')
        csv_file.write(updated_line)

print("File successfully updated to CSV format, keeping the header.")
