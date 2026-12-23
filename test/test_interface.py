import pytest

from device.interface import DeviceInterface
from device.simulator import DeviceSimulator


def test_simulator_implements_interface():
    device = DeviceSimulator()

    assert isinstance(device, DeviceInterface)


def test_cannot_instantiate_abstract_interface():
    with pytest.raises(TypeError):
        DeviceInterface()
