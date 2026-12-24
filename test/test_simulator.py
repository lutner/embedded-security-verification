import pytest

from device.simulator import DeviceSimulator


def test_initial_status(device):
    assert device.read_status() == 0x01


def test_device_initially_ready(device):
    assert device.is_ready() is True


def test_device_independence():
    device1 = DeviceSimulator()
    device2 = DeviceSimulator()

    device1.simulate_error()

    assert device1.read_status() == 0x02
    assert device2.read_status() == 0x01

    assert device1.is_ready() is False
    assert device2.is_ready() is True


def test_device_recovery_after_error(device):

    device.simulate_error()
    assert device.read_status() == 0x02

    device.reset()
    assert device.read_status() == 0x01
    assert device.is_ready() is True

def test_operation_lifecycle(device):
    assert device.read_status() == 0x01

    device.start_operation()
    assert device.read_status() == 0x08
    assert device.is_ready() is False
    assert device.is_busy() is True

    device.complete_operation()
    assert device.read_status() == 0x05
    assert device.is_ready() is True
    assert device.is_busy() is False

# Testing busy status when device is not ready
def test_start_operation_when_not_ready(device):
    device.simulate_error()
    assert device.is_ready() is False

    with pytest.raises(RuntimeError):
        device.start_operation()
# Testing complete operation when device is not busy
def test_complete_operation_when_not_busy(device):
    assert device.is_busy() is False

    with pytest.raises(RuntimeError):
        device.complete_operation()
# Testing complete operation when device is busy
def test_complete_operation_when_busy(device):
    device.start_operation()
    assert device.is_busy() is True

    device.complete_operation()
    assert device.is_busy() is False
# Testing reset during operation
def test_reset_during_operation(device):
    device.start_operation()
    assert device.is_busy() is True

    device.reset()
    assert device.read_status() == 0x01
    assert device.is_ready() is True
    assert device.is_busy() is False
# Testing simulate error during operation
def test_simulate_error_during_operation(device):
    device.start_operation()
    assert device.is_busy() is True

    device.simulate_error()
    assert device.read_status() == 0x02
    assert device.is_ready() is False
    assert device.is_busy() is False
# Testing simulate error when device is already in error state
def test_simulate_error_when_already_in_error(device):
    device.simulate_error()
    assert device.read_status() == 0x02

    device.simulate_error()
    assert device.read_status() == 0x02
    assert device.is_ready() is False
    assert device.is_busy() is False
# Testing reset when device is already in ready state
def test_reset_when_already_ready(device):
    assert device.read_status() == 0x01

    device.reset()
    assert device.read_status() == 0x01
    assert device.is_ready() is True
    assert device.is_busy() is False    
# Testing complete operation when device is in error state
def test_complete_operation_when_in_error(device):
    device.simulate_error()
    assert device.read_status() == 0x02

    with pytest.raises(RuntimeError):
        device.complete_operation()
                            

