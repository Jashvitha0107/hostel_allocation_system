from src.utils.data_handler import load_data, save_data

class Allocator:
    def __init__(self, student_manager, room_manager):
        self.student_manager = student_manager
        self.room_manager = room_manager

    def allocate_room(self):
        sid = input("Enter Student ID: ").strip()
        room_no = input("Enter Room Number: ").strip()

        if sid not in self.student_manager.students:
            print("Student not found.")
            return

        if room_no not in self.room_manager.rooms:
            print("Room not found.")
            return

        if self.room_manager.rooms[room_no]["allocated_to"] is not None:
            print("Room is already allocated.")
            return

        # allocate
        self.room_manager.rooms[room_no]["allocated_to"] = sid
        self.student_manager.students[sid]["allocated_room"] = room_no

        save_data("data/students.json", self.student_manager.students)
        save_data("data/rooms.json", self.room_manager.rooms)

        print("Room allocated successfully!")

    def deallocate_room(self):
        sid = input("Enter Student ID to deallocate: ").strip()

        if sid not in self.student_manager.students:
            print("Student not found.")
            return

        room_no = self.student_manager.students[sid]["allocated_room"]

        if room_no is None:
            print("Student does not have an allocated room.")
            return

        # deallocate
        self.student_manager.students[sid]["allocated_room"] = None
        self.room_manager.rooms[room_no]["allocated_to"] = None

        save_data("data/students.json", self.student_manager.students)
        save_data("data/rooms.json", self.room_manager.rooms)

        print("Room deallocated successfully!")
