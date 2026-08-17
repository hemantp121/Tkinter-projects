from tkinter import *
import tkinter.messagebox as msg
import random

t=Tk()

t.geometry("500x500")
t.minsize(450,200)
t.title("Password generator")
#t.iconbitmap(r"password.ico")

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

Label(text="""Warning:-please erase the 0 first and
then enter any value in it otherwise you get error""",font=("arial",10,"bold")).grid(row=0)

Label(text="Enter the length of password",font=("arial",10)).grid(row=1)
l=IntVar()
Entry(textvariable=l).grid(row=1,column=1)

Label(text="Choose character set for your password from these:",font=("arial",10)).grid(row=2)

ch1=IntVar()
Checkbutton(text="Digits",variable=ch1,onvalue=1,offvalue=0).grid(row=3)

ch2=IntVar()
Checkbutton(text="Uppercase letters",variable=ch2,onvalue=1,offvalue=0).grid(row=4)

ch3=IntVar()
Checkbutton(text="Lowercase letters",variable=ch3,onvalue=1,offvalue=0).grid(row=5)

ch4=IntVar()
Checkbutton(text="Special character",variable=ch4,onvalue=1,offvalue=0).grid(row=6)

def submit():
    str1="0123456789"
    str2="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    str3="abcdefghijklmnopqrstuvwxyz"
    str4="!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
    str5=""

    if ch1.get()==1:
        str5+=str1
    if ch2.get()==1:
        str5+=str2
    if ch3.get()==1:
        str5+=str3
    if ch4.get()==1:
        str5+=str4
    elif ch1.get()==0 and ch2.get()==0 and ch3.get()==0 and ch4.get()==0:
        msg.showerror("Error","Something went wrong")

    passwd1=""
    passwd2=""
    passwd3=""
    passwd4=""
    passwd5=""

    for i in range(l.get()):
        passwd1=passwd1+random.choice(str5) 
    print("password 1: ",passwd1)

    for i in range(l.get()):
        passwd2=passwd2+random.choice(str5) 
    print("password 2: ",passwd2)

    for i in range(l.get()):
        passwd3=passwd3+random.choice(str5) 
    print("password 3: ",passwd3)

    for i in range(l.get()):
        passwd4=passwd4+random.choice(str5) 
    print("password 4: ",passwd4)

    for i in range(l.get()):
        passwd5=passwd5+random.choice(str5) 
    print("password 5: ",passwd5)

    with open("passwd.txt","a") as p:
        if ch1.get()==1 or ch2.get()==1 or ch3.get()==1 or ch4.get()==1:
            p.write(f"password 1: {passwd1}\n")
            p.write(f"password 2: {passwd2}\n")
            p.write(f"password 3: {passwd3}\n")
            p.write(f"password 4: {passwd4}\n")
            p.write(f"password 5: {passwd5}\n")    
        elif ch1.get()==0 and ch2.get()==0 and ch3.get()==0 and ch4.get()==0:
            passwd="error"                
            p.write(f"password: {passwd}\n")

Button(text="Submit and save in a file",bg="green",fg="white",command=submit).grid(row=7)

t.mainloop()