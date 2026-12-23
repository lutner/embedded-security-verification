import pytest

from device.factory import create_device
from device.interface import DeviceInterface


def test_create_simulator():
    device = create_device("simulator")

    assert isinstance(device, DeviceInterface)
    assert device.read_status() == 0x01

def test_create_unsupported_device():
    with pytest.raises(ValueError):
        create_device("unsupported_device")
            
