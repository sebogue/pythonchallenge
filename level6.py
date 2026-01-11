import glob
import os
import re
import zipfile

# def read_txt_files_recursive(directory_path):
#     file_contents = {}
#     for file_path in glob.glob(os.path.join(directory_path, '**/*.txt'), recursive=True):
#         try:
#             with open(file_path, 'r') as f:
#                 file_contents[os.path.basename(file_path)] = f.read()
#         except IOError as e:
#             print(f"Error reading file {os.path.basename(file_path)}: {e}")
#     return file_contents

# txt_contents = read_txt_files_recursive('./channel')
# print(txt_contents)
# for content in txt_contents.values():
#     if "Next" in content:
#         continue
#     else:
#         print(content)


# On obtient : Collect the comments
num = '90052'
comments = []
f = zipfile.ZipFile("./channel.zip")
while True:
     content = f.read(num + ".txt").decode("utf-8")
     comments.append(f.getinfo(num + ".txt").comment.decode("utf-8"))
     content
     match = re.search("Next nothing is (\d+)", content)
     if match == None:
         break
     num = match.group(1)
print("".join(comments))