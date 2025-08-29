# Week 4 Assignment: File Handling and Exception Handling

def file_read_write(input_filename, output_filename):
    try:
        # Open the input file for reading
        with open(input_filename, "r") as infile:
            content = infile.read()

        # Modify the content (example: convert text to uppercase)
        modified_content = content.upper()

        # Write the modified content to a new file
        with open(output_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"✅ Successfully created '{output_filename}' with modified content!")

    except FileNotFoundError:
        print(f"❌ Error: The file '{input_filename}' does not exist.")
    except PermissionError:
        print(f"❌ Error: Permission denied when accessing the file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Ask user for filenames
input_file = input("Enter the filename to read from: ")
output_file = input("Enter the filename to write to: ")

# Call the function
file_read_write(input_file, output_file)
