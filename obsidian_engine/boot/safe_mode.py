class SafeModeHandler:
    def __init__(self) -> None:
        self.enabled = False
        self.reason = ""

    def activate(self, reason: str) -> None:
        self.enabled = True
        self.reason = reason

    def reset(self) -> None:
        self.enabled = False
        self.reason = ""
