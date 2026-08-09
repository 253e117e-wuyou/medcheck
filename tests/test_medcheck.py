from medcheck import Medication, MedicationSchedule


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


def test_mark_medication_as_completed():
    medication = Medication(
        name="ビタミンC",
        timing="朝食後",
        dose="1錠",
    )

    medication.mark_completed()

    assert medication.completed is True


def test_add_medication_to_schedule():
    schedule = MedicationSchedule()

    medication = Medication(
        name="ビタミンC",
        timing="朝食後",
        dose="1錠",
    )

    schedule.add_medication(medication)

    assert schedule.medications == [medication]