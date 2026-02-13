from data.dataset import venues, resources

def reserve(event):
    venues[event.venue].booked_slots.add(event.slot)
    for name, qty in event.resources.items():
        resources[name].quantity -= qty

def release(event):
    venues[event.venue].booked_slots.discard(event.slot)
    for name, qty in event.resources.items():
        resources[name].quantity += qty