# app.py - Streamlit version
import streamlit as st
from models import list_slots, create_person, create_vehicle
from allocate import allocate_slot_to_vehicle, revoke_allocation, AllocationError
from db import fetchall

st.set_page_config(page_title="College Parking Management", layout="wide")

st.title("🚗 College Vehicle & Parking Slot Management System")

menu = st.sidebar.radio("Navigation", ["Dashboard", "Register", "Allocate / Revoke"])

# --- Dashboard ---
if menu == "Dashboard":
    st.subheader("Parking Slot Status")
    slots = list_slots()
    zone_dict = {}
    for s in slots:
        zone_dict.setdefault(s["zone"], []).append(s)

    for zone, s_list in zone_dict.items():
        st.markdown(f"### Zone {zone}")
        cols = st.columns(3)
        for i, s in enumerate(s_list):
            color = {
                "available": "#90EE90",
                "reserved": "#FFD700",
                "occupied": "#FF6347"
            }.get(s["status"], "white")

            with cols[i % 3]:
                st.markdown(
                    f"""
                    <div style='background-color:{color};padding:10px;border-radius:10px;text-align:center'>
                    <b>{s['slot_label']}</b><br>Status: {s['status']}<br>ID: {s['id']}
                    </div>
                    """ ,
                    unsafe_allow_html=True,
                )

# --- Registration ---
elif menu == "Register":
    st.subheader("Register New Person and Vehicle")
    with st.form("register_form"):
        name = st.text_input("Name")
        role = st.selectbox("Role", ["student", "faculty"])
        email = st.text_input("Email (optional)")
        reg_no = st.text_input("Vehicle Registration No.")
        vtype = st.selectbox("Vehicle Type", ["car", "bike", "other"])
        submitted = st.form_submit_button("Register")

        if submitted:
            if not name or not reg_no:
                st.error("Please fill all required fields.")
            else:
                pid = create_person(name, role, email)
                vid = create_vehicle(reg_no, pid, vtype)
                st.success(f"✅ Registered {name} with Vehicle ID {vid}")

# --- Allocation / Revocation ---
elif menu == "Allocate / Revoke":
    st.subheader("Allocate or Revoke Parking Slot")
    tab1, tab2 = st.tabs(["Allocate", "Revoke"])

    with tab1:
        st.write("### Allocate a Slot")
        slots = fetchall("SELECT id, zone, slot_label FROM ParkingSlot WHERE status='available'")
        slot_options = {f"{s['zone']} - {s['slot_label']} (ID {s['id']})": s['id'] for s in slots}
        slot_choice = st.selectbox("Select Slot", list(slot_options.keys()) or ["No available slots"])
        vehicle_id = st.number_input("Vehicle ID", min_value=1, step=1)
        if st.button("Allocate Slot"):
            if "No available" in slot_choice:
                st.warning("No available slots.")
            else:
                try:
                    alloc_id = allocate_slot_to_vehicle(slot_options[slot_choice], vehicle_id)
                    st.success(f"✅ Slot allocated successfully (Allocation ID: {alloc_id})")
                except AllocationError as e:
                    st.error(f"❌ {e}")
                except Exception as e:
                    st.error(str(e))

    with tab2:
        st.write("### Revoke an Allocation")
        all_slots = fetchall("SELECT id, zone, slot_label, status FROM ParkingSlot WHERE status='occupied'")
        slot_options = {f"{s['zone']} - {s['slot_label']} (ID {s['id']})": s['id'] for s in all_slots}
        slot_choice = st.selectbox("Select Occupied Slot", list(slot_options.keys()) or ["No occupied slots"])
        if st.button("Revoke Allocation"):
            if "No occupied" in slot_choice:
                st.warning("No occupied slots to revoke.")
            else:
                try:
                    aid = revoke_allocation(slot_options[slot_choice])
                    st.success(f"✅ Allocation revoked (Allocation ID: {aid})")
                except AllocationError as e:
                    st.error(f"❌ {e}")
                except Exception as e:
                    st.error(str(e))
