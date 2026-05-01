from windows_toasts import WindowsToaster, Toast, ToastAudio
import winsound
from pathlib import Path
import os

def trigger_notif(title, message, *args):
    
    success_notif = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'assets', 'notification_sfx', 'success.wav' )

    failure_notif = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'assets', 'notification_sfx', 'failure.wav' )
    

    toaster = WindowsToaster('AutoXtract')
    newToast = Toast()
    newToast.text_fields = [title, message, ]
    newToast.audio = ToastAudio(silent=True) # Silence the broken native audio
    
    toaster.show_toast(newToast)
    # Play ASYNC so the script doesn't hang, BUT we must keep the script
    # alive for a moment if this is the end of the file.
    winsound.PlaySound(success_notif, winsound.SND_FILENAME | winsound.SND_ASYNC)

trigger_notif('test', 'LAWDAA', 'madarchod')


import time
time.sleep(3)