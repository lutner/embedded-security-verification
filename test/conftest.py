import pytest

from device.factory import create_device
@pytest.fixture
def device():
    return create_device("simulator")