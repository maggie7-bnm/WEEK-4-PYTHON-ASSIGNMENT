with open("input.txt", "r") as file:
    content = file.read()

print(content)
modified_content = content.upper()
with open("output.txt", "w") as new_file:
    new_file.write(modified_content)

print("Modified content written to output.txt")
