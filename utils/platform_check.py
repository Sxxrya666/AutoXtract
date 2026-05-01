import platform

def platform_check():
    if platform.system() == 'Windows':
        print('Operating System is: Windows')
    elif platform.system() == 'Linux':
        print('Operating System is: Linux')
    elif platform.system() == 'Darwin':
        print('🫷 Detected operating System is: MacOS')