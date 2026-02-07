from obsidian_engine.core.project_json import ProjectJSON


class UICore:
    def __init__(self, project: ProjectJSON) -> None:
        self.project = project

    def prepare(self) -> None:
        if "ui" not in self.project.payload:
            self.project.payload["ui"] = {"theme": "toxxer"}
            self.project.save()
