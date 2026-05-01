from typing import List
import os 
from tkinter import filedialog
from utils.read_config import read_config
from utils.alert_dialog import UserMessageDisplay 

# from alert_dialog import ask_confirmation

CONFIG_OPTIONS = read_config()

def multi_select_folder_loc():
    win_username = os.getenv('username')
    # on click of a gui button or a cli command, execute this function

    enable_defaults = ''
    is_selection_incomplete = True 

    # store in db so that if i try to zip a same file again, it should not zip again and ask for overwrites to avoid mess. 
    target_workdirs = []
    
    if enable_defaults: 
        target_workdirs.append(f'C:/Users/{win_username}/Documents') 
        target_workdirs.append(f'C:/Users/{win_username}/Desktop') 
        target_workdirs.append(f'C:/Users/{win_username}/Downloads')
    
    try: 
        while is_selection_incomplete: 
            title_msg = f'Select directory location to set listener [Press "Cancel" or "X" to abort selection]' 

            umd = UserMessageDisplay() 

            custom_path_selector = filedialog.askdirectory(title=title_msg, mustexist=True) 
            # print(f'{filedialog.dialogstates.copy()=}') # the hell is this

            if custom_path_selector:
                if ( custom_path_selector in target_workdirs): 
                    umd.show_warning('Duplicate selection', 'Directory is already chosen. Choose anything other than this.')
                    print('Directory is already chosen. Choose anything other than this.')
                    continue

                target_workdirs.append(custom_path_selector)
                is_selection_incomplete  = custom_path_selector
                
                # save all the paths to db 
                # check if same path is selected, show popup that already chosen
                print(f'You selected the directory: {custom_path_selector=}')
            else: 
                umd.show_info('Folder selection cancelled', 'You cancelled the file selection. Saving all the paths and quitting.')
                print('You cancelled the file selection. Saving all the paths and quitting.')
                print(f'final target_workdir is 🚨🚨: {target_workdirs}')
                return target_workdirs; 

    except Exception as e:
        print(f"🚨 error from function `{multi_select_folder_loc.__name__}`: ", e)
    # finally: 
    #     print('Exiting the folder selection... ')
    #     sys.exit(1)