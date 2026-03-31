import tkinter as tk
from tkinter import filedialog
import pygame

# Initialize pygame mixer
pygame.mixer.init()

class MusicPlayer:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Python Music Player")
        self.root.geometry("400x200")

        self.current_file = None
        self.is_paused = False

        # Buttons
        tk.Button(root, text="Open File", command=self.open_file, width=20).pack(pady=10)
        tk.Button(root, text="Play", command=self.play_music, width=20).pack(pady=5)
        tk.Button(root, text="Pause / Resume", command=self.pause_resume, width=20).pack(pady=5)
        tk.Button(root, text="Stop", command=self.stop_music, width=20).pack(pady=5)

        # Label
        self.label = tk.Label(root, text="No file selected", fg="gray")
        self.label.pack(pady=10)

    def open_file(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Audio Files", "*.mp3 *.wav *.ogg")]
        )
        if file_path:
            self.current_file = file_path
            self.label.config(text=f"Loaded: {file_path.split('/')[-1]}")

    def play_music(self):
        if self.current_file:
            pygame.mixer.music.load(self.current_file)
            pygame.mixer.music.play()
            self.is_paused = False

    def pause_resume(self):
        if pygame.mixer.music.get_busy():
            if not self.is_paused:
                pygame.mixer.music.pause()
                self.is_paused = True
            else:
                pygame.mixer.music.unpause()
                self.is_paused = False

    def stop_music(self):
        pygame.mixer.music.stop()

# Run the app
root = tk.Tk()
app = MusicPlayer(root)
root.mainloop()
