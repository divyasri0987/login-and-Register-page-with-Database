from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import time
import os
import sys  # for reading command-line arguments

class ThankYou:
    def __init__(self, root, username="User"):
        self.root = root
        self.root.title("Welcome Page")
        self.root.geometry("600x400+450+200")
        self.root.config(bg="white")

        # ---- Top Label ----
        Label(self.root, text="🎉 THANK YOU 🎉", 
              font=("times new roman", 30, "bold"), 
              fg="green", bg="white").pack(pady=20)

        # ---- Welcome Text ----
        self.lbl_msg = Label(self.root, 
                             text=f"Welcome, {username}!", 
                             font=("times new roman", 22, "bold"), 
                             fg="#333", bg="white")
        self.lbl_msg.pack(pady=10)

        Label(self.root, text="You have successfully logged in.",
              font=("times new roman", 16),
              bg="white", fg="gray").pack(pady=5)

        # ---- Progress bar ----
        self.progress = ttk.Progressbar(self.root, orient=HORIZONTAL, length=400, mode='determinate')
        self.progress.pack(pady=20)
        self.fill_progress()

        # ---- Buttons ----
        frame = Frame(self.root, bg="white")
        frame.pack(pady=10)

        Button(frame, text="Continue", font=("times new roman", 14, "bold"),
               bg="green", fg="white", width=12, command=self.continue_app).grid(row=0, column=0, padx=10)
        Button(frame, text="Exit", font=("times new roman", 14, "bold"),
               bg="red", fg="white", width=12, command=self.root.destroy).grid(row=0, column=1, padx=10)

    def fill_progress(self):
        for i in range(0, 101, 10):
            self.progress['value'] = i
            self.root.update_idletasks()
            time.sleep(0.05)

    def continue_app(self):
        messagebox.showinfo("Next Step", "You can now open your Dashboard.")
        self.root.destroy()
        # Example: os.system("python dashboard.py")

if __name__ == "__main__":
    username = "User"
    if len(sys.argv) > 1:
        username = sys.argv[1]  # get email/name passed from login.py

    root = Tk()
    ThankYou(root, username=username)
    root.mainloop()
