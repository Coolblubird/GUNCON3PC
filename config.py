from pathlib import Path
# ============================================================
# GunCon 3 configuration
# ============================================================

# USB device
VID = 0x0B9A
PID = 0x0800

# find libusb

BASE_DIR = Path(__file__).resolve().parent

LIBUSB_PATH = BASE_DIR / "libusb-1.0.dll"


# ============================================================
# Controller mapping
# ============================================================

# Stick A -> WASD
STICK_A_DEADZONE = 20

# Stick B -> mouse
STICK_B_DEADZONE = 15
MOUSE_SENSITIVITY = 0.5


# GunCon buttons
BUTTON_MAPPING = {
    "A1": "1",
    "A2": "mouse_right",

    "B1": "3",
    "B2": "4",

    "C1": "q",
    "C2": "e",

    "AClick": "shift",
    "BClick": "space",
}


# Trigger -> left mouse button
TRIGGER_MAPPING = "mouse_left"