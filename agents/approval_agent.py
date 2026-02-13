from data.dataset import events
from agents.allocation_agent import validate_event
from agents.resource_agent import reserve

FLOW = ["PENDING_HOD", "PENDING_DEAN", "PENDING_HEAD", "APPROVED"]

def process_approvals():
    for event in events:
        if event.status.startswith("PENDING"):
            print(f"\nReviewing: {event.name} [{event.status}]")
            decision = input("Approve (a) / Reject (r): ")

            if decision == "a":
                ok, reason = validate_event(event)
                if not ok:
                    event.status = "REJECTED"
                    event.rejection_reason = reason
                    print("Rejected:", reason)
                    continue

                next_stage(event)

            elif decision == "r":
                event.status = "REJECTED"
                event.rejection_reason = input("Reason: ")

def next_stage(event):
    idx = FLOW.index(event.status)
    event.status = FLOW[idx + 1]

    if event.status == "APPROVED":
        reserve(event)
        print("Event fully approved & resources reserved.")
    else:
        print("Moved to", event.status)