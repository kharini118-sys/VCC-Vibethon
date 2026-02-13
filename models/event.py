class Event:
    def __init__(self, name, slot, participants, venue, resources):
        self.name = name
        self.slot = slot
        self.participants = participants
        self.venue = venue
        self.resources = resources

        self.status = "APPROVED"
        self.registered = 0
        self.registrations = []