from flask import request, jsonify
from services.students_service import create_student_service, get_student_service


def create_student():
    data = request.get_json()
    student_dict = create_student_service(data)
    return jsonify(student_dict), 201


def get_student(student_id):
    student_dict = get_student_service(student_id)
    return jsonify(student_dict), 200
