from flask_sqlalchemy import SQLAlchemy
from datetime import date

db = SQLAlchemy()

class Violation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    vehicle_number = db.Column(db.String(20), nullable=False)
    violation_type = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(200), nullable=False)
    date = db.Column(db.Date, nullable=False, default=date.today)
    fine_amount = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(10), nullable=False, default='Unpaid')

    def to_dict(self):
        return {
            'id': self.id,
            'vehicle_number': self.vehicle_number,
            'violation_type': self.violation_type,
            'location': self.location,
            'date': self.date.strftime('%Y-%m-%d'),
            'fine_amount': self.fine_amount,
            'status': self.status
        }
