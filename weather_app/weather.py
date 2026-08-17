from tkinter import *
import requests
from tkinter import messagebox as msg
t=Tk()
t.geometry("900x800")
t.minsize(800,500)
t.title("Weather")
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

def save_in_file():
    try:
        v1=(requests.get(f"https://api.weatherapi.com/v1/current.json?key=fc828069c49d4b5289651225250708&q={var.get()}"))
        v2=f"{v1.text}\n"
        with open("current_weather.txt","a") as f:
            f.write(v2)
            print("There is no error in opening and appending in a file...")
    except EXCEPTION as e:
        msg.showerror("Error", f"Failed to open/append file.\n{e}")

def submit():
    v3=requests.get(f"https://api.weatherapi.com/v1/current.json?key=fc828069c49d4b5289651225250708&q={var.get()}")
    v4=f"{v3.text}\n"
    k.insert(END,v4)

f1=Frame(t)
f1.pack()

Label(f1,text="Please don't forgot to enter your city name in entry.Otherwise it give you error.",font=("arial",10,"bold"),fg="red").grid(row=0,column=0)
Label(f1,text="Enter your city: ",font=("arial",16,"bold")).grid(row=1,column=0)

var=StringVar()
Entry(f1,width=45,textvariable=var).grid(row=1,column=1)

Button(f1,text="save in file",command=save_in_file).grid(row=2,column=0)
Button(f1,text="submit",command=submit).grid(row=2,column=1)

f2=Frame(t)
f2.pack(side="bottom",fill="both",expand=True)

k=Text(f2,font=("Arial",12),undo=True,state="normal",wrap="word")
k.pack(side="left",fill="both",expand=True)

s=Scrollbar(f2,command=k.yview)
s.pack(side=RIGHT,fill=Y)
k.config(yscrollcommand=s.set)

t.mainloop()