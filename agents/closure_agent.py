from data.dataset import events
from agents.resource_agent import release

def complete_event():
    name = input("Event name to complete: ")

    for event in events:
        if event.name == name and event.status == "APPROVED":
            release(event)
            event.status = "COMPLETED"
            print("Event completed & resources released.")
            return

    print("Approved event not found.")