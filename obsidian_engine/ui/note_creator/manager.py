from obsidian_engine.core.project_json import ProjectJSON
from obsidian_engine.ui.note_creator.note_image_importer import NoteImageImporter
from obsidian_engine.ui.note_creator.note_drawing_canvas import NoteDrawingCanvas


class NoteCreatorManager:
    def __init__(self, project: ProjectJSON) -> None:
        self.project = project

    def use_images(self, parent) -> None:
        NoteImageImporter(parent, self.project)

    def use_drawer(self, parent) -> None:
        NoteDrawingCanvas(parent, self.project)
