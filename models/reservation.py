from models.db import db


class Reservation(db.Model):

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    # Active ili Cancelled
    status = db.Column(db.String(20), default="Active", nullable=False)

    # Datum i vreme početka rezervacije
    date = db.Column(db.Date, nullable=False)
    time = db.Column(db.Time, nullable=False)

    # 30 ili 60 minuta
    duration = db.Column(db.Integer, nullable=False)

    # FK ka Student i Canteen
    student_id = db.Column(db.Integer, db.ForeignKey("student.id"), nullable=False)
    canteen_id = db.Column(db.Integer, db.ForeignKey("canteen.id"), nullable=False)

    # Relacije
    student = db.relationship("Student", backref="reservations", lazy=True)
    canteen = db.relationship("Canteen", backref="reservations", lazy=True)

    def __repr__(self):
        return f"<Reservation id={self.id} date={self.date} time={self.time} duration={self.duration} status={self.status}>"
