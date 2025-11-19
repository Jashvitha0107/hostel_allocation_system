from src.student.student_manager import StudentManager
from src.room.room_manager import RoomManager
from src.allocation.allocator import Allocator

def main():
    student_manager = StudentManager()
    room_manager = RoomManager()
    allocator = Allocator(student_manager, room_manager)

    while True:
        print("\n===== HOSTEL ROOM ALLOCATION SYSTEM =====")
        print("1. Add Student")
        print("2. Add Room")
        print("3. Allocate Room")
        print("4. Deallocate Room")
        print("5. View All Students")
        print("6. View All Rooms")
        print("7. View Available Rooms")
        print("8. Exit")

        choice = input("Enter your choice: ").strip()

        # Handle Empty Input
        if choice == "":
            print("Please enter a number between 1 and 8.")
            continue

        # Handle Choices
        if choice == "1":
            student_manager.add_student()

        elif choice == "2":
            room_manager.add_room()

        elif choice == "3":
            allocator.allocate_room()

        elif choice == "4":
            allocator.deallocate_room()

        elif choice == "5":
            student_manager.list_students()

        elif choice == "6":
            room_manager.list_rooms()

        elif choice == "7":
            room_manager.list_available_rooms()

        elif choice == "8":
            print("Exiting system...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
