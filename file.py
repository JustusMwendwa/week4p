def file_read_write():
    try:
        # Ask user for input file
        filename = input("Enter the filename to read: ")

        # Try to open and read the file
        with open(filename, "r") as infile:
            content = infile.read()

        # Modify the content (example: make everything uppercase)
        modified_content = content.upper()

        # Create a new file to save the modified content
        new_filename = "modified_" + filename
        with open(new_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"File successfully read and modified content written to {new_filename}")

    except FileNotFoundError:
        print("Error: The file does not exist. Please check the filename and try again.")
    except PermissionError:
        print(" Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f" An unexpected error occurred: {e}")


