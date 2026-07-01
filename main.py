import tkinter as tk
from tkinter import scrolledtext
from spellchecker import SpellChecker
import string

# Spell checker
spell = SpellChecker()


spell.word_frequency.load_words([
    "Hi",
    "Hello",
    "Imtiaz",
    "Bangladesh",
    "Dhaka",
    "Python",
    "PyCharm",
    "ChatGPT"
])


def check_spelling():
    text = input_box.get("1.0", tk.END).strip()

    if not text:
        return

    words = text.split()
    corrected = []

    custom_words = {
        "Hi", "Hello", "Imtiaz", "Bangladesh",
        "Dhaka", "Python", "PyCharm", "ChatGPT"
    }

    for word in words:

        start = ""
        end = ""


        while word and word[0] in string.punctuation:
            start += word[0]
            word = word[1:]


        while word and word[-1] in string.punctuation:
            end = word[-1] + end
            word = word[:-1]

        if not word:
            corrected.append(start + end)
            continue


        if word in custom_words:
            corrected.append(start + word + end)
            continue

        if word[0].isupper():
            corrected.append(start + word + end)
            continue


        if word.lower() in spell.unknown([word.lower()]):
            suggestion = spell.correction(word.lower())

            if suggestion:
                corrected.append(start + suggestion + end)
            else:
                corrected.append(start + word + end)
        else:
            corrected.append(start + word + end)

    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, " ".join(corrected))
    output_box.config(state="disabled")


def clear_text():
    input_box.delete("1.0", tk.END)

    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.config(state="disabled")


# ---------------- GUI ----------------

root = tk.Tk()
root.title("Spell Checker")
root.geometry("750x550")
root.resizable(False, False)

title = tk.Label(
    root,
    text="English Spell Checker",
    font=("Arial", 20, "bold")
)
title.pack(pady=10)

label1 = tk.Label(
    root,
    text="Enter Text",
    font=("Arial", 12)
)
label1.pack()

input_box = scrolledtext.ScrolledText(
    root,
    width=80,
    height=10,
    font=("Arial", 12)
)
input_box.pack(pady=10)

button_frame = tk.Frame(root)
button_frame.pack()

check_btn = tk.Button(
    button_frame,
    text="Check Spelling",
    width=18,
    bg="green",
    fg="white",
    font=("Arial", 11, "bold"),
    command=check_spelling
)
check_btn.grid(row=0, column=0, padx=10)

clear_btn = tk.Button(
    button_frame,
    text="Clear",
    width=18,
    bg="red",
    fg="white",
    font=("Arial", 11, "bold"),
    command=clear_text
)
clear_btn.grid(row=0, column=1, padx=10)

label2 = tk.Label(
    root,
    text="Corrected Text",
    font=("Arial", 12)
)
label2.pack(pady=10)

output_box = scrolledtext.ScrolledText(
    root,
    width=80,
    height=10,
    font=("Arial", 12)
)
output_box.pack()

output_box.config(state="disabled")

root.mainloop()