from flask import render_template, request, redirect, url_for, flash, jsonify
from app import app, db
import database as db_ops
from models import Student, System, ExamStatus

@app.route('/init-db')
def init_db():
    """Initialize database (called from app.py)"""
    with app.app_context():
        db.create_all()
        db_ops.initialize_database()
    return "Database initialized"

@app.route('/')
def index():
    """Main page route"""
    # Get current exam status
    status = db_ops.get_exam_status()
    
    # Get all system allocations
    allocations = db_ops.get_all_system_allocations()
    
    return render_template('index.html', 
                          status=status, 
                          allocations=allocations)

@app.route('/allocate', methods=['POST'])
def allocate_seat():
    """Allocate a seat to a student"""
    reg_number = request.form.get('reg_number')
    
    if not reg_number:
        return jsonify({
            "success": False,
            "message": "Registration number is required"
        })
    
    # Allocate a seat
    result = db_ops.allocate_seat(reg_number)
    
    return jsonify(result)

@app.route('/close-registration', methods=['POST'])
def close_registration():
    """Close registration for the exam"""
    db_ops.close_registration()
    
    return jsonify({
        "success": True,
        "message": "Registration closed successfully"
    })

@app.route('/start-exam', methods=['POST'])
def start_exam():
    """Start the exam"""
    status = db_ops.start_exam()
    
    # Get all system allocations
    allocations = db_ops.get_all_system_allocations()
    
    return jsonify({
        "success": True,
        "message": "Exam started successfully",
        "allocations": allocations
    })

@app.route('/reset-exam', methods=['POST'])
def reset_exam():
    """Reset the exam"""
    db_ops.reset_exam()
    
    return jsonify({
        "success": True,
        "message": "Exam reset successfully"
    })

@app.route('/exam-started')
def exam_started():
    """Exam started page with student-system mapping"""
    # Get current exam status
    status = db_ops.get_exam_status()
    
    # If exam hasn't started, redirect to index
    if not status.exam_started:
        return redirect(url_for('index'))
    
    # Get all system allocations
    allocations = db_ops.get_all_system_allocations()
    
    return render_template('exam_started.html', 
                          status=status, 
                          allocations=allocations)
