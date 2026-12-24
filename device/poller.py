# Verification of device operation completion with timeout and error handling.
import time

from device.registers import has_error, is_complete


def wait_for_completion(device, timeout=1.0):

    deadline = time.monotonic() + timeout

    while time.monotonic() < deadline:

        status = device.read_status()

        if has_error(status):
            raise RuntimeError("Device error")

        if is_complete(status):
            return True

        time.sleep(0.1)

    raise TimeoutError("Operation timed out")
