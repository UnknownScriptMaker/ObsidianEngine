import tkinter as tk
from typing import Callable, Dict, List

from obsidian_engine.core.keybinds import Keybinds


class InputManager:
    def __init__(self, root: tk.Tk, keybinds: Keybinds) -> None:
        self.root = root
        self.keybinds = keybinds
        self.handlers: Dict[str, Callable[[], None]] = {}
        self._bind_keys()

    def _bind_keys(self) -> None:
        for context, actions in self.keybinds.binds.items():
            for action, keys in actions.items():
                for key in keys:
                    self.root.bind(key, lambda _event, act=action: self._handle(act))

    def _handle(self, action: str) -> None:
        handler = self.handlers.get(action)
        if handler:
            handler()

    def register(self, action: str, callback: Callable[[], None]) -> None:
        self.handlers[action] = callback

    def refresh(self) -> None:
        self.root.unbind_all("<Key>")
        self._bind_keys()
