from data.dataset import venues, resources
from utils.validators import check_venue, check_resources

def validate_event(event):
    if event.venue not in venues:
        return False, "Venue does not exist"

    venue_obj = venues[event.venue]

    ok, reason = check_venue(venue_obj, event.slot, event.participants)
    if not ok:
        return False, reason

    ok, reason = check_resources(resources, event.resources)
    if not ok:
        return False, reason

    return True, None