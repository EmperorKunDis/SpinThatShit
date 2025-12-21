import tkinter as tk
from tkinter import scrolledtext, messagebox
import subprocess
import threading
import sys

class HiveLauncher:
    def __init__(self, root):
        self.root = root
        self.root.title("HiveBeast Command Center 🦋")
        self.root.geometry("800x600")
        self.root.configure(bg="#1e1e1e")

        # Header
        header = tk.Label(
            root, 
            text="HIVE BEAST: EVOLUTION PROTOCOL", 
            font=("Courier", 20, "bold"),
            bg="#1e1e1e", 
            fg="#00ff00"
        )
        header.pack(pady=20)

        # Instruction
        lbl = tk.Label(
            root, 
            text="PROJECT BRIEF (Edit requirements below):", 
            bg="#1e1e1e", 
            fg="white",
            font=("Arial", 12)
        )
        lbl.pack(anchor="w", padx=20)

        # Text Area
        self.text_area = scrolledtext.ScrolledText(
            root, 
            width=90, 
            height=20, 
            bg="#2d2d2d", 
            fg="#00ff00",
            insertbackground="white",
            font=("Consolas", 12)
        )
        self.text_area.pack(padx=20, pady=10)

        # Load existing brief
        self.load_brief()

        # Buttons Frame
        btn_frame = tk.Frame(root, bg="#1e1e1e")
        btn_frame.pack(pady=20)

        # Save Button
        save_btn = tk.Button(
            btn_frame, 
            text="💾 SAVE BRIEF", 
            command=self.save_brief,
            bg="#444", 
            fg="white", 
            font=("Arial", 12, "bold"),
            padx=20, pady=10
        )
        save_btn.pack(side=tk.LEFT, padx=10)

        # Launch Button
        launch_btn = tk.Button(
            btn_frame, 
            text="🚀 RELEASE THE SWARM", 
            command=self.launch_swarm,
            bg="#d32f2f", 
            fg="white", 
            font=("Arial", 12, "bold"),
            padx=20, pady=10
        )
        launch_btn.pack(side=tk.LEFT, padx=10)

    def load_brief(self):
        try:
            with open("project_brief.md", "r") as f:
                content = f.read()
                self.text_area.insert(tk.END, content)
        except FileNotFoundError:
            self.text_area.insert(tk.END, "# Enter your project requirements here...")

    def save_brief(self):
        content = self.text_area.get("1.0", tk.END)
        with open("project_brief.md", "w") as f:
            f.write(content)
        messagebox.showinfo("Saved", "Project Brief updated successfully!")

    def launch_swarm(self):
        self.save_brief()
        # Close launcher and run the beast
        self.root.destroy()
        print("🦋 HIVE BEAST LAUNCHING IN TERMINAL...")
        subprocess.run([sys.executable, "-m", "HiveBeast.main"])

if __name__ == "__main__":
    root = tk.Tk()
    app = HiveLauncher(root)
    root.mainloop()
