from models.db import db


class Canteen(db.Model):

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    location = db.Column(db.String(100), unique=True)
    capacity = db.Column(db.Integer, nullable=False)
    working_hours = db.Column(db.JSON, nullable=False)

    def __repr__(self):
        return f"<Canteen id={self.id} name={self.name} location={self.location} capacity={self.capacity}"
