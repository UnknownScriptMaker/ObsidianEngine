from obsidian_engine.core.project_json import ProjectJSON
from obsidian_engine.ui.character_creator.image_importer import ImageImporter
from obsidian_engine.ui.character_creator.drawing_canvas import DrawingCanvas


class CharacterCreatorManager:
    def __init__(self, project: ProjectJSON) -> None:
        self.project = project

    def use_images(self, parent) -> None:
        ImageImporter(parent, self.project)

    def use_drawer(self, parent) -> None:
        DrawingCanvas(parent, self.project)
