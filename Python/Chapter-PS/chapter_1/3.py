import os

def print_directory_contents(directory_path):
    try:
        # Get the list of all files and directories in the specified path
        contents = os.listdir(directory_path)
        
        print(f"Contents of directory '{directory_path}':")
        for item in contents:
            print(item)
    except FileNotFoundError:
        print(f"The directory '{directory_path}' does not exist.")
    except PermissionError:
        print(f"Permission denied to access '{directory_path}'.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Example usage:
directory_path = "/"
print_directory_contents(directory_path)
