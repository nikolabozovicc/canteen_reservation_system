from flask import Blueprint
from controllers.students_controller import create_student, get_student

student_bp = Blueprint("students", __name__, url_prefix="/students")

student_bp.post("")(create_student)  # POST /students
student_bp.get("/<int:student_id>")(get_student)  # GET /students/123
