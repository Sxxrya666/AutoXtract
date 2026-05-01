from daemon_agent import daemon_agent
from utils.alert_dialog import UserMessageDisplay
from utils.multifolder_selection import multi_select_folder_loc 

def main():
    try:
        umd = UserMessageDisplay() 
        
        umd.show_info('Starting Folder Selection', 'begin selecting the target folders to listen to...')

        def fetch_tgt_folders():
            print('start selecting the target folders to listen...')
            target_workdirs = multi_select_folder_loc() # save to db

            if target_workdirs: 
                daemon_agent(paths=target_workdirs)
            
        fetch_tgt_folders()

        is_user_retrying= umd.ask_for_retry('No folders selected', 'Do you want to try selecting the folders again?')
        print(f'{is_user_retrying=}')
        while is_user_retrying:
            fetch_tgt_folders()
        
        umd.show_error('no folders detected!', ' agent shutting down listening')
        print('no folders detected. agent shutting down listening')
        
    except Exception as e:
        return f"🚨🚨 Some error occured: {e}"

if __name__ == "__main__":
    main()
