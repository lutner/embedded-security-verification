from device.simulator import DeviceSimulator


def test_initial_status():
    device = DeviceSimulator()

    assert device.read_status() == 0x01


def test_device_initially_ready():
    device = DeviceSimulator()

    assert device.is_ready() is True


def test_device_independence():
    device1 = DeviceSimulator()
    device2 = DeviceSimulator()

    device1.simulate_error()

    assert device1.read_status() == 0x02
    assert device2.read_status() == 0x01

    assert device1.is_ready() is False
    assert device2.is_ready() is True


def test_device_recovery_after_error():
    device = DeviceSimulator()

    device.simulate_error()
    assert device.read_status() == 0x02

    device.reset()
    assert device.read_status() == 0x01
    assert device.is_ready() is True
