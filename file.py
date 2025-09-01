def read_and_modify_file():
    input_filename = input("Please enter the filename to read: ")

    try:
        with open(input_filename, 'r') as file:
            content = file.read()
            # Modify the content as needed; for example, convert to uppercase
            modified_content = content.upper()

        output_filename = input("Please enter the filename to save the modified content: ")
        with open(output_filename, 'w') as new_file:
            new_file.write(modified_content)

        print(f"Modified content has been written to {output_filename}.")

    except FileNotFoundError:
        print("Error: The file does not exist.")
    except IOError:
        print("Error: The file cannot be read or written.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

read_and_modify_file()
