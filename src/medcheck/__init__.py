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


class MedicationSchedule:
    """複数の服薬予定を管理します。"""

    def __init__(self) -> None:
        self.medications: list[Medication] = []

    def add_medication(self, medication: Medication) -> None:
        self.medications.append(medication)

    def get_by_timing(self, timing: str) -> list[Medication]:
        return [
            medication
            for medication in self.medications
            if medication.timing == timing
        ]

    def get_pending(self) -> list[Medication]:
        return [
            medication
            for medication in self.medications
            if not medication.completed
        ]