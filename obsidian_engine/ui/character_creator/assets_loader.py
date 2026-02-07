from obsidian_engine.core.project_json import ProjectJSON


class CharacterAssetsLoader:
    def __init__(self, project: ProjectJSON) -> None:
        self.project = project

    def validate(self) -> None:
        character = self.project.payload.get("character", {})
        assets = character.get("assets", {})
        for pose in ["idle", "left", "down", "up", "right"]:
            assets.setdefault(pose, "")
        character["assets"] = assets
        self.project.save()
