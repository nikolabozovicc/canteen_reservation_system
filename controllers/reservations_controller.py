from flask import request, jsonify

from exceptions.api_error import ApiError

from services.reservations_service import (
    create_reservation_service,
    delete_reservation_service,
)


def create_reservation():
    payload = request.get_json()
    res_dict = create_reservation_service(payload)
    return jsonify(res_dict), 201


def delete_reservation(reservation_id):
    student_id = request.headers.get("studentId")
    if not student_id:
        raise ApiError("Missing studentId in header", 400)

    result = delete_reservation_service(reservation_id, student_id)
    return jsonify(result), 200
