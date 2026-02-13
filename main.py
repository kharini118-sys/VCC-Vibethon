from agents.coordinator_agent import create_event
from agents.approval_agent import process_approvals
from agents.closure_agent import complete_event
from data.dataset import init_data, events

def menu():
    print("\n=== Institutional Event Resource System ===")
    print("1. Create Event (Coordinator)")
    print("2. Process Approvals (HOD/Dean/Head)")
    print("3. Complete Event")
    print("4. View Events")
    print("0. Exit")

while True:
    init_data()
    menu()
    choice = input("Select option: ")

    if choice == "1":
        create_event()

    elif choice == "2":
        process_approvals()

    elif choice == "3":
        complete_event()

    elif choice == "4":
        for e in events:
            print(vars(e))

    elif choice == "0":
        break