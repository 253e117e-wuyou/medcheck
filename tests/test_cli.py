from medcheck import Medication
from medcheck.cli import format_medication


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