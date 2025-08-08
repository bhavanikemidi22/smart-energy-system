from flask import Flask, render_template, redirect
from app.control import toggle_device, get_device_status
from energy.energy_meter import update_energy, get_energy_usage
from detector.human_detector import detect_person
import cv2
import threading
import time

app = Flask(__name__)

# Background thread to simulate energy usage update every second
def background_energy_loop():
    while True:
        update_energy(get_device_status())
        time.sleep(1)

threading.Thread(target=background_energy_loop, daemon=True).start()

@app.route('/')
def index():
    devices = get_device_status()
    energy = get_energy_usage()
    # Check for human using detector
    person_detected = detect_person()
    return render_template('index.html', devices=devices, energy=energy, person_detected=person_detected)

@app.route('/toggle/<device>', methods=['POST'])
def toggle(device):
    toggle_device(device)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
