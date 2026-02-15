import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

folder_path = ""

def select_folder():
    global folder_path
    folder_path = filedialog.askdirectory()
    folder_label.config(text=folder_path)

def preview_files():
    if not folder_path:
        messagebox.showerror("Error", "Select a folder first!")
        return
    
    new_name = name_entry.get()
    digits = digit_option.get()

    if not new_name:
        messagebox.showerror("Error", "Enter a new name!")
        return

    preview_box.delete(0, tk.END)

    files = os.listdir(folder_path)
    count = 1

    for file in files:
        old_path = os.path.join(folder_path, file)

        if os.path.isfile(old_path):
            extension = os.path.splitext(file)[1]
            number = str(count).zfill(int(digits))
            new_file = f"{new_name}_{number}{extension}"
            preview_box.insert(tk.END, f"{file}  ➜  {new_file}")
            count += 1

def rename_files():
    if not folder_path:
        messagebox.showerror("Error", "Select a folder first!")
        return
    
    new_name = name_entry.get()
    digits = digit_option.get()

    if not new_name:
        messagebox.showerror("Error", "Enter a new name!")
        return

    files = os.listdir(folder_path)
    count = 1

    for file in files:
        old_path = os.path.join(folder_path, file)

        if os.path.isfile(old_path):
            extension = os.path.splitext(file)[1]
            number = str(count).zfill(int(digits))
            new_file = f"{new_name}_{number}{extension}"
            new_path = os.path.join(folder_path, new_file)
            os.rename(old_path, new_path)
            count += 1

    messagebox.showinfo("Success", "Files renamed successfully!")
    preview_box.delete(0, tk.END)

# ---- WINDOW ----
window = tk.Tk()
window.title("Professional File Renamer v2.0")
window.geometry("600x500")
window.configure(bg="#1e1e1e")

style = ttk.Style()
style.theme_use("clam")
style.configure("TButton", background="#333", foreground="white")
style.configure("TLabel", background="#1e1e1e", foreground="white")

# Select Folder
select_btn = ttk.Button(window, text="Select Folder", command=select_folder)
select_btn.pack(pady=10)

folder_label = ttk.Label(window, text="No folder selected", wraplength=500)
folder_label.pack()

# File Name
ttk.Label(window, text="Enter New File Name:").pack(pady=10)
name_entry = tk.Entry(window, bg="#333", fg="white", insertbackground="white")
name_entry.pack()

# Digit Option
ttk.Label(window, text="Number Format (Digits):").pack(pady=5)
digit_option = ttk.Combobox(window, values=["1", "2", "3"])
digit_option.current(1)
digit_option.pack()

# Buttons
preview_btn = ttk.Button(window, text="Preview", command=preview_files)
preview_btn.pack(pady=10)

rename_btn = ttk.Button(window, text="Rename Files", command=rename_files)
rename_btn.pack(pady=10)

# Preview Box
preview_box = tk.Listbox(window, width=80, height=12, bg="#2d2d2d", fg="white")
preview_box.pack(pady=10)

window.mainloop()
