from . import Medication


def format_medication(medication: Medication) -> str:
    """服薬予定を表示用の文字列に変換します。"""
    mark = "x" if medication.completed else " "
    return (
        f"[{mark}] {medication.name} | "
        f"{medication.timing} | {medication.dose}"
    )