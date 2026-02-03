import tkinter as tk

from obsidian_engine.core.project_json import ProjectJSON
from obsidian_engine.ui.note_creator.manager import NoteCreatorManager


class NoteSelectScreen:
    def __init__(self, root: tk.Tk, project: ProjectJSON) -> None:
        self.root = root
        self.project = project
        self.manager = NoteCreatorManager(self.project)
        self.window = tk.Toplevel(self.root)
        self.window.title("Note Creator")
        self.window.geometry("520x320")
        self.window.configure(bg="#2d1f14")
        self._build_layout()

    def _build_layout(self) -> None:
        title = tk.Label(
            self.window,
            text="Choose a note creation method",
            fg="#f5e6d3",
            bg="#2d1f14",
            font=("Arial", 14, "bold"),
        )
        title.pack(pady=20)

        image_button = tk.Button(
            self.window,
            text="Use Images",
            command=lambda: self.manager.use_images(self.window),
            bg="#4a3420",
            fg="#f5e6d3",
            font=("Arial", 12, "bold"),
            width=18,
        )
        image_button.pack(pady=8)

        draw_button = tk.Button(
            self.window,
            text="Draw Notes",
            command=lambda: self.manager.use_drawer(self.window),
            bg="#4a3420",
            fg="#f5e6d3",
            font=("Arial", 12, "bold"),
            width=18,
        )
        draw_button.pack(pady=8)
