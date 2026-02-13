class Venue:
    def __init__(self, name, capacity):
        self.name = name
        self.capacity = capacity
        self.booked_slots = set()