import requests
from bs4 import BeautifulSoup
import tkinter as tk
from tkinter import messagebox, scrolledtext

def lookup_word(word):
    url = f"https://www.vocabulary.com/dictionary/{word}"
    response = requests.get(url)

    if response.status_code != 200:
        return f"❌ Failed to retrieve data for '{word}'."

    soup = BeautifulSoup(response.text, 'html.parser')

    # Extract definitions
    short_def = soup.find("p", class_="short")
    long_def = soup.find("p", class_="long")

    result = f"📘 Word: {word}\n\n"
    if short_def:
        result += f"📖 Definition:\n{short_def.text.strip()}\n\n"
    else:
        result += "⚠️ No short definition found.\n\n"

    if long_def:
        result += f"📝 Explanation:\n{long_def.text.strip()}"
    else:
        result += "⚠️ No long explanation found."

    return result

def on_lookup():
    word = word_entry.get().strip()
    if not word:
        messagebox.showwarning("Input Error", "Please enter a word.")
        return

    result = lookup_word(word)
    output_text.config(state=tk.NORMAL)
    output_text.delete(1.0, tk.END)
    output_text.insert(tk.END, result)
    output_text.config(state=tk.DISABLED)

# Create GUI
root = tk.Tk()
root.title("🧠 Word Lookup Dictionary")
root.geometry("600x400")

# Input
tk.Label(root, text="Enter a word:", font=("Arial", 12)).pack(pady=5)
word_entry = tk.Entry(root, font=("Arial", 14), width=30)
word_entry.pack(pady=5)

# Button
lookup_btn = tk.Button(root, text="Look Up", command=on_lookup, font=("Arial", 12), bg="#4CAF50", fg="white")
lookup_btn.pack(pady=10)

# Output
output_text = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=70, height=15, font=("Arial", 11))
output_text.pack(padx=10, pady=10)
output_text.config(state=tk.DISABLED)

# Start the GUI loop
root.mainloop()