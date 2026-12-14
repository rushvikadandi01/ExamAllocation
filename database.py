from app import db
from models import Student, System, ExamStatus
import random
from config import Config
from sqlalchemy.exc import IntegrityError

def initialize_database():
    """Initialize the database with systems and exam status"""
    # Check if systems exist, if not create them
    if System.query.count() == 0:
        for i in range(1, Config.TOTAL_SYSTEMS + 1):
            system = System(system_number=i, is_allocated=False)
            db.session.add(system)
    
    # Check if exam status exists, if not create it
    if ExamStatus.query.count() == 0:
        status = ExamStatus(registration_open=True, exam_started=False)
        db.session.add(status)
    
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        print("Error initializing database")

def get_exam_status():
    """Get the current exam status"""
    return ExamStatus.query.first()

def close_registration():
    """Close the registration for the exam"""
    status = ExamStatus.query.first()
    status.registration_open = False
    db.session.commit()
    return status

def start_exam():
    """Start the exam"""
    status = ExamStatus.query.first()
    status.exam_started = True
    db.session.commit()
    return status

def reset_exam():
    """Reset the exam status and clear all allocations"""
    # Reset exam status
    status = ExamStatus.query.first()
    status.registration_open = True
    status.exam_started = False
    
    # Reset all system allocations
    systems = System.query.all()
    for system in systems:
        system.is_allocated = False
    
    # Remove all student records
    Student.query.delete()
    
    db.session.commit()

def allocate_seat(reg_number):
    """Allocate a random available seat to a student"""
    # Get exam status
    status = get_exam_status()
    
    # Check if registration is open
    if not status.registration_open:
        return {
            "success": False,
            "message": "Registration is closed"
        }
    
    # Check if student already has a seat
    existing_student = Student.query.filter_by(reg_number=reg_number).first()
    if existing_student:
        return {
            "success": False,
            "message": f"Student with registration number {reg_number} already has seat {existing_student.system_number}"
        }
    
    # Get all available systems
    available_systems = System.query.filter_by(is_allocated=False).all()
    
    if not available_systems:
        return {
            "success": False,
            "message": "No seats available"
        }
    
    # Pick a random available system
    random_system = random.choice(available_systems)
    
    # Allocate the system to the student
    random_system.is_allocated = True
    new_student = Student(reg_number=reg_number, system_number=random_system.system_number)
    
    db.session.add(new_student)
    db.session.commit()
    
    # Return a serializable dictionary instead of the Student object
    return {
        "success": True,
        "message": f"Seat allocated: System {random_system.system_number}",
        "student_info": {
            "reg_number": new_student.reg_number,
            "system_number": new_student.system_number
        }
    }

def get_all_system_allocations():
    """Get all system allocations with student info"""
    allocations = []
    
    for i in range(1, Config.TOTAL_SYSTEMS + 1):
        system_data = {
            "system_number": i,
            "student_reg_number": "NA",
            "allocated": False
        }
        
        # Check if system is allocated to a student
        student = Student.query.filter_by(system_number=i).first()
        if student:
            system_data["student_reg_number"] = student.reg_number
            system_data["allocated"] = True
        
        allocations.append(system_data)
    
    return allocations