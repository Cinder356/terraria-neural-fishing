from wayland_automation.mouse_controller import Mouse, BUTTON_LEFT
import struct
import time


def click_with_delay(mouse: Mouse, button: int = BUTTON_LEFT, delay: float = 0.1):
    """
    Click with a delay between press and release.

    Args:
        mouse: Mouse instance
        delay: Delay in seconds between press and release
        button: Button code (default: BUTTON_LEFT)
    """
    # Send press event
    mouse.send_message(
        mouse.current_virtual_pointer_id,
        2,
        struct.pack(f"{mouse.endianness}III", 0, button, 1),
    )
    mouse.send_message(mouse.current_virtual_pointer_id, 4, b"")  # Frame after press
    mouse.send_sync_request()
    mouse.handle_events()

    # Wait
    time.sleep(delay)

    # Send release event
    mouse.send_message(
        mouse.current_virtual_pointer_id,
        2,
        struct.pack(f"{mouse.endianness}III", 0, button, 0),
    )
    mouse.send_message(mouse.current_virtual_pointer_id, 4, b"")  # Frame after release
    mouse.send_sync_request()
    mouse.handle_events()
