from tkinter import *
from tkinter import messagebox as msg
import pyttsx3
from PyPDF2 import PdfReader
import threading
import time

t = Tk()
engine = pyttsx3.init()
# Control variables
stp = False
paused = False
tts_thread = None
current_page = 0
current_chunk = 0
pdf_pages = []
file_path = ""

def About():
    msg.showinfo("About", "Developer name: Hemant Pandey \nVersion:2.0.0 \nAdded Pause/Resume/Jump features")

def Exit():
    if msg.askquestion("Exit", "Are you sure you want to exit?") == "yes":
        msg.showinfo("message", "Thank you for use")
        t.quit()

mk = Menu(t)
mymenu = Menu(mk, tearoff=0)
mymenu.add_command(label="about", command=About)
mymenu.add_command(label="Exit", command=Exit)
mk.add_cascade(label="help", menu=mymenu)
t.config(menu=mk)

t.geometry("750x450")
t.minsize(650, 250)
t.title("Pdf2audio")
#t.iconbitmap(r"icon.ico")

Label(t, text="Enter the full path of PDF file: ", font=("arial", 12, "bold")).pack(pady=10)
var = StringVar()
Entry(t, textvariable=var, width=60).pack(pady=5)

progress_label = Label(t, text="Progress: Not started", fg="blue", font=("arial", 10))
progress_label.pack(pady=5)

# --- Button functions ---
def stop():
    global stp, paused
    stp = True
    paused = False
    engine.stop()

def pause():
    global paused
    paused = True
    engine.stop()

def resume():
    global paused
    if paused:
        paused = False

def jump_to_page():
    global current_page, current_chunk, paused, stp
    try:
        page_num = int(jump_var.get()) - 1
        if 0 <= page_num < len(pdf_pages):
            stop()
            time.sleep(0.2)  # Allow stop to take effect
            current_page = page_num
            current_chunk = 0
            paused = False
            stp = False
            start_tts_thread()
        else:
            msg.showerror("Error", "Invalid page number")
    except ValueError:
        msg.showerror("Error", "Enter a valid page number")

# --- TTS worker ---
def tts_worker():
    global stp, paused, current_page, current_chunk
    stp = False
    paused = False
    while current_page < len(pdf_pages) and not stp:
        chunks = pdf_pages[current_page]
        while current_chunk < len(chunks) and not stp:
            if paused:
                time.sleep(0.1)
                continue
            progress_label.config(text=f"Progress: Page {current_page+1}/{len(pdf_pages)}, Chunk {current_chunk+1}/{len(chunks)}")
            engine.say(chunks[current_chunk])
            engine.runAndWait()
            current_chunk += 1
        current_chunk = 0
        current_page += 1
    progress_label.config(text="Progress: Finished or stopped")

# --- Start TTS Thread ---
def start_tts_thread():
    global tts_thread
    if tts_thread and tts_thread.is_alive():
        msg.showinfo("Info", "Already reading. Please stop or pause first.")
        return
    tts_thread = threading.Thread(target=tts_worker)
    tts_thread.start()

# --- Load PDF ---
def load():
    global pdf_pages, file_path, current_page, current_chunk
    file_path = var.get()
    try:
        with open(file_path, "rb") as f:
            reader = PdfReader(f)
            pdf_pages = []
            for page in reader.pages:
                text = page.extract_text()
                if text:
                    pdf_pages.append(text.split('. '))
                else:
                    pdf_pages.append([])
            current_page = 0
            current_chunk = 0
            start_tts_thread()
            label.config(text=f"Loaded: {file_path}")
    except FileNotFoundError:
        msg.showerror("Error", "File not found. Please check the path.")

# --- Buttons ---
Button(t, text="Load", command=load, width=10).pack(pady=5)
Button(t, text="Stop", command=stop, width=10).pack(pady=5)
Button(t, text="Pause", command=pause, width=10).pack(pady=5)
Button(t, text="Resume", command=resume, width=10).pack(pady=5)

# Jump to Page controls
jump_frame = Frame(t)
jump_frame.pack(pady=10)
jump_var = StringVar()
Entry(jump_frame, textvariable=jump_var, width=5).pack(side=LEFT, padx=5)
Button(jump_frame, text="Jump to Page", command=jump_to_page).pack(side=LEFT)

label = Label(t, text="No PDF loaded", fg="green", font=("arial", 10))
label.pack(pady=10)

t.mainloop()