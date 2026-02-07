import tkinter as tk
from tkinter import messagebox

from obsidian_engine.core.keybinds import Keybinds
from obsidian_engine.core.input_manager import InputManager
from obsidian_engine.core.project_json import ProjectJSON
from obsidian_engine.ui.options_menu import OptionsMenu
from obsidian_engine.ui.character_creator.select_screen import CharacterSelectScreen


class MainUI:
    def __init__(self, root: tk.Tk, project: ProjectJSON) -> None:
        self.root = root
        self.project = project
        self.frame = tk.Frame(self.root, bg="#2d1f14")
        self.frame.place(relwidth=1, relheight=1)
        self.keybinds = Keybinds(self.project)
        self.keybinds.load()
        self.input_manager = InputManager(self.root, self.keybinds)
        self._build_layout()
        self._register_inputs()

    def _build_layout(self) -> None:
        title = tk.Label(
            self.frame,
            text="Obsidian Engine",
            fg="#f5e6d3",
            bg="#2d1f14",
            font=("Arial", 24, "bold"),
        )
        title.pack(pady=20)

        if self.project.safe_mode:
            safe_label = tk.Label(
                self.frame,
                text=f"Safe Mode enabled due to config error: {self.project.safe_mode_reason}",
                fg="#f38b8b",
                bg="#2d1f14",
                font=("Arial", 12, "bold"),
            )
            safe_label.pack(pady=10)

        options_button = tk.Button(
            self.frame,
            text="Options",
            command=self._open_options,
            bg="#4a3420",
            fg="#f5e6d3",
            font=("Arial", 12, "bold"),
            width=18,
        )
        options_button.pack(pady=10)

        info = tk.Label(
            self.frame,
            text="Press 5 to open Chart Maker / Custom Character Creator selection",
            fg="#d7c3a5",
            bg="#2d1f14",
            font=("Arial", 12),
        )
        info.pack(pady=8)

    def _register_inputs(self) -> None:
        self.root.bind("5", lambda _event: self._open_character_select())
        self.input_manager.register("AUTOSPAM_PREVIEW", self._preview_autospam)
        self.input_manager.register("AUTOSPAM_APPLY", self._apply_autospam)

    def _open_options(self) -> None:
        OptionsMenu(self.root, self.project)

    def _open_character_select(self) -> None:
        CharacterSelectScreen(self.root, self.project)

    def _preview_autospam(self) -> None:
        messagebox.showinfo("Auto Note Spam", "Preview mode activated.")

    def _apply_autospam(self) -> None:
        messagebox.showinfo("Auto Note Spam", "Apply mode activated.")
