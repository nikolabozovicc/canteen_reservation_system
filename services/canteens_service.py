from datetime import timedelta

from models.canteen import Canteen
from models.student import Student
from models.reservation import Reservation
from models.db import db
from exceptions.api_error import ApiError
from .canteen_validators import (
    validate_working_hours,
    get_remaining_capacity,
    get_time_slots,
    canteens_validation,
)


def create_canteen_service(student_id, data):
    student = Student.query.get(student_id)
    if not student:
        raise ApiError("Student not found", 404)
    if not student.is_admin:
        raise ApiError("Studient is not admin", 403)

    required = ["name", "location", "capacity", "workingHours"]
    for field in required:
        if field not in data:
            raise ApiError(f"Missing field: {field}", 400)

    validate_working_hours(data["workingHours"])

    canteen = Canteen(
        name=data["name"],
        location=data["location"],
        capacity=data["capacity"],
        working_hours=data["workingHours"],
    )

    db.session.add(canteen)
    db.session.commit()

    return canteen_to_dict(canteen)


def get_all_canteens_service():
    data = [canteen_to_dict(c) for c in Canteen.query.all()]
    return data


def get_canteen_service(canteen_id):
    canteen = Canteen.query.get(canteen_id)
    if not canteen:
        raise ApiError("Canteen not found", 404)

    return canteen_to_dict(canteen)


def update_canteen_service(canteen_id, student_id, data):
    student = Student.query.get(student_id)
    if not student:
        raise ApiError("Student not found", 404)
    if not student.is_admin:
        raise ApiError("Studient is not admin", 403)

    canteen = Canteen.query.get(canteen_id)
    if not canteen:
        raise ApiError("Canteen not found", 404)

    if "name" in data:
        canteen.name = data["name"]

    if "location" in data:
        canteen.location = data["location"]

    if "capacity" in data:
        canteen.capacity = data["capacity"]

    if "workingHours" in data:
        canteen.working_hours = data["workingHours"]

    db.session.commit()

    return canteen_to_dict(canteen)


def delete_canteen_service(canteen_id, student_id):
    student = Student.query.get(student_id)
    if not student:
        raise ApiError("Student not found", 404)
    if not student.is_admin:
        raise ApiError("Studient is not admin", 403)

    canteen = Canteen.query.get(canteen_id)
    if not canteen:
        raise ApiError("Canteen not found", 404)

    reservations = Reservation.query.filter_by(
        canteen_id=canteen_id, status="Active"
    ).all()
    for res in reservations:
        res.status = "Cancelled"

    db.session.delete(canteen)
    db.session.commit()


def get_canteen_status_service(canteen_id, params):
    canteen = Canteen.query.get(canteen_id)
    if not canteen:
        raise ApiError("Canteen not found", 404)

    start_date, end_date, start_time, end_time, duration = canteens_validation(params)

    current_date = start_date
    slots = []
    time_slots = get_time_slots(duration, start_time, end_time, canteen.working_hours)
    while current_date <= end_date:
        for slot in time_slots:
            remaining_capacity = get_remaining_capacity(
                canteen.id, canteen.capacity, current_date, slot[1], duration
            )
            slots.append(
                {
                    "date": current_date.isoformat(),
                    "meal": slot[0],
                    "startTime": slot[1].strftime("%H:%M"),
                    "remainingCapacity": remaining_capacity,
                }
            )

        current_date = current_date + timedelta(days=1)
    result = {"canteenId": canteen.id, "slots": slots}

    return result


def get_all_canteens_status_service(params):

    start_date, end_date, start_time, end_time, duration = canteens_validation(params)

    result = []
    canteens = Canteen.query.order_by(Canteen.id).all()
    for canteen in canteens:
        current_date = start_date
        slots = []
        time_slots = get_time_slots(
            duration, start_time, end_time, canteen.working_hours
        )
        while current_date <= end_date:
            for slot in time_slots:
                remaining_capacity = get_remaining_capacity(
                    canteen.id, canteen.capacity, current_date, slot[1], duration
                )
                slots.append(
                    {
                        "date": current_date.isoformat(),
                        "meal": slot[0],
                        "startTime": slot[1].strftime("%H:%M"),
                        "remainingCapacity": remaining_capacity,
                    }
                )

            current_date = current_date + timedelta(days=1)
        result.append({"canteenId": canteen.id, "slots": slots})

    return result


def canteen_to_dict(canteen):
    return {
        "id": canteen.id,
        "name": canteen.name,
        "location": canteen.location,
        "capacity": canteen.capacity,
        "workingHours": canteen.working_hours,
    }
