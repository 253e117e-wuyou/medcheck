from . import Medication, MedicationSchedule


def format_medication(medication: Medication) -> str:
    """服薬予定を表示用の文字列に変換します。"""
    mark = "x" if medication.completed else " "
    return (
        f"[{mark}] {medication.name} | "
        f"{medication.timing} | {medication.dose}"
    )


def format_schedule(schedule: MedicationSchedule) -> str:
    """服薬予定の一覧を表示用の文字列に変換します。"""
    lines = ["今日の服薬予定"]

    for medication in schedule.medications:
        lines.append(format_medication(medication))

    return "\n".join(lines)