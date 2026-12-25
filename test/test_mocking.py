from unittest.mock import Mock, patch

import pytest

from device.interface import DeviceInterface
from device.poller import wait_for_completion


def test_delayed_operation_completion():

    device = Mock(spec=DeviceInterface)

    device.read_status.side_effect = [
        0x08,
        0x08,
        0x05
    ]

    with patch("device.poller.time") as fake_time:

        fake_time.monotonic.side_effect = [
            0.0, 0.0, 0.1, 0.2
        ]

        assert wait_for_completion(device) is True

    assert device.read_status.call_count == 3
    assert fake_time.sleep.call_count == 2

def test_operation_timeout_with_mocked_time():

    device = Mock(spec=DeviceInterface)

    device.read_status.return_value = 0x08

    with patch("device.poller.time") as fake_time:

        fake_time.monotonic.side_effect = [
            0.0, 0.0, 0.1, 0.2, 0.3
        ]

        with pytest.raises(TimeoutError):
            wait_for_completion(device, timeout=0.2)

    # Reads happen at t=0.0 and t=0.1; at t=0.2 the deadline is reached
    # (0.2 < 0.2 is False), so the poller times out without a third read.
    assert device.read_status.call_count == 2
    assert fake_time.sleep.call_count == 2
device = Mock(spec=DeviceInterface)

device.read_status.return_value = 0x08  

def test_polling_timeout():

    device = Mock(spec=DeviceInterface)

    device.read_status.return_value = 0x08

    with pytest.raises(TimeoutError):
        wait_for_completion(device, timeout=0.5)
# Testing device when status is always busy and never completes within the timeout period
def test_polling_timeout_with_busy_status():

    device = Mock(spec=DeviceInterface)

    device.read_status.return_value = 0x08  # Always busy

    with pytest.raises(TimeoutError):
        wait_for_completion(device, timeout=0.5)
# when always complete status is returned, the poller should return True immediately without waiting for the timeout
def test_polling_immediate_completion():

    device = Mock(spec=DeviceInterface)

    device.read_status.return_value = 0x05  # Always complete

    assert wait_for_completion(device, timeout=0.5) is True
            