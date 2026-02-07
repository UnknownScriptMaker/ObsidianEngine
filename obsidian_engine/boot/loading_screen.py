import tkinter as tk
from tkinter import ttk

from obsidian_engine.boot.log_system import LogEntry, LogLevel


class LoadingScreen:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.frame = tk.Frame(self.root, bg="#2d1f14")
        self.progress = ttk.Progressbar(self.frame, mode="determinate", maximum=100)
        self.log_box = tk.Text(
            self.frame,
            height=12,
            bg="#1f150d",
            fg="#f5e6d3",
            font=("Consolas", 10),
        )
        self.title = tk.Label(
            self.frame,
            text="Initializing Obsidian Engine",
            fg="#f5e6d3",
            bg="#2d1f14",
            font=("Arial", 20, "bold"),
        )

    def show(self) -> None:
        self.frame.place(relwidth=1, relheight=1)
        self.title.pack(pady=30)
        self.progress.pack(fill="x", padx=120, pady=10)
        self.log_box.pack(fill="both", expand=True, padx=120, pady=(10, 40))
        self.log_box.configure(state="disabled")

    def update_progress(self, value: int) -> None:
        self.progress["value"] = value
        self.root.update_idletasks()

    def append_log(self, entry: LogEntry) -> None:
        color = {
            LogLevel.INFO: "#9ad1b9",
            LogLevel.WARN: "#f1c27d",
            LogLevel.ERROR: "#f38b8b",
        }.get(entry.level, "#f5e6d3")
        self.log_box.configure(state="normal")
        self.log_box.insert("end", f"[{entry.level}] {entry.message}\n")
        start_index = f"end-{len(entry.message) + len(entry.level) + 4}c"
        end_index = "end"
        self.log_box.tag_add(color, start_index, end_index)
        self.log_box.tag_configure(color, foreground=color)
        self.log_box.configure(state="disabled")
        self.log_box.see("end")

    def close(self) -> None:
        self.frame.destroy()
