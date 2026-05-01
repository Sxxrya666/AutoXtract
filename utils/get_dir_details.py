import os

def get_all_files_from_folder(path):
    for file in os.listdir(path):
        # if the file exists, then just yield it one by one
        if os.path.isfile(os.path.join(path, file)): 
            yield file
