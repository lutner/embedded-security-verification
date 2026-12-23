# We using Factory Pattern to create device instances based on the device type.
from device.interface import DeviceInterface
from device.simulator import DeviceSimulator


def create_device(device_type: str) -> DeviceInterface:

    if device_type == "simulator":
        return DeviceSimulator()

    raise ValueError(f"Unsupported device type: {device_type}")
