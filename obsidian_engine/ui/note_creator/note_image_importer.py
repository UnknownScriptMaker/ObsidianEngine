import tkinter as tk
from tkinter import filedialog

from obsidian_engine.core.project_json import ProjectJSON


class NoteImageImporter:
    def __init__(self, root: tk.Tk, project: ProjectJSON) -> None:
        self.root = root
        self.project = project
        self.window = tk.Toplevel(self.root)
        self.window.title("Note Images")
        self.window.geometry("640x520")
        self.window.configure(bg="#2d1f14")
        self._build_layout()

    def _build_layout(self) -> None:
        title = tk.Label(
            self.window,
            text="Import Note Arrows",
            fg="#f5e6d3",
            bg="#2d1f14",
            font=("Arial", 16, "bold"),
        )
        title.pack(pady=20)
        for direction in ["left", "down", "up", "right"]:
            button = tk.Button(
                self.window,
                text=f"Import {direction.capitalize()} Arrow",
                command=lambda d=direction: self._import_arrow(d),
                bg="#4a3420",
                fg="#f5e6d3",
                font=("Arial", 11, "bold"),
                width=26,
            )
            button.pack(pady=6)

    def _import_arrow(self, direction: str) -> None:
        path = filedialog.askopenfilename(title=f"Select {direction} arrow")
        if not path:
            return
        note_skin = self.project.payload.setdefault("note_skin", {})
        assets = note_skin.setdefault("assets", {})
        assets[direction] = path
        note_skin["note_type"] = "image"
        self.project.save()
