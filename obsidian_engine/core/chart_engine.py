from obsidian_engine.core.project_json import ProjectJSON


class ChartEngine:
    def __init__(self, project: ProjectJSON) -> None:
        self.project = project

    def warmup(self) -> None:
        chart = self.project.payload.get("chart", {})
        chart.setdefault("notes", [])
        chart.setdefault("events", [])
        self.project.payload["chart"] = chart
        self.project.save()
