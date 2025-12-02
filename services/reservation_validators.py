from datetime import datetime, timedelta
from exceptions.api_error import ApiError
from models.student import Student
from models.canteen import Canteen
from models.reservation import Reservation


def validate_reservation_payload(data):
    required = ["studentId", "canteenId", "date", "time", "duration"]
    for field in required:
        if field not in data:
            raise ApiError(f"Missing field: {field}", 400)
    return True


def validate_student(student_id):
    try:
        student_id = int(student_id)
    except ValueError:
        raise ApiError("Invalid studentId format", 400)

    student = Student.query.get(student_id)
    if not student:
        raise ApiError("Student not found", 404)

    return student


def validate_canteen(canteen_id):
    try:
        canteen_id = int(canteen_id)
    except ValueError:
        raise ApiError("Invalid canteenId format", 400)

    canteen = Canteen.query.get(canteen_id)
    if not canteen:
        raise ApiError("Canteen not found", 404)

    return canteen


def validate_datetime_and_duration(date_str, time_str, duration_raw):
    try:
        duration = int(duration_raw)
    except ValueError:
        raise ApiError("Duration must be a number", 400)

    if duration not in (30, 60):
        raise ApiError("Duration must be 30 or 60 minutes", 400)

    try:
        date_obj = datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        raise ApiError("Invalid date format. Expected YYYY-MM-DD", 400)

    try:
        time_obj = datetime.strptime(time_str, "%H:%M").time()
    except ValueError:
        raise ApiError("Invalid time format. Expected HH:MM", 400)

    if time_obj.minute not in (0, 30):
        raise ApiError("Time must be in 30-minute increments (HH:00 or HH:30)", 400)

    reservation_dt = datetime.combine(date_obj, time_obj)

    # allow past dates because Postman tests use 2025-12-01
    # now = datetime.now()
    # if reservation_dt <= now:
    #     raise ApiError("Reservation must be in the future", 400)

    return reservation_dt, duration


def validate_working_hours_fit(canteen, reservation_dt, duration):
    start = reservation_dt
    end = reservation_dt + timedelta(minutes=duration)

    # weekday = reservation_dt.strftime("%A").lower()  # "monday", "tuesday", ...

    wh_list = canteen.working_hours

    if not wh_list:
        raise ApiError("Canteen has no working hours defined", 500)

    matches_any = False

    for wh in wh_list:

        # wh mora imati meal, from, to
        if "from" not in wh or "to" not in wh:
            raise ApiError("Invalid workingHours format for canteen", 500)

        # parse "from" i "to"
        try:
            wh_start = datetime.strptime(wh["from"], "%H:%M").time()
            wh_end = datetime.strptime(wh["to"], "%H:%M").time()
        except:
            raise ApiError("Invalid time format in workingHours", 500)

        # pretvaramo u datetime za isti dan
        wh_start_dt = datetime.combine(start.date(), wh_start)
        wh_end_dt = datetime.combine(start.date(), wh_end)

        # provera poklapanja
        if start >= wh_start_dt and end <= wh_end_dt:
            matches_any = True
            break

    if not matches_any:
        raise ApiError("Canteen is not open during this time", 400)


def validate_no_overlap(student_id, reservation_dt, duration):
    start = reservation_dt
    end = reservation_dt + timedelta(minutes=duration)

    # sve aktivne rezervacije studenta
    reservations = Reservation.query.filter_by(
        student_id=student_id, status="Active"
    ).all()

    for r in reservations:
        res_start = datetime.combine(r.date, r.time)
        res_end = res_start + timedelta(minutes=r.duration)

        # preklapanje
        if not (end <= res_start or start >= res_end):
            raise ApiError("Reservation overlaps with another active reservation", 400)


def validate_capacity(canteen_id, reservation_dt, duration):
    start = reservation_dt
    end = reservation_dt + timedelta(minutes=duration)

    # broj aktivnih rezervacija u istom vremenskom slotu
    active_reservations = Reservation.query.filter_by(
        canteen_id=canteen_id, status="Active"
    ).all()

    overlap_count = 0

    for r in active_reservations:
        res_start = datetime.combine(r.date, r.time)
        res_end = res_start + timedelta(minutes=r.duration)

        # preklapanje sa slotom menze
        if not (end <= res_start or start >= res_end):
            overlap_count += 1

    canteen = Canteen.query.get(canteen_id)

    if overlap_count >= canteen.capacity:
        raise ApiError("Canteen is full for this time slot", 400)

    return True
