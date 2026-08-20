import usb.core

from guncon3 import GunCon3
from input_mapper import InputMapper

from config import (
    STICK_A_DEADZONE,
    STICK_B_DEADZONE,
    MOUSE_SENSITIVITY,
)


def main():

    print()
    print("==============================")
    print(" GunCon 3 PC Controller")
    print("==============================")
    print()

    print("Stick A : WASD")
    print("Stick B : Mouse")
    print("Trigger : Left Mouse")
    print()

    guncon = GunCon3()

    print("GunCon 3 found.")
    print("Connected.")
    print()

    mapper = InputMapper(
        stick_a_deadzone=STICK_A_DEADZONE,
        stick_b_deadzone=STICK_B_DEADZONE,
        mouse_sensitivity=MOUSE_SENSITIVITY
    )

    print("Controller active.")
    print("Ctrl+C to quit.")
    print()

    last_buttons = None
    last_sticks = None

    try:

        while True:

            try:
                report = guncon.read()

            except usb.core.USBTimeoutError:
                continue

            if report is None:
                continue

            buttons, sticks = report

            # Stick A -> WASD
            mapper.update_stick_a(
                sticks["StickA_X"],
                sticks["StickA_Y"]
            )

            # Stick B -> Mouse
            mapper.update_stick_b(
                sticks["StickB_X"],
                sticks["StickB_Y"]
            )

            # Buttons
            mapper.update_buttons(buttons)

            # Debug output
            if (
                buttons != last_buttons
                or sticks != last_sticks
            ):

                print(
                    "Buttons: "
                    f"Trigger={'ON' if buttons['Trigger'] else 'off'} "
                    f"A1={'ON' if buttons['A1'] else 'off'} "
                    f"A2={'ON' if buttons['A2'] else 'off'} "
                    f"B1={'ON' if buttons['B1'] else 'off'} "
                    f"B2={'ON' if buttons['B2'] else 'off'} "
                    f"C1={'ON' if buttons['C1'] else 'off'} "
                    f"C2={'ON' if buttons['C2'] else 'off'} "
                    f"AClick={'ON' if buttons['AClick'] else 'off'} "
                    f"BClick={'ON' if buttons['BClick'] else 'off'}"
                )

                print(
                    "Sticks : "
                    f"A=({sticks['StickA_X']:3},"
                    f"{sticks['StickA_Y']:3}) "
                    f"B=({sticks['StickB_X']:3},"
                    f"{sticks['StickB_Y']:3})"
                )

                print()

                last_buttons = buttons
                last_sticks = sticks

    finally:

        print()
        print("Releasing inputs...")

        mapper.release_all()

        print("Stopped.")


if __name__ == "__main__":

    try:
        main()

    except KeyboardInterrupt:
        print()
        print("Stopping...")

    except Exception as e:
        print()
        print("ERROR:")
        print(e)