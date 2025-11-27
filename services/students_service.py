from models.student import Student
from models.db import db
from exceptions.api_error import ApiError


def create_student_service(data):
    if "email" not in data:
        raise ApiError("Email is required", 400)

    student = Student(
        name=data.get("name"), email=data["email"], is_admin=data.get("isAdmin", False)
    )

    db.session.add(student)
    db.session.commit()

    return student_to_dict(student)


def get_student_service(student_id):
    student = Student.query.get(student_id)
    if not student:
        raise ApiError("Student not found", 404)

    return student_to_dict(student)


def student_to_dict(student):
    return {
        "id": student.id,
        "name": student.name,
        "email": student.email,
        "isAdmin": student.is_admin,
    }
