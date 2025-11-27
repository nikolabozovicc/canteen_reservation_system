from flask import request, jsonify

from exceptions.api_error import ApiError

from services.canteens_service import (
    create_canteen_service,
    get_all_canteens_service,
    get_canteen_service,
    update_canteen_service,
    delete_canteen_service,
    get_canteen_status_service,
    get_all_canteens_status_service,
)


def create_canteen():
    student_id = request.headers.get("studentId")
    if not student_id:
        raise ApiError("Missing studentId in header", 400)

    payload = request.get_json()
    canteen_dict = create_canteen_service(student_id, payload)

    return jsonify(canteen_dict), 201


def get_all_canteens():
    canteens_dict = get_all_canteens_service()
    return jsonify(canteens_dict), 200


def get_canteen(canteen_id):
    canteen_dict = get_canteen_service(canteen_id)
    return jsonify(canteen_dict), 200


def update_canteen(canteen_id):
    student_id = request.headers.get("studentId")
    if not student_id:
        raise ApiError("Missing studentId in header", 400)

    payload = request.get_json()
    canteen_dict = update_canteen_service(canteen_id, student_id, payload)

    return jsonify(canteen_dict), 200


def delete_canteen(canteen_id):
    student_id = request.headers.get("studentId")
    if not student_id:
        raise ApiError("Missing studentId in header", 400)
    delete_canteen_service(canteen_id, student_id)
    return jsonify(""), 204


def get_canteen_status(canteen_id):
    params = {
        "startDate": request.args.get("startDate"),
        "endDate": request.args.get("endDate"),
        "startTime": request.args.get("startTime"),
        "endTime": request.args.get("endTime"),
        "duration": request.args.get("duration"),
    }

    result = get_canteen_status_service(canteen_id, params)
    return jsonify(result), 200


def get_all_canteens_status():
    params = {
        "startDate": request.args.get("startDate"),
        "endDate": request.args.get("endDate"),
        "startTime": request.args.get("startTime"),
        "endTime": request.args.get("endTime"),
        "duration": request.args.get("duration"),
    }

    result = get_all_canteens_status_service(params)
    return jsonify(result), 200
