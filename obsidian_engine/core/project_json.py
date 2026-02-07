import json
from pathlib import Path
from typing import Any, Dict


class ProjectJSON:
    def __init__(self) -> None:
        self.root_dir = Path(__file__).resolve().parents[2]
        self.data_dir = self.root_dir / "obsidian_engine" / "data"
        self.project_path = self.data_dir / "project.json"
        self.default_path = self.data_dir / "default_project.json"
        self.payload: Dict[str, Any] = {}
        self.safe_mode = False
        self.safe_mode_reason = ""
        self._ensure_default()

    def _ensure_default(self) -> None:
        if not self.default_path.exists():
            default = {
                "metadata": {"project_name": "Obsidian Project", "version": "0.1"},
                "gameplay": {"bpm": 120, "offset": 0, "scroll_speed": 1.0},
                "chart": {"difficulty": "normal", "notes": [], "events": []},
                "character": {
                    "character_id": "default",
                    "character_type": "image",
                    "assets": {
                        "idle": "",
                        "left": "",
                        "down": "",
                        "up": "",
                        "right": "",
                    },
                },
                "note_skin": {
                    "note_skin_id": "default",
                    "note_type": "image",
                    "assets": {
                        "left": "",
                        "down": "",
                        "up": "",
                        "right": "",
                    },
                },
                "autospam": {"mode": "p-slice", "density": 1.0, "interval": 0.25},
            }
            self.data_dir.mkdir(parents=True, exist_ok=True)
            self.default_path.write_text(json.dumps(default, indent=2), encoding="utf-8")

    def load(self) -> None:
        if not self.project_path.exists():
            self.payload = json.loads(self.default_path.read_text(encoding="utf-8"))
            self.save()
            return
        try:
            self.payload = json.loads(self.project_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            self.safe_mode = True
            self.safe_mode_reason = f"JSON parse error: {exc}"
            self.payload = json.loads(self.default_path.read_text(encoding="utf-8"))
            self.save()

    def save(self) -> None:
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.project_path.write_text(json.dumps(self.payload, indent=2), encoding="utf-8")

    def ensure_assets(self) -> None:
        assets_dir = self.root_dir / "obsidian_engine" / "assets"
        assets_dir.mkdir(parents=True, exist_ok=True)
