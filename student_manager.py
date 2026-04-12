from dataclasses import dataclass
from typing import Optional
import json

@dataclass
class Student:
    """Student information model"""
    rfid_number: str
    id_number: str
    first_name: str
    last_name: str
    middle_initial: str
    guardian_emergency_number: str
   
    def to_dict(self):
        return {
            "rfid_number": self.rfid_number,
            "id_number": self.id_number,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "middle_initial": self.middle_initial,
            "guardian_emergency_number": self.guardian_emergency_number
        }

class StudentManager:
    """Manage student RFID data"""
   
    def __init__(self):
        self.students = {}  # Dictionary with RFID as key
   
    def add_student(self, student: Student) -> bool:
        """Add a new student"""
        if student.rfid_number in self.students:
            return False  # RFID already exists
       
        self.students[student.rfid_number] = student
        return True
   
    def get_student_by_rfid(self, rfid: str) -> Optional[Student]:
        """Retrieve student by RFID number"""
        return self.students.get(rfid)
   
    def get_student_by_id(self, id_number: str) -> Optional[Student]:
        """Retrieve student by ID number"""
        for student in self.students.values():
            if student.id_number == id_number:
                return student
        return None
   
    def update_student(self, rfid: str, student: Student) -> bool:
        """Update student information"""
        if rfid not in self.students:
            return False
       
        self.students[rfid] = student
        return True
   
    def delete_student(self, rfid: str) -> bool:
        """Delete student record"""
        if rfid in self.students:
            del self.students[rfid]
            return True
        return False
   
    def get_all_students(self):
        """Get all students"""
        return list(self.students.values())
   
    def save_to_json(self, filename: str):
        """Save all students to JSON file"""
        data = [student.to_dict() for student in self.students.values()]
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
   
    def load_from_json(self, filename: str):
        """Load students from JSON file"""
        with open(filename, 'r') as f:
            data = json.load(f)
            for item in data:
                student = Student(**item)
                self.add_student(student)