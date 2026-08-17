from tkinter import *
from tkinter import filedialog , messagebox as msg

t=Tk()
t.geometry("600x600")
t.minsize(200,200)
t.title("Textpad++")
#t.iconbitmap(r"icon.ico")

def New():
    k.delete(1.0,END)

def Open():
    filename = filedialog.askopenfilename(parent=t,title="Select a Text File",filetypes=[("Text files", "*.txt"),("All files", "*.*")])
    if filename:
        try:
            with open(filename, 'r') as f:
                content=f.read()
                k.delete(1.0,END)
                k.insert(END,content)
        except Exception as e:
            msg.showerror("Error", f"Failed to open/append file.\n{e}")
    else:
        msg.showinfo("Cancelled", "No file selected.")    

def Save():
    file_path = filedialog.asksaveasfilename(parent=t,title="Save your file as...",initialfile="untitled.txt",defaultextension=".txt",filetypes=[("Text files", "*.txt"),("All files", "*.*")])
    if file_path:
        try:
            with open(file_path, 'w') as file:
                file.write(k.get(1.0,END))
        except Exception as e:
            msg.showerror("Error", f"Failed to open/append file.\n{e}")  
    else:
        msg.showinfo("Cancelled", "File not saved.")              

def Exit():
    a=msg.askquestion("Exit","Are you sure you want to exit?")
    if a=="yes":
        msg.showinfo("message","Thank you for use")
        t.destroy()
    else:
        pass

def About():
    msg.showinfo("About","Developer name: Hemant Pandey \nVersion:1.0.0 \nDate of release:03-08-25 \nThank you for download")

mk=Menu(t)
t.config(menu=mk)
mymenu1=Menu(mk,tearoff=0)
mymenu2=Menu(mk,tearoff=0)
mk.add_cascade(label="File",menu=mymenu1)
mk.add_cascade(label="help",menu=mymenu2)
mymenu1.add_command(label="New",command=New)
mymenu1.add_command(label="Open",command=Open)
mymenu1.add_command(label="Save",command=Save)
mymenu1.add_command(label="Exit",command=Exit)
mymenu2.add_command(label="About",command=About)

f=Frame(t)
f.pack(fill="both",expand=True)

k=Text(f,font=("Arial",12),undo=True,state="normal",wrap="word")
k.pack(side="left",fill="both",expand=True)

s=Scrollbar(f,command=k.yview)
s.pack(side=RIGHT,fill=Y)
k.config(yscrollcommand=s.set)

t.mainloop()