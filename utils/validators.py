def check_venue(venue, slot, participants):
    if slot in venue.booked_slots:
        return False, "Venue already booked"
    if participants > venue.capacity:
        return False, "Venue capacity exceeded"
    return True, None

def check_resources(resource_pool, requested):
    for name, qty in requested.items():
        if name not in resource_pool:
            return False, f"Resource {name} not found"
        if resource_pool[name].quantity < qty:
            return False, f"Insufficient {name}"
    return True, None