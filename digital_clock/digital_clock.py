from tkinter import *
from time import strftime
import tkinter.messagebox as msg

t=Tk()
t.geometry("485x70")
t.resizable(False,False)
t.title("Digital Clock")
#t.iconbitmap(r"icon.ico")

def About():
    msg.showinfo("About","Developer name: Hemant Pandey \nVersion:1.0.0 \nThank you for download")

def Exit():
    a=msg.askquestion("Exit","Are you sure you want to exit?")
    if a=="yes":
        msg.showinfo("message","Thank you for use")
        t.quit()
    else:
        pass    

mk=Menu(t)
mymenu=Menu(mk,tearoff=0)
mymenu.add_command(label="about",command=About)
mymenu.add_command(label="Exit",command=Exit)
mk.add_cascade(label="help",menu=mymenu)
t.config(menu=mk)

def time():
    a=strftime("%c")
    label.config(text=a)
    label.after(1000,time)

label=Label(t,bg="black",fg="green",font=("arial",30,"bold"))
label.grid(row=0)
time()

t.mainloop()
