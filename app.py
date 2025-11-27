from flask import Flask, jsonify
from models.db import db
from exceptions.api_error import ApiError

from blueprints.students_bp import student_bp
from blueprints.canteens_bp import canteen_bp
from blueprints.reservations_bp import reservation_bp


def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"

    db.init_app(app)

    app.register_blueprint(student_bp)
    app.register_blueprint(canteen_bp)
    app.register_blueprint(reservation_bp)

    @app.errorhandler(ApiError)
    def handle_api_error(error):
        response = jsonify(error.to_dict())
        response.status_code = error.status_code
        return response

    @app.errorhandler(Exception)
    def handle_generic_error(error):
        # Ovo je globalni 500 handler
        response = jsonify({"error": str(error)})
        response.status_code = 500
        return response

    @app.route("/")
    def root():
        return {"response": "Hello world!"}

    with app.app_context():
        db.create_all()

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
