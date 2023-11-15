# Read the original text file
with open("exp9.csv", "r") as file:
    lines = file.readlines()

# Create a new CSV file and write the updated content
with open("exp9.csv", "w") as csv_file:
    # Write the header (first row) as is
    csv_file.write(lines[0])

    # Process the rest of the rows, replacing spaces with commas
    for line in lines[1:]:
        updated_line = line.replace(' ', ',')
        csv_file.write(updated_line)

print("File successfully updated to CSV format, keeping the header.")
