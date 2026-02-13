from models.venue import Venue
from models.resource import Resource

venues = {}
resources = {}
events = []

initialized = False

def init_data():
    global initialized
    if initialized:
        return

    venues["Auditorium"] = Venue("Auditorium", 100)
    venues["Lab"] = Venue("Lab", 40)

    resources["Projector"] = Resource("Projector", 2)
    resources["Mic"] = Resource("Mic", 5)

    initialized = True