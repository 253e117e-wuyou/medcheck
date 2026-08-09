class Medication:
    """一项服药计划。"""

    def __init__(
        self,
        name: str,
        timing: str,
        dose: str,
    ) -> None:
        self.name = name
        self.timing = timing
        self.dose = dose
        self.completed = False

    def mark_completed(self) -> None:
        self.completed = True