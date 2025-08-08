import time

# Simulated power usage: watts per second
device_power = {
    "light": 60,  # watts
    "fan": 75     # watts
}

usage = {
    "light": 0,
    "fan": 0
}

last_check = time.time()

def update_energy(devices):
    global last_check
    now = time.time()
    elapsed = now - last_check
    last_check = now

    for device, state in devices.items():
        if state:
            usage[device] += device_power[device] * (elapsed / 3600)  # Wh

def get_energy_usage():
    return usage
