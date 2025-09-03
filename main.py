import tkinter as tk
from tkinter import filedialog, messagebox
import threading
import os
from emulator import run_emulator
from config import key_bindings, recent_roms, add_to_recent

root = tk.Tk()
root.title("NESMu")
root.geometry("400x200")

menu_bar = tk.Menu(root)
file_menu = tk.Menu(menu_bar, tearoff=0)
recent_menu = tk.Menu(menu_bar, tearoff=0)
input_menu = tk.Menu(menu_bar, tearoff=0)

def choose_rom():
    path = filedialog.askopenfilename(filetypes=[("NES ROMs", "*.nes")])
    if path:
        add_to_recent(path)
        update_recent_menu()
        threading.Thread(target=run_emulator, args=(path,), daemon=True).start()

def update_recent_menu():
    recent_menu.delete(0, tk.END)
    for path in recent_roms:
        recent_menu.add_command(label=os.path.basename(path), command=lambda p=path: threading.Thread(target=run_emulator, args=(p,), daemon=True).start())

def open_input_config():
    config_window = tk.Toplevel(root)
    config_window.title("Input Configuration")

    for i, (button, default_key) in enumerate(key_bindings.items()):
        tk.Label(config_window, text=button).grid(row=i, column=0)
        entry = tk.Entry(config_window)
        entry.insert(0, default_key)
        entry.grid(row=i, column=1)

        def save_key(b=button, e=entry):
            key_bindings[b] = e.get()

        tk.Button(config_window, text="Save", command=save_key).grid(row=i, column=2)

file_menu.add_command(label="Choose NES ROM", command=choose_rom)
input_menu.add_command(label="Configure Keys", command=open_input_config)

menu_bar.add_cascade(label="File", menu=file_menu)
menu_bar.add_cascade(label="Recent", menu=recent_menu)
menu_bar.add_cascade(label="Input", menu=input_menu)
root.config(menu=menu_bar)

update_recent_menu()
root.mainloop()