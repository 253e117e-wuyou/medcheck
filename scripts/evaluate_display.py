from pathlib import Path

import matplotlib.pyplot as plt

from medcheck import Medication, MedicationSchedule


def make_schedule(
    completed_count: int,
    total_count: int = 10,
) -> MedicationSchedule:
    """Create a sample medication schedule for evaluation."""
    schedule = MedicationSchedule()

    for i in range(total_count):
        medication = Medication(
            name=f"Medicine {i + 1}",
            timing="After meal",
            dose="1 tablet",
        )

        if i < completed_count:
            medication.mark_completed()

        schedule.add_medication(medication)

    return schedule


def main() -> None:
    total_count = 10
    completed_counts = list(range(total_count + 1))

    all_counts: list[int] = []
    pending_counts: list[int] = []

    for completed_count in completed_counts:
        schedule = make_schedule(completed_count, total_count)

        all_counts.append(len(schedule.medications))
        pending_counts.append(len(schedule.get_pending()))

    plt.figure(figsize=(7, 4))

    plt.plot(
        completed_counts,
        all_counts,
        marker="o",
        label="All medications",
    )

    plt.plot(
        completed_counts,
        pending_counts,
        marker="o",
        label="Pending only",
    )

    plt.xlabel("Number of completed medications")
    plt.ylabel("Number of displayed items")
    plt.title("Effect of the pending-only view")
    plt.legend()
    plt.tight_layout()

    Path("figures").mkdir(exist_ok=True)

    plt.savefig(
        "figures/pending_view_effect.png",
        dpi=200,
    )

    plt.close()


if __name__ == "__main__":
    main()