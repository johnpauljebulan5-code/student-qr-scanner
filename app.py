from flask import Flask, jsonify, request
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from scanner.student_manager import StudentManager, Student
import json

app = Flask(__name__)
manager = StudentManager()

# Load existing students
try:
    manager.load_from_json("students.json")
except:
    pass

@app.route('/api/students', methods=['GET'])
def get_all_students():
    """Get all students"""
    students = [s.to_dict() for s in manager.get_all_students()]
    return jsonify(students)

@app.route('/api/students/<rfid>', methods=['GET'])
def get_student(rfid):
    """Get student by RFID"""
    student = manager.get_student_by_rfid(rfid)
    if student:
        return jsonify(student.to_dict())
    return jsonify({"error": "Student not found"}), 404

@app.route('/api/students', methods=['POST'])
def create_student():
    """Create new student"""
    data = request.json
    try:
        student = Student(**data)
       
        if manager.add_student(student):
            manager.save_to_json("students.json")
            return jsonify(student.to_dict()), 201
        return jsonify({"error": "RFID already exists"}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/api/students/<rfid>', methods=['PUT'])
def update_student(rfid):
    """Update student"""
    data = request.json
    try:
        student = Student(**data)
       
        if manager.update_student(rfid, student):
            manager.save_to_json("students.json")
            return jsonify(student.to_dict())
        return jsonify({"error": "Student not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/api/students/<rfid>', methods=['DELETE'])
def delete_student(rfid):
    """Delete student"""
    if manager.delete_student(rfid):
        manager.save_to_json("students.json")
        return jsonify({"message": "Student deleted"})
    return jsonify({"error": "Student not found"}), 404

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "students": len(manager.get_all_students())})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)