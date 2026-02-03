import tkinter as tk


class SplashScreen:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.frame = tk.Frame(self.root, bg="#3b2a1a")
        self.logo = tk.Label(
            self.frame,
            text="Obsidian Engine",
            fg="#f5e6d3",
            bg="#3b2a1a",
            font=("Arial", 32, "bold"),
        )
        self.subtitle = tk.Label(
            self.frame,
            text="Loading...",
            fg="#d7c3a5",
            bg="#3b2a1a",
            font=("Arial", 14),
        )

    def show(self, on_complete) -> None:
        self.frame.place(relwidth=1, relheight=1)
        self.logo.place(relx=0.5, rely=0.45, anchor="center")
        self.subtitle.place(relx=0.5, rely=0.55, anchor="center")
        self.root.after(1200, lambda: self._finish(on_complete))

    def _finish(self, on_complete) -> None:
        self.frame.destroy()
        on_complete()
