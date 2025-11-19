import json
from src.student.student import Student
from src.utils.data_handler import load_data, save_data

class StudentManager:

    def __init__(self):
        self.students = load_data("data/students.json")

    def add_student(self):
        student_id = input("Enter Student ID: ").strip()
        name = input("Enter Student Name: ").strip()

        if student_id in self.students:
            print("Student already exists.")
            return

        self.students[student_id] = {
            "name": name,
            "allocated_room": None
        }

        save_data("data/students.json", self.students)
        print("Student added successfully!")

    def list_students(self):
        print("\n----- STUDENT LIST -----")

        if not self.students:
            print("No students found.")
            return

        for sid, info in self.students.items():
            print(f"ID: {sid} | Name: {info['name']} | Room: {info['allocated_room']}")
