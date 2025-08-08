# Simulated control. Replace with GPIO for Raspberry Pi use.
devices = {
    "light": False,
    "fan": False,
    "ac": False,
    "oven": False,
    "tv": False,
    "fridge": False
}

def toggle_device(device_name):
    if device_name in devices:
        devices[device_name] = not devices[device_name]
    return devices[device_name]

def get_device_status():
    return devices
