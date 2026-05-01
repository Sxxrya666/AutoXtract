import time
from watchdog.observers import Observer
from watchdog.events import PatternMatchingEventHandler, LoggingEventHandler
from typing import List
from utils.extract_single import extract_single_compressed
from utils.multifolder_selection import multi_select_folder_loc 

def daemon_agent(paths: List = []) -> None:
    """ feed all the paths here to be listening to """

    zip_extn_pattrn = ['*.zip', '*.rar', '*.7z', '*.tar.gz', '*.gz' ]
    ptrn_matching_handler = PatternMatchingEventHandler(patterns=zip_extn_pattrn)

    def on_zipfile_creation(event): # event handler
        print('\n\n')
        print('=' * 5, "🚨 HANDLER FIRED! SNIFFING files..", '=' * 5 )
        print(f'{event=}')
        print(f'{event.src_path=}')    
        print(f'{event.is_directory=}')    
        print(f'{event.dest_path=}')    
        print(f'{event.is_synthetic=}')    
        print('=' * 5, "❌❌❌❌❌", '=' * 5 )
        print('\n\n')
        
        print('starting the extraction process...')
        print('start selecting the target folders to listen...')
        target_workdirs = multi_select_folder_loc()

        if target_workdirs: 
            for workdir in target_workdirs:
                extract_single_compressed(workdir)
            

    # ptrn_matching_handler.on_created = on_zipfile_creation 
    ptrn_matching_handler.on_any_event = on_zipfile_creation

    observer = Observer()

    observer.schedule(ptrn_matching_handler, '.', recursive=False)
    
    print('total paths loaded to agent: ', len(paths))
    path_ctr = 1
    for path in paths:
        print(f'path no {path_ctr} assigned: {path=}')
        observer.schedule(ptrn_matching_handler, path, recursive=False)
        path_ctr+=1

    print("Agent listening...")
    observer.start()

    try:
        if paths: 
            for path in paths:
                extract_single_compressed(path)

        while True:
            print('polling...')
            observer.join(1)
            
    except KeyboardInterrupt as e:
        print('you killed the agent with ctrl+c chief! aborting listening...')

        print('=' * 5)
        print(f"🚨🚨error starts🚨🚨\n\n", e, '\n🚨🚨error ends🚨🚨')
        print('=' * 5)
        observer.stop()
        print('abortion complete!')
    observer.join()

# daemon_agent(['.']) 