from pynput.keyboard import Controller as KeyboardController
from pynput.keyboard import Key

from pynput.mouse import Controller as MouseController
from pynput.mouse import Button


class InputMapper:

    def __init__(
        self,
        stick_a_deadzone=20,
        stick_b_deadzone=15,
        mouse_sensitivity=0.5
    ):

        self.keyboard = KeyboardController()
        self.mouse = MouseController()

        self.stick_a_deadzone = stick_a_deadzone
        self.stick_b_deadzone = stick_b_deadzone
        self.mouse_sensitivity = mouse_sensitivity

        self.held_keys = set()
        self.held_mouse_buttons = set()

    # ========================================================
    # Keyboard
    # ========================================================

    def set_key(self, key, pressed):

        if pressed:

            if key not in self.held_keys:
                self.keyboard.press(key)
                self.held_keys.add(key)

        else:

            if key in self.held_keys:
                self.keyboard.release(key)
                self.held_keys.remove(key)

    # ========================================================
    # Mouse buttons
    # ========================================================

    def set_mouse_button(self, button, pressed):

        if pressed:

            if button not in self.held_mouse_buttons:
                self.mouse.press(button)
                self.held_mouse_buttons.add(button)

        else:

            if button in self.held_mouse_buttons:
                self.mouse.release(button)
                self.held_mouse_buttons.remove(button)

    # ========================================================
    # Stick A -> WASD
    # ========================================================

    def update_stick_a(self, x, y):

        dx = x - 128
        dy = y - 128

        deadzone = self.stick_a_deadzone

        left = dx < -deadzone
        right = dx > deadzone

        up = dy < -deadzone
        down = dy > deadzone

        self.set_key("a", left)
        self.set_key("d", right)

        self.set_key("w", up)
        self.set_key("s", down)

    # ========================================================
    # Stick B -> Mouse
    # ========================================================

    def update_stick_b(self, x, y):

        dx = x - 128
        dy = y - 128

        deadzone = self.stick_b_deadzone

        if abs(dx) <= deadzone:
            dx = 0

        if abs(dy) <= deadzone:
            dy = 0

        if dx == 0 and dy == 0:
            return

        if dx > 0:
            dx -= deadzone
        elif dx < 0:
            dx += deadzone

        if dy > 0:
            dy -= deadzone
        elif dy < 0:
            dy += deadzone

        mouse_x = int(dx * self.mouse_sensitivity)
        mouse_y = int(dy * self.mouse_sensitivity)

        if mouse_x or mouse_y:
            self.mouse.move(mouse_x, mouse_y)

    # ========================================================
    # GunCon buttons
    # ========================================================

    def update_buttons(self, buttons):

        # Trigger -> left mouse
        self.set_mouse_button(
            Button.left,
            buttons["Trigger"]
        )

        # A buttons
        self.set_key("1", buttons["A1"])

        self.set_mouse_button(
            Button.right,
            buttons["A2"]
        )

        # B buttons
        self.set_key("3", buttons["B1"])
        self.set_key("4", buttons["B2"])

        # C buttons
        self.set_key("q", buttons["C1"])
        self.set_key("e", buttons["C2"])

        # Stick clicks
        self.set_key(
            Key.shift,
            buttons["AClick"]
        )

        self.set_key(
            Key.space,
            buttons["BClick"]
        )

    # ========================================================
    # Cleanup
    # ========================================================

    def release_all(self):

        for key in list(self.held_keys):

            try:
                self.keyboard.release(key)
            except Exception:
                pass

        self.held_keys.clear()

        for button in list(self.held_mouse_buttons):

            try:
                self.mouse.release(button)
            except Exception:
                pass

        self.held_mouse_buttons.clear()