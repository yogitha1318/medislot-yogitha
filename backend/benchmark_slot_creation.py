from datetime import date, datetime, time, timedelta
from time import perf_counter

from sqlalchemy import delete, select

from app.db.session import SessionLocal
from app.models.doctor import Doctor
from app.models.time_slot import TimeSlot


# Use two separate test dates
BEFORE_DATE = date(2099, 1, 1)
AFTER_DATE = date(2099, 1, 2)

NUMBER_OF_SLOTS = 100
SLOT_DURATION = 5


def generate_test_slots(doctor_id, slot_date):
    """Generate 100 test slots starting at 8 AM."""

    slots = []
    current_datetime = datetime.combine(slot_date, time(8, 0))

    for _ in range(NUMBER_OF_SLOTS):
        slot_start = current_datetime.time()
        current_datetime += timedelta(minutes=SLOT_DURATION)
        slot_end = current_datetime.time()

        slots.append(
            TimeSlot(
                doctor_id=doctor_id,
                slot_date=slot_date,
                start_time=slot_start,
                end_time=slot_end
            )
        )

    return slots


def main():
    doctor_id = int(input("Enter an existing doctor ID: "))

    db = SessionLocal()

    try:
        # Check whether the doctor exists
        doctor = db.scalar(
            select(Doctor).where(Doctor.id == doctor_id)
        )

        if doctor is None:
            print("Doctor not found. Please enter a valid doctor ID.")
            return

        # Make sure the test dates are unused
        for test_date in (BEFORE_DATE, AFTER_DATE):
            existing_slot = db.scalar(
                select(TimeSlot.id)
                .where(
                    TimeSlot.doctor_id == doctor_id,
                    TimeSlot.slot_date == test_date
                )
                .limit(1)
            )

            if existing_slot is not None:
                print(f"Test date {test_date} already contains slots.")
                print("Please choose unused test dates before running.")
                return

        print("\nStarting slot creation benchmark...")
        print(f"Number of slots: {NUMBER_OF_SLOTS}")

        # BEFORE: Individual insert and commit
        start_time = perf_counter()

        for slot in generate_test_slots(doctor_id, BEFORE_DATE):
            db.add(slot)
            db.commit()
            db.refresh(slot)

        before_time = (perf_counter() - start_time) * 1000

        print(f"\nBefore optimization: {before_time:.3f} ms")

        # AFTER: Bulk insert and one commit
        new_slots = generate_test_slots(doctor_id, AFTER_DATE)

        start_time = perf_counter()

        db.add_all(new_slots)
        db.commit()

        for slot in new_slots:
            db.refresh(slot)

        after_time = (perf_counter() - start_time) * 1000

        print(f"After optimization:  {after_time:.3f} ms")

        if before_time > 0:
            improvement = (
                (before_time - after_time) / before_time
            ) * 100

            print(f"Time reduction: {improvement:.2f}%")

    except Exception:
        db.rollback()
        raise

    finally:
        # Remove only the benchmark slots
        db.execute(
            delete(TimeSlot).where(
                TimeSlot.doctor_id == doctor_id,
                TimeSlot.slot_date.in_(
                    [BEFORE_DATE, AFTER_DATE]
                )
            )
        )
        db.commit()
        db.close()

        print("\nBenchmark test slots cleaned up.")


if __name__ == "__main__":
    main()
