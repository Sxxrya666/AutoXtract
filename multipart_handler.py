import re
import os
from utils.get_dir_details import get_all_files_from_folder
from typing import List
from collections import defaultdict
from py7zr import SevenZipFile

def check_multipart_segments_missing(file_name: str, multiparts: list) -> bool: 
    flag = False
    for i in range(0, len(multiparts)):
        num_seg = multiparts[i].split('.')[-1]
        
        if not multiparts[0].split('.')[-1] == '001':
            print(f"First file for current file '{file_name}' is missing! Extraction failed.")
            return False

        if str(i + 1) == num_seg.lstrip('0'): 
            print(f'{i} == {num_seg}')
            flag = True
        else: 
            extn = multiparts[i].split('.')[-2]
            missing_num_seg = multiparts[i].split('.')[-1]
            missing_num_seg = int(missing_num_seg) - 1 
            missing_num_seg = '{:03d}'.format(missing_num_seg) # number padding
            
            print(f" Extraction Failed! A multipart zip file is missing (likely zip segment: `{file_name}.{extn}.{missing_num_seg}`)")
            
            flag = False
            break
    return flag

def extract_multipart(zip_fmt: str, file_name: str, multiparts: List[str]) -> None:
    # input -> list of mutlipart zipfiles
    # output -> folder containing the extracted files
    folder_name = file_name
    for part in multiparts: 
        pass


def handle_multipart(zip_fmt: str) -> None:
    tgt_directory = os.path.join(os.getcwd(), 'multipart_zip_files')
    files_in_dir = get_all_files_from_folder(tgt_directory)
    fname_to_multiparts = defaultdict(list)

    for file in files_in_dir:
        pattern = rf'\.{zip_fmt}\.\d\d\d$'

        if re.search(pattern, file):
            split_zip_name = file.split('.')
            get_zip_filename =  '_'.join(split_zip_name[0:len(split_zip_name) - 2])
            fname_to_multiparts[get_zip_filename].append(file)
            fname_to_multiparts[get_zip_filename].sort()
    
    for file_name, multiparts in fname_to_multiparts.items():
        res = check_multipart_segments_missing(file_name, multiparts)            
        if res: 
            extract_multipart(zip_fmt, file_name, multiparts)
            
handle_multipart('7z')