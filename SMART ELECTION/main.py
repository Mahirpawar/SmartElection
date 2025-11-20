import tkinter as tk
import subprocess
import os

# Get the directory of the current script
base_dir = os.path.dirname(os.path.abspath(__file__))

# Function to run add_faces.py
def run_add_faces():
    subprocess.Popen(["python", os.path.join(base_dir, "add_faces.py")])

# Function to run give_vote.py
def run_give_vote():
    subprocess.Popen(["python", os.path.join(base_dir, "give_vote.py")])

# Create main window
root = tk.Tk()
root.title("Smart Election System")
root.geometry("600x500")
root.configure(bg="#E3F2FD")  # Light Blue Background

# Title Label
title_label = tk.Label(root, text="Welcome to Mahir's Smart Election System", font=("Arial", 18, "bold"), 
                        bg="#E3F2FD", fg="#0D47A1")
title_label.pack(pady=20)

# Subtitle
subtitle_label = tk.Label(root, text="Choose an Option", font=("Arial", 16), bg="#E3F2FD", fg="#1565C0")
subtitle_label.pack(pady=10)

# Frame for buttons
frame = tk.Frame(root, bg="#E3F2FD")
frame.pack(pady=30)

# Button Styling with Hover Effect
def on_enter(e):
    e.widget["background"] = "#64B5F6"  # Light Blue on hover

def on_leave(e):
    e.widget["background"] = "#1E88E5"  # Original Blue

# Buttons
register_button = tk.Button(frame, text="Register Face", font=("Arial", 14), bg="#1E88E5", fg="white",
                            width=20, height=2, relief="raised", borderwidth=3, command=run_add_faces)
register_button.pack(pady=10)
register_button.bind("<Enter>", on_enter)
register_button.bind("<Leave>", on_leave)

vote_button = tk.Button(frame, text="Give Vote", font=("Arial", 14), bg="#1E88E5", fg="white",
                        width=20, height=2, relief="raised", borderwidth=3, command=run_give_vote)
vote_button.pack(pady=10)
vote_button.bind("<Enter>", on_enter)
vote_button.bind("<Leave>", on_leave)

# Run Tkinter Event Loop
root.mainloop()
