import tkinter as tk

from obsidian_engine.boot.loading_screen import LoadingScreen
from obsidian_engine.boot.log_system import LogLevel, LogSystem
from obsidian_engine.boot.safe_mode import SafeModeHandler
from obsidian_engine.core.chart_engine import ChartEngine
from obsidian_engine.core.config_loader import ConfigLoader
from obsidian_engine.core.keybinds import Keybinds
from obsidian_engine.core.timing_engine import TimingEngine
from obsidian_engine.core.ui_core import UICore
from obsidian_engine.editor.auto_note_spam import AutoNoteSpamTool


class LoaderManager:
    def __init__(self, root: tk.Tk, project) -> None:
        self.root = root
        self.project = project
        self.log_system = LogSystem()
        self.safe_mode = SafeModeHandler()
        self.loading_screen = LoadingScreen(self.root)
        self.loading_screen.show()
        self.log_system.subscribe(self.loading_screen.append_log)
        self.steps = [
            ("Config loaded", self._load_config),
            ("Keybinds initialized", self._load_keybinds),
            ("Timing engine ready", self._load_timing_engine),
            ("Chart engine ready", self._load_chart_engine),
            ("UI core ready", self._load_ui_core),
            ("Assets loaded", self._load_assets),
            ("Auto Note Spam Tool ready", self._load_autospam),
        ]

    def run(self, on_complete) -> None:
        self._run_step(0, on_complete)

    def _run_step(self, index: int, on_complete) -> None:
        if index >= len(self.steps):
            self.loading_screen.close()
            on_complete()
            return

        description, action = self.steps[index]
        try:
            action()
            self.log_system.emit(LogLevel.INFO, description)
        except Exception as exc:  # noqa: BLE001
            self.safe_mode.activate(str(exc))
            self.log_system.emit(LogLevel.ERROR, f"{description} failed -> Safe Mode enabled")
        progress = int(((index + 1) / len(self.steps)) * 100)
        self.loading_screen.update_progress(progress)
        self.root.after(250, lambda: self._run_step(index + 1, on_complete))

    def _load_config(self) -> None:
        loader = ConfigLoader(self.project)
        loader.load()

    def _load_keybinds(self) -> None:
        Keybinds(self.project).load()

    def _load_timing_engine(self) -> None:
        TimingEngine(self.project).configure()

    def _load_chart_engine(self) -> None:
        ChartEngine(self.project).warmup()

    def _load_ui_core(self) -> None:
        UICore(self.project).prepare()

    def _load_assets(self) -> None:
        self.project.ensure_assets()

    def _load_autospam(self) -> None:
        AutoNoteSpamTool(self.project).prepare()
