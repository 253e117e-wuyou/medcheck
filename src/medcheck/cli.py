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


def menu_text() -> str:
    """メインメニューの文字列を返します。"""
    return (
        "========================\n"
        "        MedCheck\n"
        "========================\n"
        "1. 服薬予定を追加\n"
        "2. 服薬予定を表示\n"
        "3. 服薬済みにする\n"
        "4. 未服用のみ表示\n"
        "0. 終了"
    )


def main() -> None:
    """MedCheck のコマンドライン画面を起動します。"""
    schedule = MedicationSchedule()

    while True:
        print(menu_text())

        choice = input("\n選択してください: ")

        if choice == "1":
            prompt_add_medication(schedule)

        elif choice == "2":
            print(format_schedule(schedule))

        elif choice == "0":
            print("終了します。")
            break


def prompt_add_medication(schedule: MedicationSchedule) -> None:
    """ユーザー入力から服薬予定を追加します。"""
    name = input("薬の名前: ")
    timing = input("服用タイミング: ")
    dose = input("1回の量: ")

    medication = Medication(
        name=name,
        timing=timing,
        dose=dose,
    )

    schedule.add_medication(medication)

    print("追加しました。")