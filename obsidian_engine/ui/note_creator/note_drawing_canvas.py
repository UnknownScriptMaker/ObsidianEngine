import tkinter as tk
from tkinter import colorchooser

from obsidian_engine.core.project_json import ProjectJSON


class NoteDrawingCanvas:
    def __init__(self, root: tk.Tk, project: ProjectJSON) -> None:
        self.root = root
        self.project = project
        self.window = tk.Toplevel(self.root)
        self.window.title("Draw Notes")
        self.window.geometry("820x600")
        self.window.configure(bg="#2d1f14")
        self.brush_color = "#ffffff"
        self.brush_size = 6
        self.current_direction = "left"
        self._build_layout()

    def _build_layout(self) -> None:
        toolbar = tk.Frame(self.window, bg="#2d1f14")
        toolbar.pack(side="top", fill="x")

        direction_label = tk.Label(
            toolbar,
            text="Arrow:",
            fg="#f5e6d3",
            bg="#2d1f14",
        )
        direction_label.pack(side="left", padx=8)

        self.direction_var = tk.StringVar(value=self.current_direction)
        direction_menu = tk.OptionMenu(
            toolbar,
            self.direction_var,
            "left",
            "down",
            "up",
            "right",
            command=self._switch_direction,
        )
        direction_menu.pack(side="left")

        color_button = tk.Button(
            toolbar,
            text="Color",
            command=self._choose_color,
            bg="#4a3420",
            fg="#f5e6d3",
        )
        color_button.pack(side="left", padx=8)

        size_scale = tk.Scale(
            toolbar,
            from_=2,
            to=20,
            orient="horizontal",
            command=self._set_brush_size,
        )
        size_scale.set(self.brush_size)
        size_scale.pack(side="left", padx=8)

        clear_button = tk.Button(
            toolbar,
            text="Clear",
            command=self._clear_canvas,
            bg="#4a3420",
            fg="#f5e6d3",
        )
        clear_button.pack(side="left", padx=8)

        self.canvas = tk.Canvas(self.window, bg="#1f150d", width=760, height=480)
        self.canvas.pack(pady=20)
        self.canvas.bind("<B1-Motion>", self._draw)

    def _draw(self, event) -> None:
        x1 = event.x - self.brush_size
        y1 = event.y - self.brush_size
        x2 = event.x + self.brush_size
        y2 = event.y + self.brush_size
        self.canvas.create_oval(x1, y1, x2, y2, fill=self.brush_color, outline="")

    def _choose_color(self) -> None:
        color = colorchooser.askcolor()[1]
        if color:
            self.brush_color = color

    def _set_brush_size(self, value: str) -> None:
        self.brush_size = int(value)

    def _clear_canvas(self) -> None:
        self.canvas.delete("all")

    def _switch_direction(self, direction: str) -> None:
        self.current_direction = direction
        note_skin = self.project.payload.setdefault("note_skin", {})
        note_skin["note_type"] = "draw"
        note_skin.setdefault("drawn_arrows", {})[direction] = "drawn"
        self.project.save()
