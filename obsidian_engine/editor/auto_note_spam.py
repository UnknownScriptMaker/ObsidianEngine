from typing import List

from obsidian_engine.core.project_json import ProjectJSON


class AutoNoteSpamTool:
    def __init__(self, project: ProjectJSON) -> None:
        self.project = project

    def prepare(self) -> None:
        self.project.payload.setdefault("autospam", {})

    def generate_notes(
        self,
        start_time: float,
        end_time: float,
        lane_cycle: List[int],
        interval: float,
    ) -> None:
        chart = self.project.payload.setdefault("chart", {})
        notes = chart.setdefault("notes", [])
        time_cursor = start_time
        lane_index = 0
        while time_cursor <= end_time:
            notes.append({"time": time_cursor, "lane": lane_cycle[lane_index], "type": "tap"})
            time_cursor += interval
            lane_index = (lane_index + 1) % len(lane_cycle)
        self.project.save()
