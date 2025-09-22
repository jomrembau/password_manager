from tkinter import *
import tkinter as tk

win = tk.Tk()
win.title("Password Manager")
win.config(bg="#1E88E5")
win.geometry("500x300")

for i in range(5):
    win.rowconfigure(i, weight=1)
for j in range(3):
    win.columnconfigure(j, weight=1)

title_label = Label(text="Password Manager",
                    font=("Inter", 25,"bold"),
                    justify="center",
                    bg="#1E88E5",
                    fg="#FAFAFA")
title_label.grid(row=0, column=0, columnspan=3, pady=20)

website_label = Label(text="Website:",
                    font=("Inter", 12, "bold"),
                    bg="#1E88E5",
                    fg="#FAFAFA")
website_label.grid(row=1, column=0, sticky="e", padx=10)

website_entry = Entry(font=("Inter", 12, "bold"),
                    justify="center",
                    bg="#FAFAFA",
                    fg="#212121")
website_entry.grid(row=1, column=1, sticky="w", padx=5)
website_entry.focus_set()

email_label = Label(text="Email / Username:",
                    font=("Inter", 12, "bold"),
                    bg="#1E88E5",
                    fg="#FAFAFA")
email_label.grid(row=2, column=0, sticky="e", padx=10)

email_entry = Entry(font=("Inter", 12, "bold"),
                    justify="center",
                    bg="#FAFAFA",
                    fg="#212121")
email_entry.grid(row=2, column=1, sticky="w", padx=5)

password_label = Label(text="Password:",
                    font=("Inter", 12, "bold"),
                    bg="#1E88E5",
                    fg="#FAFAFA")
password_label.grid(row=3, column=0, sticky="e", padx=10)

password_entry = Entry(font=("Inter", 12, "bold"),
                    justify="center",
                    bg="#FAFAFA",
                    fg="#212121")
password_entry.grid(row=3, column=1, sticky="w", padx=5)

generate_button = Button(text="Generate",
                        font=("Inter", 12, "bold"),
                        bg="#E53935",
                        fg="#FAFAFA")
generate_button.grid(row=3, column=2, sticky="w", padx=5)

add_button = Button(text="Add Password",
                        font=("Inter", 12, "bold"),
                        bg="#43A047",
                        fg="#FAFAFA")
add_button.grid(row=4, column=0, columnspan=3, pady=20)

win.mainloop()
