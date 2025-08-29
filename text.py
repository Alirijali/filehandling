#question 1
# Program to read a file and write a modified version to a new file

# Open and read the original file
with open("input.txt", "r") as infile:
    content = infile.read()

#  Modify the content (here we convert to uppercase)
modified_content = content.upper()

# Write the modified content to a new file
with open("output.txt", "w") as outfile:
    outfile.write(modified_content)

print("File has been modified and saved as 'output.txt'")

#question 2
# Program to read a file, handle errors, and write a modified version to a new file

filename = input("Enter the filename to read: ")

try:
    # Try to open and read the file
    with open(filename, "r") as infile:
        content = infile.read()

    # Modify the content (convert to uppercase here)
    modified_content = content.upper()

    # Write to a new file
    with open("output.txt", "w") as outfile:
        outfile.write(modified_content)

    print("File has been modified and saved as 'output.txt'")

except FileNotFoundError:
    print("Error: The file does not exist.")
except PermissionError:
    print("Error: You don't have permission to read this file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
