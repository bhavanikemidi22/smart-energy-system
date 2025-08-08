import streamlit as st
import cv2
from app.control import toggle_device, get_device_status
from energy.energy_meter import get_energy_usage, update_energy
from detector.human_detector import detect_person
import time

st.set_page_config(page_title="Smart Energy Control Panel", layout="centered")
st.title("Smart Energy Control Panel")

# Person detection
with st.spinner('Detecting person...'):
    person_detected = detect_person()
if person_detected:
    st.success("Person detected! Device controls are enabled.")
else:
    st.warning("No person detected. Device controls are disabled.")


# Block selection and per-block device/energy state
st.subheader("Select Block")
block_names = ["1", "2", "3", "4", "5"]
selected_block = st.selectbox("Choose a block:", block_names)

# Simulated per-block state (in-memory, resets on rerun)
if "block_states" not in st.session_state:
    st.session_state.block_states = {
        block: {
            "devices": {
                "light": False,
                "fan": False,
                "ac": False,
                "oven": False,
                "tv": False,
                "fridge": False
            },
            "energy": 0
        } for block in block_names
    }

block_state = st.session_state.block_states[selected_block]
devices = block_state["devices"]
energy = block_state["energy"]

st.subheader(f"Device Controls for Block {selected_block}")
for device in devices:
    if person_detected:
        if st.button(f"Toggle {device.capitalize()} (Currently: {'ON' if devices[device] else 'OFF'})", key=f"{selected_block}_{device}"):
            devices[device] = not devices[device]
            block_state["energy"] += 1  # Simulate energy usage increment
            st.info("Device toggled! Please refresh the page to see the updated status.")
    else:
        st.button(f"{device.capitalize()} (Currently: {'ON' if devices[device] else 'OFF'})", key=f"{selected_block}_{device}_disabled", disabled=True)

st.subheader(f"Energy Consumption for Block {selected_block}")
st.write(f"Energy Consumed: {block_state['energy']} kWh")

st.caption("Powered by Streamlit & OpenCV")
