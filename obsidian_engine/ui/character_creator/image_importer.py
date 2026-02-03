import tkinter as tk
from tkinter import filedialog

from obsidian_engine.core.project_json import ProjectJSON


class ImageImporter:
    def __init__(self, root: tk.Tk, project: ProjectJSON) -> None:
        self.root = root
        self.project = project
        self.window = tk.Toplevel(self.root)
        self.window.title("Character Images")
        self.window.geometry("640x520")
        self.window.configure(bg="#2d1f14")
        self._build_layout()

    def _build_layout(self) -> None:
        title = tk.Label(
            self.window,
            text="Import Character Poses",
            fg="#f5e6d3",
            bg="#2d1f14",
            font=("Arial", 16, "bold"),
        )
        title.pack(pady=20)
        for pose in ["idle", "left", "down", "up", "right"]:
            button = tk.Button(
                self.window,
                text=f"Import {pose.capitalize()} Image",
                command=lambda p=pose: self._import_pose(p),
                bg="#4a3420",
                fg="#f5e6d3",
                font=("Arial", 11, "bold"),
                width=26,
            )
            button.pack(pady=6)

    def _import_pose(self, pose: str) -> None:
        path = filedialog.askopenfilename(title=f"Select {pose} image")
        if not path:
            return
        character = self.project.payload.setdefault("character", {})
        assets = character.setdefault("assets", {})
        assets[pose] = path
        character["character_type"] = "image"
        self.project.save()
