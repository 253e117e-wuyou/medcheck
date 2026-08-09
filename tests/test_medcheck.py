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


def test_get_medications_by_timing():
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
    med3 = Medication(
        name="薬A",
        timing="朝食後",
        dose="2錠",
    )

    schedule.add_medication(med1)
    schedule.add_medication(med2)
    schedule.add_medication(med3)

    result = schedule.get_by_timing("朝食後")

    assert result == [med2, med3]


def test_get_pending_medications():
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

    schedule.add_medication(med1)
    schedule.add_medication(med2)

    med1.mark_completed()

    result = schedule.get_pending()

    assert result == [med2]