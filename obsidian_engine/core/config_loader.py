from obsidian_engine.core.project_json import ProjectJSON


class ConfigLoader:
    def __init__(self, project: ProjectJSON) -> None:
        self.project = project

    def load(self) -> None:
        self.project.load()
