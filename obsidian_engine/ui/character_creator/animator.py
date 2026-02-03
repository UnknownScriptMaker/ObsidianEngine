from obsidian_engine.core.project_json import ProjectJSON


class CharacterAnimator:
    def __init__(self, project: ProjectJSON) -> None:
        self.project = project

    def get_pose_asset(self, pose: str) -> str:
        character = self.project.payload.get("character", {})
        assets = character.get("assets", {})
        return assets.get(pose, "")
