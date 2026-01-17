import tkinter as tk
from tkinter import Menu

def new_file():
    print("New file Created")

def open_file():
    print("File Opened")

def save_file():
    print("File Saved")

def cut():
    print("Text Cut")

def copy():
    print("text copied")

def document():
    print("Doc Details")

def faq():
    print("Here are some FAQs")

window = tk.Tk()
window.geometry("500x500")
window.configure(bg = "white")
window.title("Menus")

#Creating object for Menu Bar
menu_bar = Menu(window) #creating a menu bar on window
window.configure(menu = menu_bar) # associating the menu bar to menu

#Creating File Menu
file_menu = Menu(menu_bar)
menu_bar.add_cascade(label = "File", menu = file_menu)

#Under file adding subsections
file_menu.add_command(label = "New File", command = new_file)
file_menu.add_command(label = "Open File", command = open_file)
file_menu.add_command(label = "Save File", command= save_file)


#Creating Edit Menu
edit_menu = Menu(menu_bar)
menu_bar.add_cascade(label = "Edit", menu = edit_menu)

#Under Edit adding subsections
edit_menu.add_command(label = "Cut", command = cut)
edit_menu.add_command(label = "Copy", command = copy)


#Creating Help Menu
help_menu = Menu(menu_bar)
menu_bar.add_cascade(label= "Help", menu = help_menu)

#Under Help adding subsections
help_menu.add_command(label = "Document", command= document)
help_menu.add_command(label = "FAQs", command= faq)



window.mainloop()