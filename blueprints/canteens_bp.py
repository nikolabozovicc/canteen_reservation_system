from flask import Blueprint
from controllers.canteens_controller import (
    get_canteen,
    get_all_canteens,
    create_canteen,
    update_canteen,
    delete_canteen,
    get_all_canteens_status,
    get_canteen_status,
)

canteen_bp = Blueprint("canteens", __name__, url_prefix="/canteens")

canteen_bp.post("")(create_canteen)
canteen_bp.get("")(get_all_canteens)
canteen_bp.get("/<int:canteen_id>")(get_canteen)
canteen_bp.put("/<int:canteen_id>")(update_canteen)
canteen_bp.delete("/<int:canteen_id>")(delete_canteen)

canteen_bp.get("/status")(get_all_canteens_status)
canteen_bp.get("/<int:canteen_id>/status")(get_canteen_status)
