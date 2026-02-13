import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from data.dataset import init_data, events, venues
from data.users import users
from models.event import Event

init_data()

st.set_page_config(page_title="Institutional Event Platform", page_icon="🎓", layout="wide")

# ------------------ Styling ------------------

st.markdown("""
<style>
.main {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    color: white;
}
.card {
    padding: 20px;
    border-radius: 16px;
    background: rgba(255,255,255,0.08);
    margin-bottom: 12px;
    border: 1px solid rgba(255,255,255,0.15);
}
.poster {
    padding: 25px;
    border-radius: 18px;
    background: linear-gradient(135deg, #ff4ecd, #00f5ff);
    color: black;
    font-weight: bold;
}
.quote {
    font-size: 20px;
    color: #00f5ff;
}
.badge {
    display: inline-block;
    padding: 6px 12px;
    border-radius: 12px;
    background-color: #00f5ff;
    color: black;
    font-weight: bold;
}
.stButton button {
    background-color: #00f5ff;
    color: black;
    border-radius: 10px;
    height: 3em;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

# ------------------ Session State ------------------

if "users" not in st.session_state:
    st.session_state.users = {}        # dynamic participant accounts

if "page" not in st.session_state:
    st.session_state.page = "HOME"

if "role" not in st.session_state:
    st.session_state.role = None

if "user" not in st.session_state:
    st.session_state.user = None

if "selected_event" not in st.session_state:
    st.session_state.selected_event = None

# ------------------ Pages ------------------

def home():
    st.title("🎓 Institutional Event Platform")
    st.markdown("<div class='quote'>\"Moments are temporary. Experiences are engineered.\"</div>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    if col1.button("✨ Register"):
        st.session_state.page = "REGISTER"

    if col2.button("🔐 Login"):
        st.session_state.page = "ROLE"


def role_selection():
    st.title("🔐 Select Login Type")

    if st.button("🎟 Participant"):
        st.session_state.role = "participant"
        st.session_state.page = "LOGIN"

    if st.button("🛠 Coordinator"):
        st.session_state.role = "coordinator"
        st.session_state.page = "LOGIN"

    if st.button("🏛 Authority"):
        st.session_state.role = "authority"
        st.session_state.page = "LOGIN"

    if st.button("⬅ Back"):
        st.session_state.page = "HOME"


def register():
    st.title("✨ Participant Registration")

    name = st.text_input("Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone Number", type="password")

    if st.button("Register Account"):

        if email in st.session_state.users:
            st.error("User already registered")

        else:
            st.session_state.users[email] = {
                "name": name,
                "password": phone,
                "role": "participant"
            }

            st.success("Registration successful")
            st.session_state.page = "HOME"

    if st.button("⬅ Back"):
        st.session_state.page = "HOME"


def login():
    st.title("🔐 Login")

    email = st.text_input("Email")
    phone = st.text_input("Phone Number", type="password")

    if st.button("Login"):

        # Participant login
        if st.session_state.role == "participant":

            if email in st.session_state.users and st.session_state.users[email]["password"] == phone:
                st.session_state.user = email
                st.rerun()
            else:
                st.error("Invalid participant credentials")

        # Coordinator / Authority login
        else:
            if email in users and users[email]["password"] == phone:

                if users[email]["role"] == st.session_state.role:
                    st.session_state.user = email
                    st.rerun()
                else:
                    st.error("Role mismatch detected")

            else:
                st.error("Unauthorized identity")

    if st.button("⬅ Back"):
        st.session_state.page = "ROLE"


# ------------------ Participant Dashboard ------------------

def participant_dashboard():

    st.title("🎟 Available Events")

    participant = st.session_state.users[st.session_state.user]
    st.sidebar.write(f"Welcome {participant['name']}")

    for event in events:
        if event.status == "APPROVED":

            seats_left = event.participants - event.registered

            st.markdown(f"""
            <div class='poster'>
                {event.name} <br>
                Venue: {event.venue} <br>
                Slot: {event.slot} <br>
                Seats Left: {seats_left}
            </div>
            """, unsafe_allow_html=True)

            if seats_left > 0:
                if st.button(f"Register for {event.name}"):
                    st.session_state.selected_event = event.name
                    st.rerun()
            else:
                st.warning("Event Full")

    registration_form()


def registration_form():

    if st.session_state.selected_event:

        st.title("📝 Complete Registration")

        name = st.text_input("Confirm Name")

        if st.button("Confirm Registration"):

            for event in events:
                if event.name == st.session_state.selected_event:

                    if event.registered < event.participants:

                        event.registered += 1

                        st.markdown(f"<div class='badge'>Seat No: {event.registered}</div>", unsafe_allow_html=True)
                        st.success("✨ Registration Confirmed")

                    else:
                        st.error("No seats available")

            if st.button("⬅ Back to Events"):
                st.session_state.selected_event = None


# ------------------ Coordinator Dashboard ------------------

def coordinator_dashboard():

    st.title("🛠 Event Coordination Center")
    st.markdown("<div class='quote'>\"Events do not happen. They are orchestrated.\"</div>", unsafe_allow_html=True)

    st.subheader("📊 Events")

    for event in events:
        st.markdown(f"""
        <div class='card'>
            <b>{event.name}</b><br>
            Venue: {event.venue} <br>
            Slot: {event.slot} <br>
            Registered: {event.registered} / {event.participants}
        </div>
        """, unsafe_allow_html=True)

    st.subheader("➕ Create Event")

    name = st.text_input("Event Name")
    slot = st.selectbox("Slot", ["DAY1_AM", "DAY1_PM", "DAY2_AM", "DAY2_PM"])
    participants = st.number_input("Participants", min_value=1)
    venue = st.selectbox("Venue", list(venues.keys()))

    if st.button("Create Event"):
        events.append(Event(name, slot, participants, venue, {}))
        st.success("Event Created")


# ------------------ Authority Dashboard ------------------

def authority_dashboard():

    st.title("🏛 Institutional Analytics")

    total_regs = sum(e.registered for e in events)

    col1, col2 = st.columns(2)
    col1.metric("Total Events", len(events))
    col2.metric("Total Registrations", total_regs)

    for event in events:
        st.markdown(f"""
        <div class='card'>
            <b>{event.name}</b><br>
            Registered: {event.registered} / {event.participants}
        </div>
        """, unsafe_allow_html=True)

# ------------------ Routing ------------------

if st.session_state.user is None:

    if st.session_state.page == "HOME":
        home()

    elif st.session_state.page == "ROLE":
        role_selection()

    elif st.session_state.page == "REGISTER":
        register()

    elif st.session_state.page == "LOGIN":
        login()

else:

    st.sidebar.write(f"Logged in as: {st.session_state.user}")

    if st.sidebar.button("Logout"):
        st.session_state.user = None
        st.session_state.page = "HOME"
        st.rerun()

    if st.session_state.user in st.session_state.users:
        participant_dashboard()

    elif users[st.session_state.user]["role"] == "coordinator":
        coordinator_dashboard()

    else:
        authority_dashboard()