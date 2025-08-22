filename = input("Enter the filename to read: ")

try:
    with open(filename, "r") as file:
        content = file.read()
        modified_content = content.upper()
    
    with open("output.txt", "w") as new_file:
        new_file.write(modified_content)
    
    print("Modified content written to output.txt")

except FileNotFoundError:
    print(f"Error: The file '{filename}' does not exist.")
except PermissionError:
    print(f"Error: You don't have permission to read '{filename}'.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")