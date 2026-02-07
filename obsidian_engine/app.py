import tkinter as tk

from obsidian_engine.boot.loader_manager import LoaderManager
from obsidian_engine.boot.splash_screen import SplashScreen
from obsidian_engine.core.project_json import ProjectJSON
from obsidian_engine.ui.main_ui import MainUI


class ObsidianApp:
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("Obsidian Engine")
        self.root.geometry("1200x720")
        self.project = ProjectJSON()

    def run(self) -> None:
        splash = SplashScreen(self.root)
        loader = LoaderManager(self.root, self.project)
        splash.show(lambda: loader.run(self._launch_main_ui))
        self.root.mainloop()

    def _launch_main_ui(self) -> None:
        MainUI(self.root, self.project)


