import os
import shutil

def process_file(path):
    file_path = path
    folder_path = r'C:\Users\SAMHITHA\Documents\nl query\data store'
    data_store = os.makedirs(folder_path, exist_ok=True)
    dest_path = folder_path + '\\data_set'

    shutil.copy(file_path, dest_path)
    # print(f'stored csv to the location: {dest_path}')
    return dest_path