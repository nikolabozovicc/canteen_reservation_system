from flask import Blueprint
from controllers.reservations_controller import create_reservation, delete_reservation

reservation_bp = Blueprint("reservations", __name__, url_prefix="/reservations")

reservation_bp.post("")(create_reservation)
reservation_bp.delete("/<int:reservation_id>")(delete_reservation)
