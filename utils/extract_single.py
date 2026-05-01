import py7zr
import shutil
import os 
import zipfile
from datetime import datetime
from .get_dir_details import get_all_files_from_folder
from .read_config import read_config

def extract_single_compressed(target_wd):
    try: 
        # detect the file in a particular location
        if not (target_wd):
            print('folder nahi hai . bana') 
        os.chdir(target_wd)
        print(f'the curr pwd now is -> {os.getcwd()}')
        
        counter = 1
        # check if the file is already zipped (meaning if any folder exists with same name as zip file)
        all_files_from_wd = get_all_files_from_folder(path=target_wd)
        for file in all_files_from_wd:
            # if not , unzip it and name the zip file as `filename_timestamp()`
        
            file_name = file.split('.')
            folder_name_from_file = ".".join(file_name[0:-1]) 
            
            if os.path.isdir(folder_name_from_file):
                print(f'skipping "{file[:50]}..." because folder already extracted.')
                continue
            
            if os.path.isdir(folder_name_from_file + '_unzipped_'): # use sqlite's cache here to check and skip
                print(f'current zip file \'{file}\' is extracted since directory already exists!')
                continue

            if file.endswith('.zip'):
                single_file_loc = os.path.join(
                    target_wd, file 
                )

                print(f'{single_file_loc=}')
                zip_obj = zipfile.ZipFile(single_file_loc, 'r') # this is the zip object
                
                tmpstp = datetime.now().strftime('%Y-%m-%d')
                folder_name = folder_name_from_file + "_unzipped_" 
                
                print(f"🔃 Unzipping file extension `.zip`. \nCurrent File: '{file}'")
                # make a check for user option here if they want to create a folder named auto unzipped or not (v2 i guess)
                # zip_obj.extractall(path="auto_unzipped_"+ tmpstp +"/"+ folder_name)
                zip_obj.extractall(path="auto_unzipped_" + "/"+ folder_name)
                zip_obj.close()
 
                #create and move zip file to another directory OR delete it perma OR recycle bin
                if not os.path.isdir('.zips'):
                    os.mkdir('.zips')

                shutil.move(single_file_loc, os.path.join(target_wd, '.zips', file))
                
                print(f"✅ Unzipped '{file}' successfully!\n")

            elif file.endswith('.rar'):
                pass

            elif file.endswith('.7z'):
                single_file_loc = os.path.join(
                    target_wd, file 
                )
                with py7zr.SevenZipFile(file) as zip_file:
                    tmpstp = datetime.now().strftime('%Y-%m-%d') # use this to edit metadata and save to db. 

                    folder_name = folder_name_from_file + "_unzipped_" 
                    something = zip_file.extract(path=single_file_loc)
                    print(f'{something=}')
                    print(f"🔃 Unzipping file extension `.zip` '{file}'...")

                print(f"✅ Unzipped '{file}' successfully!")
                
            elif file.endswith('.gz'):  # for linux
                pass

            else: 
                print("Invalid format or zip file not found!")
                counter-=1 

            counter+=1 

        print('No of files processed: ', counter)
    except Exception as e: 
        print('=' * 5)
        print(f"🚨🚨error starts🚨🚨\n\n", e, '\n\n🚨🚨error ends🚨🚨')
        print('=' * 5)