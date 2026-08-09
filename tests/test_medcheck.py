from medcheck import Medication


def test_create_medication():
    medication = Medication(
        name="ビタミンC",
        timing="朝食後",
        dose="1錠",
    )

    assert medication.name == "ビタミンC"
    assert medication.timing == "朝食後"
    assert medication.dose == "1錠"
    assert medication.completed is False