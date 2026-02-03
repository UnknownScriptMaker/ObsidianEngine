import tkinter as tk

from obsidian_engine.core.project_json import ProjectJSON
from obsidian_engine.ui.character_creator.manager import CharacterCreatorManager


class CharacterSelectScreen:
    def __init__(self, root: tk.Tk, project: ProjectJSON) -> None:
        self.root = root
        self.project = project
        self.manager = CharacterCreatorManager(self.project)
        self.window = tk.Toplevel(self.root)
        self.window.title("Select Mode")
        self.window.geometry("640x480")
        self.window.configure(bg="#2d1f14")
        self._build_layout()

    def _build_layout(self) -> None:
        title = tk.Label(
            self.window,
            text="Choose a mode",
            fg="#f5e6d3",
            bg="#2d1f14",
            font=("Arial", 18, "bold"),
        )
        title.pack(pady=20)

        chart_button = tk.Button(
            self.window,
            text="Chart Maker",
            command=self._open_chart_maker,
            bg="#4a3420",
            fg="#f5e6d3",
            font=("Arial", 12, "bold"),
            width=20,
        )
        chart_button.pack(pady=10)

        character_button = tk.Button(
            self.window,
            text="Custom Character Creator",
            command=self._open_character_mode,
            bg="#4a3420",
            fg="#f5e6d3",
            font=("Arial", 12, "bold"),
            width=24,
        )
        character_button.pack(pady=10)

    def _open_chart_maker(self) -> None:
        prompt = tk.Toplevel(self.window)
        prompt.title("Chart Maker")
        prompt.geometry("420x220")
        prompt.configure(bg="#2d1f14")
        label = tk.Label(
            prompt,
            text="Chart Maker ready. Select character mode first if needed.",
            fg="#d7c3a5",
            bg="#2d1f14",
            font=("Arial", 11),
        )
        label.pack(pady=40)

    def _open_character_mode(self) -> None:
        mode_window = tk.Toplevel(self.window)
        mode_window.title("Character Creator")
        mode_window.geometry("520x320")
        mode_window.configure(bg="#2d1f14")
        label = tk.Label(
            mode_window,
            text="Choose a creation method",
            fg="#f5e6d3",
            bg="#2d1f14",
            font=("Arial", 14, "bold"),
        )
        label.pack(pady=20)

        image_button = tk.Button(
            mode_window,
            text="Use Images",
            command=lambda: self.manager.use_images(mode_window),
            bg="#4a3420",
            fg="#f5e6d3",
            font=("Arial", 12, "bold"),
            width=18,
        )
        image_button.pack(pady=8)

        draw_button = tk.Button(
            mode_window,
            text="Draw Character",
            command=lambda: self.manager.use_drawer(mode_window),
            bg="#4a3420",
            fg="#f5e6d3",
            font=("Arial", 12, "bold"),
            width=18,
        )
        draw_button.pack(pady=8)
