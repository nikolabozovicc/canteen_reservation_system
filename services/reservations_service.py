from datetime import datetime, time

from models.canteen import Canteen
from models.student import Student
from models.reservation import Reservation
from models.db import db
from exceptions.api_error import ApiError

from services.reservation_validators import (
    validate_reservation_payload,
    validate_student,
    validate_canteen,
    validate_datetime_and_duration,
    validate_working_hours_fit,
    validate_no_overlap,
    validate_capacity,
)


def create_reservation_service(data):

    # proveri da polja postoje
    validate_reservation_payload(data)

    # student mora da postoji
    student = validate_student(data["studentId"])

    # canteen mora da postoji
    canteen = validate_canteen(data["canteenId"])

    # validacija datuma, vremena, duration
    reservation_dt, duration = validate_datetime_and_duration(
        data["date"], data["time"], data["duration"]
    )

    # proveri da li menza radi u tom terminu
    validate_working_hours_fit(canteen, reservation_dt, duration)

    # proveri da student nema preklapanja rezervacija
    validate_no_overlap(student.id, reservation_dt, duration)

    # proveri kapacitet menze za taj slot
    validate_capacity(canteen.id, reservation_dt, duration)

    # kreiramo rezervaciju
    reservation = Reservation(
        student_id=student.id,
        canteen_id=canteen.id,
        date=reservation_dt.date(),
        time=reservation_dt.time(),
        duration=duration,
        status="Active",
    )

    db.session.add(reservation)
    db.session.commit()

    return reservation_to_dict(reservation)


def delete_reservation_service(reservation_id, student_id):
    student = Student.query.get(student_id)
    if not student:
        raise ApiError("Student not found", 404)

    reservation = Reservation.query.get(reservation_id)
    if not reservation:
        raise ApiError("Reservation not found", 404)

    if reservation.student_id != student.id:
        raise ApiError("Student is not allowed to cancel this reservation", 403)

    if reservation.status == "Cancelled":
        raise ApiError("Reservation is already cancelled", 400)

    reservation.status = "Cancelled"
    db.session.commit()

    return reservation_to_dict(reservation)


def reservation_to_dict(res):
    return {
        "id": res.id,
        "studentId": res.student_id,
        "canteenId": res.canteen_id,
        "date": res.date.isoformat(),
        "time": res.time.strftime("%H:%M"),
        "duration": res.duration,
        "status": res.status,
    }
