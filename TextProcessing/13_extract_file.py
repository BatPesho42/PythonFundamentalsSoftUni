file_path = input().split("\\")

for file_name in file_path:
    if "." in file_name:
        file, extension = file_name.split(".")
        print(f"File name: {file}\nFile extension: {extension}")