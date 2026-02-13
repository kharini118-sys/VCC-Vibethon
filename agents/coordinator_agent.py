from models.event import Event
from data.dataset import events

def create_event():
    name = input("Event name: ")
    slot = int(input("Time slot (integer): "))
    participants = int(input("Participants: "))
    venue = input("Venue name: ")

    resources = {}
    while True:
        r = input("Add resource (or blank to stop): ")
        if not r:
            break
        qty = int(input(f"{r} quantity: "))
        resources[r] = qty

    event = Event(name, slot, participants, venue, resources)
    events.append(event)

    print("Event request submitted.")