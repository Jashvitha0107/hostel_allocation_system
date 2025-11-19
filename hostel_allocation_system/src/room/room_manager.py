class Room:
    def __init__(self, room_number, capacity=1):
        self.room_number = room_number
        self.capacity = capacity
        self.allocated_to = None
