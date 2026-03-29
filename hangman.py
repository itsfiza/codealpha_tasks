import random
import tkinter as tk
from tkinter import messagebox

# Word list (now 7+ words)
words = ["apple", "tiger", "chair", "robot", "plant", "house", "bread", "light"]

# Game setup
word = random.choice(words)
display = ["_"] * len(word)
guessed_letters = []
attempts = 6

# Function to update UI
def update_ui():
    word_label.config(text=" ".join(display))
    attempts_label.config(text=f"Attempts left: {attempts}")
    guessed_label.config(text="Guessed: " + ", ".join(guessed_letters))

# Function for guessing
def guess_letter():
    global attempts
    
    guess = entry.get().lower()
    entry.delete(0, tk.END)

    if not guess or len(guess) != 1:
        messagebox.showwarning("Invalid", "Enter a single letter!")
        return

    if guess in guessed_letters:
        messagebox.showinfo("Info", "Already guessed!")
        return

    guessed_letters.append(guess)

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
    else:
        attempts -= 1

    update_ui()

    # Win/Lose check
    if "_" not in display:
        messagebox.showinfo("🎉 You Win!", f"Word: {word}")
        root.destroy()
    elif attempts == 0:
        messagebox.showerror("💀 Game Over", f"Word was: {word}")
        root.destroy()

# Create window
root = tk.Tk()
root.title("Hangman Game")
root.geometry("420x320")
root.config(bg="#1e1e2f")  # dark background

# Title
title = tk.Label(root, text="🎮 Hangman Game", font=("Arial", 18, "bold"),
                 bg="#1e1e2f", fg="#f5f5f5")
title.pack(pady=10)

# Word display
word_label = tk.Label(root, text="", font=("Courier", 20, "bold"),
                      bg="#1e1e2f", fg="#00ffcc")
word_label.pack(pady=10)

# Attempts
attempts_label = tk.Label(root, text="", font=("Arial", 12),
                          bg="#1e1e2f", fg="#ff4d4d")
attempts_label.pack()

# Guessed letters
guessed_label = tk.Label(root, text="", font=("Arial", 11),
                         bg="#1e1e2f", fg="#ffd966")
guessed_label.pack(pady=5)

# Entry box
entry = tk.Entry(root, font=("Arial", 14), justify="center")
entry.pack(pady=8)

# Button
guess_btn = tk.Button(root, text="Guess", font=("Arial", 12, "bold"),
                      bg="#4CAF50", fg="white", padx=10, pady=5,
                      command=guess_letter)
guess_btn.pack(pady=10)

# Initialize UI
update_ui()

# Run app
root.mainloop()