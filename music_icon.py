import tkinter as tk
from PIL import Image, ImageTk
import pygame

pygame.mixer.init()

def play():
    pygame.mixer.music.load(r"C:\Users\Hi\Downloads\[iSongs.info] 01 - Emitemitemito.mp3")
    pygame.mixer.music.play()

def stop():
    pygame.mixer.music.stop()

root = tk.Tk()
root.title("Simple Music Player")

# Load and resize image
img = Image.open(r"C:\Users\Hi\Downloads\spotify-1759471_640.webp").resize((150, 150))
photo = ImageTk.PhotoImage(img)

tk.Label(root, image=photo).pack()
tk.Button(root, text="▶ Play", command=play, font=("Arial", 12)).pack(pady=5)
tk.Button(root, text="⏹ Stop", command=stop, font=("Arial", 12)).pack(pady=5)

root.mainloop()
