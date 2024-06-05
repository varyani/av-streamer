import os
import random
import string

def create_text_file(filename, size):
    # Generate random alphanumeric characters of the given size
    content = ''.join(random.choices(string.ascii_letters + string.digits, k=size))

    # Ensure the content does not contain the delimiter
    delimiter = '#'
    while delimiter in content:
        content = content.replace(delimiter, ''.join(random.choices(string.ascii_letters + string.digits, k=len(delimiter))))

    # Write the content to the file
    with open(filename, 'w') as f:
        f.write(content)

for i in range(1, 300):
    size=104167
    create_text_file(f"{i}.txt", size)

print("Text files created successfully.")
