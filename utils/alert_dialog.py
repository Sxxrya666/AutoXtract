from tkinter import Tk, messagebox 
from pathlib import Path
import os

class UserMessageDisplay:
    def __init__(self ):
        App = Tk()
        App.withdraw() # hides the gui window
        base_path = os.path.dirname(os.path.abspath(__file__))
        icon_path = os.path.abspath(os.path.join(base_path, '..', 'assets', 'images', 'logo.ico'))
        App.iconbitmap(icon_path)
        # App.mainloop()
        
    def show_info(self, title: str, message: str):
        self.res = messagebox.showinfo(title, message)    
        return self.res

    def show_warning(self, title: str, message: str):
        self.res = messagebox.showwarning(title, message)
        return self.res 
    
    def ask_for_retry(self, title: str, message: str):
        self.res = messagebox.askretrycancel(title, message)
        return self.res
    
    def show_error(self, title: str, message: str):
        self.res = messagebox.showerror(title, message)    
        return self.res

    def ask_confirmation(self, title: str, message: str):
        self.res = messagebox.askokcancel(title, message)    
        return self.res



# umd = UserMessageDisplay()
# umd.show_info('', '')