import tkinter as tk
from tkinter import ttk

from obsidian_engine.core.project_json import ProjectJSON
from obsidian_engine.ui.note_creator.select_screen import NoteSelectScreen


class OptionsMenu:
    def __init__(self, root: tk.Tk, project: ProjectJSON) -> None:
        self.root = root
        self.project = project
        self.window = tk.Toplevel(self.root)
        self.window.title("Options")
        self.window.geometry("720x640")
        self.window.configure(bg="#2d1f14")
        self._build_layout()

    def _build_layout(self) -> None:
        title = tk.Label(
            self.window,
            text="Options",
            fg="#f5e6d3",
            bg="#2d1f14",
            font=("Arial", 18, "bold"),
        )
        title.pack(pady=20)

        categories = [
            "Audio",
            "Performance / Notes Limit",
            "Controls",
            "Note Colors",
            "Graphics / Visuals",
            "Video Rendering",
            "Gameplay",
            "P-Slice Options",
            "H-Slice Options",
            "Export / Import",
        ]
        for category in categories:
            label = tk.Label(
                self.window,
                text=category,
                fg="#d7c3a5",
                bg="#2d1f14",
                font=("Arial", 12, "bold"),
                anchor="w",
            )
            label.pack(fill="x", padx=40, pady=6)

        notes_limit = ttk.Scale(self.window, from_=0, to=2000, orient="horizontal")
        notes_limit.set(0)
        notes_limit.pack(fill="x", padx=40, pady=(0, 20))

        note_creator_button = tk.Button(
            self.window,
            text="Open Custom Notes Creator",
            command=self._open_note_creator,
            bg="#4a3420",
            fg="#f5e6d3",
            font=("Arial", 11, "bold"),
        )
        note_creator_button.pack(pady=10)

    def _open_note_creator(self) -> None:
        NoteSelectScreen(self.window, self.project)
