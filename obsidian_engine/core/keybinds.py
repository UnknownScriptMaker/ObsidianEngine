import json
from pathlib import Path
from typing import Dict, List

from obsidian_engine.core.project_json import ProjectJSON


class Keybinds:
    def __init__(self, project: ProjectJSON) -> None:
        self.project = project
        self.data_dir = self.project.data_dir
        self.keybinds_path = self.data_dir / "keybinds.json"
        self.default_path = self.data_dir / "default_keybinds.json"
        self.binds: Dict[str, Dict[str, List[str]]] = {}
        self._ensure_default()

    def _ensure_default(self) -> None:
        if not self.default_path.exists():
            default = {
                "gameplay": {
                    "HIT_LEFT": ["Left"],
                    "HIT_DOWN": ["Down"],
                    "HIT_UP": ["Up"],
                    "HIT_RIGHT": ["Right"],
                },
                "editor": {
                    "PLACE_NOTE": ["Button-1"],
                    "DELETE_NOTE": ["Button-3"],
                    "AUTOSPAM_PREVIEW": ["P"],
                    "AUTOSPAM_APPLY": ["O"],
                },
            }
            self.data_dir.mkdir(parents=True, exist_ok=True)
            self.default_path.write_text(json.dumps(default, indent=2), encoding="utf-8")

    def load(self) -> None:
        if not self.keybinds_path.exists():
            self.binds = json.loads(self.default_path.read_text(encoding="utf-8"))
            self.save()
            return
        self.binds = json.loads(self.keybinds_path.read_text(encoding="utf-8"))

    def save(self) -> None:
        self.keybinds_path.write_text(json.dumps(self.binds, indent=2), encoding="utf-8")

    def update_bind(self, context: str, action: str, keys: List[str]) -> None:
        if context not in self.binds:
            self.binds[context] = {}
        self.binds[context][action] = keys
        self.save()
