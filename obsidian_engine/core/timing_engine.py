from obsidian_engine.core.project_json import ProjectJSON


class TimingEngine:
    def __init__(self, project: ProjectJSON) -> None:
        self.project = project
        self.bpm = 120
        self.offset = 0
        self.scroll_speed = 1.0

    def configure(self) -> None:
        gameplay = self.project.payload.get("gameplay", {})
        self.bpm = gameplay.get("bpm", 120)
        self.offset = gameplay.get("offset", 0)
        self.scroll_speed = gameplay.get("scroll_speed", 1.0)
