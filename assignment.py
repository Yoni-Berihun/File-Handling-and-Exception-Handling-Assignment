def read_file(filename):
    # Reads the content of a file.
    # Uses exception handling to manage errors if the file doesn't exist or can't be read.
    try:
        with open(filename, 'r') as file:
            return file.read()
    except FileNotFoundError:
        # Raised if the file does not exist
        print(f"Error: The file '{filename}' does not exist.")
        return None
    except PermissionError:
        # Raised if the file cannot be accessed due to permission issues
        print(f"Error: Permission denied while reading '{filename}'.")
        return None
    except Exception as e:
        # Catches any other unexpected exceptions
        print(f"An unexpected error occurred: {e}")
        return None


def write_modified_content(content, new_filename):
    # Writes the modified content to a new file.
    # Uses 'with open' to ensure the file is properly closed after writing.
    try:
        with open(new_filename, 'w') as file:
            file.write(content)
        print(f"Modified content successfully saved to '{new_filename}'")
    except PermissionError:
        print(f"Error: Cannot write to '{new_filename}'. Permission denied.")
    except Exception as e:
        print(f"An unexpected error occurred while writing: {e}")


def modify_content(content):
    # Simple content modification function.
    # For this example, we'll convert the content to uppercase.
    return content.upper()


def main():
    # Main program flow:
    # 1. Ask the user for the filename.
    # 2. Read and handle errors.
    # 3. Modify content.
    # 4. Save it to a new file.
    filename = input("Enter the name of the file you want to read: ")

    # Read the file content
    content = read_file(filename)
    if content is None:
        # Stop execution if reading fails
        return

    # Modify the file content
    modified_content = modify_content(content)

    # Create a new filename for the modified file
    new_filename = "modified_" + filename

    # Write the modified content to the new file
    write_modified_content(modified_content, new_filename)


# Run the program
if __name__ == "__main__":
    main()