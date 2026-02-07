from obsidian_engine.core.project_json import ProjectJSON


class NoteRenderer:
    def __init__(self, project: ProjectJSON) -> None:
        self.project = project

    def get_asset(self, direction: str) -> str:
        note_skin = self.project.payload.get("note_skin", {})
        assets = note_skin.get("assets", {})
        return assets.get(direction, "")
