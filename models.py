from app import db
from datetime import datetime

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    reg_number = db.Column(db.String(20), unique=True, nullable=False)
    system_number = db.Column(db.Integer, nullable=False)
    registration_time = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Student {self.reg_number}, System {self.system_number}>'

class System(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    system_number = db.Column(db.Integer, unique=True, nullable=False)
    is_allocated = db.Column(db.Boolean, default=False)
    
    def __repr__(self):
        return f'<System {self.system_number}, Allocated: {self.is_allocated}>'

class ExamStatus(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    registration_open = db.Column(db.Boolean, default=True)
    exam_started = db.Column(db.Boolean, default=False)
    last_updated = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Registration Open: {self.registration_open}, Exam Started: {self.exam_started}>'
