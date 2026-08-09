from medcheck import Medication, MedicationSchedule
from medcheck.cli import (
    format_medication,
    format_schedule,
    format_pending_schedule,
    menu_text,
    main,
    prompt_add_medication,
    prompt_mark_completed,
)


def test_format_pending_medication():
    medication = Medication(
        name="ビタミンC",
        timing="朝食後",
        dose="1錠",
    )

    result = format_medication(medication)

    assert result == "[ ] ビタミンC | 朝食後 | 1錠"


def test_format_completed_medication():
    medication = Medication(
        name="胃薬",
        timing="朝食前",
        dose="1錠",
    )
    medication.mark_completed()

    result = format_medication(medication)

    assert result == "[x] 胃薬 | 朝食前 | 1錠"


def test_format_schedule():
    schedule = MedicationSchedule()

    med1 = Medication(
        name="胃薬",
        timing="朝食前",
        dose="1錠",
    )
    med2 = Medication(
        name="ビタミンC",
        timing="朝食後",
        dose="1錠",
    )
    med2.mark_completed()

    schedule.add_medication(med1)
    schedule.add_medication(med2)

    result = format_schedule(schedule)

    assert result == (
        "今日の服薬予定\n"
        "[ ] 胃薬 | 朝食前 | 1錠\n"
        "[x] ビタミンC | 朝食後 | 1錠"
    )


def test_menu_text():
    result = menu_text()

    assert result == (
        "========================\n"
        "        MedCheck\n"
        "========================\n"
        "1. 服薬予定を追加\n"
        "2. 服薬予定を表示\n"
        "3. 服薬済みにする\n"
        "4. 未服用のみ表示\n"
        "0. 終了"
    )


def test_main_exit(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "0")

    main()

    output = capsys.readouterr().out

    assert "MedCheck" in output
    assert "終了します。" in output


def test_prompt_add_medication(monkeypatch, capsys):
    schedule = MedicationSchedule()

    answers = iter([
        "ビタミンC",
        "朝食後",
        "1錠",
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(answers),
    )

    prompt_add_medication(schedule)

    assert len(schedule.medications) == 1

    medication = schedule.medications[0]
    assert medication.name == "ビタミンC"
    assert medication.timing == "朝食後"
    assert medication.dose == "1錠"

    output = capsys.readouterr().out
    assert "追加しました。" in output


def test_main_add_medication(monkeypatch, capsys):
    answers = iter([
        "1",
        "ビタミンC",
        "朝食後",
        "1錠",
        "0",
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(answers),
    )

    main()

    output = capsys.readouterr().out

    assert "追加しました。" in output
    assert "終了します。" in output


def test_main_show_schedule(monkeypatch, capsys):
    answers = iter([
        "1",
        "ビタミンC",
        "朝食後",
        "1錠",
        "2",
        "0",
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(answers),
    )

    main()

    output = capsys.readouterr().out

    assert "今日の服薬予定" in output
    assert "[ ] ビタミンC | 朝食後 | 1錠" in output


def test_prompt_mark_completed(monkeypatch, capsys):
    schedule = MedicationSchedule()

    medication = Medication(
        name="ビタミンC",
        timing="朝食後",
        dose="1錠",
    )
    schedule.add_medication(medication)

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "1",
    )

    prompt_mark_completed(schedule)

    assert medication.completed is True

    output = capsys.readouterr().out
    assert "服薬済みにしました。" in output


def test_main_mark_medication_completed(monkeypatch, capsys):
    answers = iter([
        "1",
        "ビタミンC",
        "朝食後",
        "1錠",
        "3",
        "1",
        "2",
        "0",
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(answers),
    )

    main()

    output = capsys.readouterr().out

    assert "服薬済みにしました。" in output
    assert "[x] ビタミンC | 朝食後 | 1錠" in output


def test_format_pending_schedule():
    schedule = MedicationSchedule()

    med1 = Medication(
        name="胃薬",
        timing="朝食前",
        dose="1錠",
    )

    med2 = Medication(
        name="ビタミンC",
        timing="朝食後",
        dose="1錠",
    )
    med2.mark_completed()

    schedule.add_medication(med1)
    schedule.add_medication(med2)

    result = format_pending_schedule(schedule)

    assert "胃薬" in result
    assert "ビタミンC" not in result


def test_main_show_pending_medications(monkeypatch, capsys):
    answers = iter([
        "1",
        "胃薬",
        "朝食前",
        "1錠",
        "1",
        "ビタミンC",
        "朝食後",
        "1錠",
        "3",
        "2",
        "4",
        "0",
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(answers),
    )

    main()

    output = capsys.readouterr().out

    pending_section = output.split("未服用の服薬予定")[-1]

    assert "胃薬" in pending_section
    assert "ビタミンC" not in pending_section


def test_main_rejects_invalid_choice(monkeypatch, capsys):
    answers = iter([
        "9",
        "0",
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(answers),
    )

    main()

    output = capsys.readouterr().out

    assert "無効な選択です。0〜4を入力してください。" in output
    assert "終了します。" in output