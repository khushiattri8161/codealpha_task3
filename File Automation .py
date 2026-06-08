import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os
import shutil

def move_files():
    source = filedialog.askdirectory(title="Select Source Folder")
    destination = filedialog.askdirectory(title="Select Destination Folder")

    if not source or not destination:
        return

    jpg_files = [f for f in os.listdir(source)
                 if f.lower().endswith(".jpg")]

    total = len(jpg_files)

    if total == 0:
        messagebox.showinfo("Info", "No JPG files found!")
        return

    progress["maximum"] = total
    progress["value"] = 0

    count = 0

    for file in jpg_files:
        shutil.move(
            os.path.join(source, file),
            os.path.join(destination, file)
        )

        count += 1
        progress["value"] = count
        root.update_idletasks()

    status_label.config(
        text=f"✅ {count} JPG files moved successfully!"
    )

    messagebox.showinfo(
        "Success",
        f"{count} files moved successfully!"
    )

root = tk.Tk()
root.title("Task Automation")
root.geometry("500x300")
root.configure(bg="#1e1e1e")

tk.Label(root,
         text="📂 JPG File Mover",
         font=("Arial", 20, "bold"),
         bg="#1e1e1e",
         fg="white").pack(pady=20)

tk.Button(root,
          text="Move JPG Files",
          command=move_files,
          bg="green",
          fg="white",
          width=20).pack()

progress = ttk.Progressbar(root,
                           length=300,
                           mode="determinate")
progress.pack(pady=20)

status_label = tk.Label(root,
                        text="",
                        bg="#1e1e1e",
                        fg="cyan",
                        font=("Arial", 12))
status_label.pack()

tk.Button(root,
          text="Exit",
          command=root.destroy,
          bg="red",
          fg="white").pack(pady=20)

root.mainloop()