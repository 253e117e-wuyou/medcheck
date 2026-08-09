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

        elif choice == "3":
            prompt_mark_completed(schedule)

        elif choice == "4":
            print(format_pending_schedule(schedule))

        elif choice == "0":
            print("終了します。")
            break

        else:
            print("無効な選択です。0〜4を入力してください。")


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


def prompt_mark_completed(schedule: MedicationSchedule) -> None:
    """選択した服薬予定を服薬済みにします。"""
    if not schedule.medications:
        print("服薬予定がありません。")
        return

    print("服薬済みにする項目を選んでください。")

    for number, medication in enumerate(schedule.medications, start=1):
        print(f"{number}. {format_medication(medication)}")

    choice = input("番号: ")

    if not choice.isdigit():
        print("無効な番号です。")
        return

    index = int(choice) - 1

    if index < 0 or index >= len(schedule.medications):
        print("無効な番号です。")
        return

    schedule.medications[index].mark_completed()
    print("服薬済みにしました。")


def format_pending_schedule(schedule: MedicationSchedule) -> str:
    """未服用の服薬予定だけを表示用の文字列に変換します。"""
    pending = schedule.get_pending()

    lines = ["未服用の服薬予定"]

    if not pending:
        lines.append("未服用の服薬予定はありません。")
    else:
        for medication in pending:
            lines.append(format_medication(medication))

    return "\n".join(lines)