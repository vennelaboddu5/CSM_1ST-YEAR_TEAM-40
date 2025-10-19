import tkinter as tk
from tkinter import messagebox
import threading
import time

running = False  # Global flag to control the reminder loop

def reminder_loop(task, delay):
    """Continuously remind the user every 'delay' seconds."""
    global running
    while running:
        time.sleep(delay)
        messagebox.showinfo("Reminder", f"Time to: {task}")

def set_reminder():
    """Start the repeating reminder."""
    global running
    task = task_entry.get().strip()
    delay_str = time_entry.get().strip()

    if not task:
        messagebox.showwarning("Warning", "Please enter a task!")
        return

    if not delay_str.isdigit():
        messagebox.showwarning("Warning", "Please enter time in seconds (numbers only)!")
        return

    delay = int(delay_str)
    if delay <= 0:
        messagebox.showwarning("Warning", "Time must be greater than 0!")
        return

    if running:
        messagebox.showinfo("Info", "Reminder is already running!")
        return

    running = True
    messagebox.showinfo("Reminder Set", f"Reminder for '{task}' every {delay} seconds started.")

    # Run reminder in background thread
    t = threading.Thread(target=reminder_loop, args=(task, delay), daemon=True)
    t.start()

def stop_reminder():
    """Stop the repeating reminder."""
    global running
    if running:
        running = False
        messagebox.showinfo("Stopped", "Reminder stopped.")
    else:
        messagebox.showinfo("Info", "No reminder is running.")

# Create the main window
root = tk.Tk()
root.title("Repeating Reminder App")
root.geometry("360x250")
root.resizable(False, False)

# UI Elements
tk.Label(root, text="Enter your task:", font=("Arial", 12)).pack(pady=5)
task_entry = tk.Entry(root, width=40)
task_entry.pack(pady=5)

tk.Label(root, text="Enter time in seconds:", font=("Arial", 12)).pack(pady=5)
time_entry = tk.Entry(root, width=20)
time_entry.pack(pady=5)

tk.Button(root, text="Start Reminder", command=set_reminder, bg="lightgreen", font=("Arial", 11)).pack(pady=8)
tk.Button(root, text="Stop Reminder", command=stop_reminder, bg="tomato", font=("Arial", 11)).pack(pady=5)

# Run the app
root.mainloop()
