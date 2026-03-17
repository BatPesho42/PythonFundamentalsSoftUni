import os

def get_files(folder, level=1):
    if level == -1:
        return
    for element in os.listdir(folder):
        f = os.path.join(folder, element)
        if os.path.isfile(f):
            extension = os.path.splitext(element)[1]
            if extension not in files:
                files[extension] = []
            files[extension].append(element)
        else:
            get_files(f, level - 1)


files = {}
directory = '../'

get_files(directory)
# for el in os.listdir(directory):
#     f = os.path.join(directory, el)
#     if os.path.isfile(f):
#         extension = el.split(".")[-1]
#         if extension not in files:
#             files[extension] = []
#         files[extension].append(el)
#     else:
#         for elem in os.listdir(f):
#             filename = os.path.join(f, elem)
#             if os.path.isfile(filename):
#                 ext = el.split(".")[-1]
#                 if ext not in files:
#                     files[ext] = []
#                 files[ext].append(elem)

with open(os.path.join(directory, 'report.txt'), 'w') as output:
    for ext, file_names in sorted(files.items()):
        output.write(f'{ext}\n')
        for file_name in sorted(file_names):
            output.write(f'- - - {file_name}\n')