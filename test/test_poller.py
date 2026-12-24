import pytest

from device.poller import wait_for_completion


def test_operation_completed(device):
    device.start_operation()
    device.complete_operation()

    assert wait_for_completion(device) is True


def test_operation_timeout(device):
    device.start_operation()

    with pytest.raises(TimeoutError):
        wait_for_completion(device, timeout=0.2)


def test_device_error(device):
    device.simulate_error()

    with pytest.raises(RuntimeError, match="Device error"):
        wait_for_completion(device)
# test_recovery_after_timeout
def test_recovery_after_timeout(device):
    device.start_operation()

    with pytest.raises(TimeoutError):
        wait_for_completion(device, timeout=0.2)

    # After timeout, reset the device and ensure it can complete an operation
    device.reset()
    assert device.is_ready() is True

    device.start_operation()
    device.complete_operation()
    assert wait_for_completion(device) is True  
    