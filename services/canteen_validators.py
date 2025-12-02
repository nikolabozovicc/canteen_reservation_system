from datetime import datetime, timedelta

from models.reservation import Reservation
from exceptions.api_error import ApiError


def canteens_validation(params):
    try:
        duration = int(params["duration"])
    except ValueError:
        raise ApiError("Duration must be a number", 400)
    if duration not in (30, 60):
        raise ApiError("Duration must be 30 or 60 minutes", 400)

    try:
        start_date = datetime.strptime(params["startDate"], "%Y-%m-%d").date()
        end_date = datetime.strptime(params["endDate"], "%Y-%m-%d").date()
    except ValueError:
        raise ApiError("Invalid date format. Expected YYYY-MM-DD", 400)
    if start_date > end_date:
        raise ApiError("End date must be after start date")

    try:
        start_time = datetime.strptime(params["startTime"], "%H:%M").time()
        end_time = datetime.strptime(params["endTime"], "%H:%M").time()
    except ValueError:
        raise ApiError("Invalid time format. Expected HH:MM", 400)
    if start_time > end_time:
        raise ApiError("End time must be after start time")

    return start_date, end_date, start_time, end_time, duration


def validate_working_hours(working_hours):
    if not working_hours:
        raise ApiError("Canteen has no working hours defined", 500)
    for wh in working_hours:
        # wh mora imati meal, from, to
        if "from" not in wh or "to" not in wh:
            raise ApiError("Invalid workingHours format for canteen", 500)

        # parse "from" i "to"
        try:
            datetime.strptime(wh["from"], "%H:%M").time()
            datetime.strptime(wh["to"], "%H:%M").time()
        except:
            raise ApiError("Invalid time format in workingHours", 500)


def get_time_slots(duration, start_time, end_time, working_hours):
    """
    This function returns array of pairs (meal, startTime), where every pair represents time slot for
    which there will be shown information about remaining capacity

    """
    time_slots = []
    for wh in working_hours:
        wh_start = datetime.strptime(wh["from"], "%H:%M").time()
        wh_end = datetime.strptime(wh["to"], "%H:%M").time()
        meal = wh["meal"]

        current_time = start_time if start_time > wh_start else wh_start
        while (
            datetime.combine(datetime.today(), current_time)
            + timedelta(minutes=duration)
        ).time() <= wh_end:
            if current_time >= start_time and current_time < end_time:
                time_slots.append((meal, current_time))
            current_time = (
                datetime.combine(datetime.today(), current_time)
                + timedelta(minutes=duration)
            ).time()

    return time_slots


def get_remaining_capacity(canteen_id, capacity, current_date, start_time, duration):
    """
    This function calculates remaining capacity for given canteen, at the specified start_time and duration

    """
    end_time = (
        datetime.combine(current_date, start_time) + timedelta(minutes=duration)
    ).time()
    active_reservations = Reservation.query.filter_by(
        canteen_id=canteen_id, status="Active", date=current_date
    )
    count = 0
    for r in active_reservations:
        res_start = r.time
        res_end = (
            datetime.combine(current_date, res_start) + timedelta(minutes=r.duration)
        ).time()

        if not (end_time <= res_start or start_time >= res_end):
            count = count + 1

    return capacity - count
