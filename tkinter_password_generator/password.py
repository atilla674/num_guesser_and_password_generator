import tkinter as tk
import random
import string

def generate_password():
    length = 12
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    entry.delete(0, tk.END)
    entry.insert(0, password)

root = tk.Tk()
root.title("Random Password Generator")
root.geometry("400x150")

entry = tk.Entry(root, width=40, font=("Arial", 14))
entry.pack(pady=10)

button = tk.Button(root, text="Generate Password", command=generate_password, font=("Arial", 12))
button.pack(pady=10)

root.mainloop()
