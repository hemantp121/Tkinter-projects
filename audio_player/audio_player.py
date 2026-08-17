from tkinter import *
from tkinter import filedialog
from pygame import mixer

t=Tk()
mixer.init()

def load():
    global file
    file = filedialog.askopenfilename(filetypes=[("Audio Files", "*.mp3 *.wav")])
    if file:
        mixer.music.load(file)
        label.config(text=f"Loaded:{file}")

def play():
    if file:
        mixer.music.play()
        label.config(text="Playing")

def pause():
    mixer.music.pause()
    label.config(text="Paused")

def unpause():
    mixer.music.unpause()
    label.config(text="Unpaused")

def stop():
    mixer.music.stop()
    label.config(text="Stopped")

t.title("Audio Player")
t.geometry("350x250")
t.resizable(False, False)
#t.iconbitmap(r"icon.ico")

Button(t, text="Load", command=load).pack(pady=10)
Button(t, text="Play", command=play).pack(pady=5)
Button(t, text="Pause", command=pause).pack(pady=5)
Button(t, text="Unpause", command=unpause).pack(pady=5)
Button(t, text="Stop", command=stop).pack(pady=5)

label = Label(t, text="No music loaded", fg="blue")
label.pack(pady=10)

t.mainloop()
