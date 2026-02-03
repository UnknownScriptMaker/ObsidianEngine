from obsidian_engine.core.project_json import ProjectJSON


class NoteAssetsLoader:
    def __init__(self, project: ProjectJSON) -> None:
        self.project = project

    def validate(self) -> None:
        note_skin = self.project.payload.get("note_skin", {})
        assets = note_skin.get("assets", {})
        for direction in ["left", "down", "up", "right"]:
            assets.setdefault(direction, "")
        note_skin["assets"] = assets
        self.project.save()
