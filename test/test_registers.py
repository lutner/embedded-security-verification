import pytest

from device.registers import (
    has_error,
    is_ready,
    validate_status,
)

# Testing valid status values
@pytest.mark.parametrize("status", [0, 1, 254, 255])
def test_valid_status(status):
    validate_status(status)

# Testing all for the ready status
@pytest.mark.parametrize("status, expected", [
    (0b00000000, False),
    (0b00000001, False),
    (0b00000010, True),
    (0b00000011, True),
    (0b00000100, False),
    (0b00000101, False),
    (0b00000110, True),
    (0b00000111, True),
])
# Additional test cases for the ready status
def test_has_error(status, expected):
    assert has_error(status) == expected

# Testing ValueError
@pytest.mark.parametrize("status", [-1, 256])
def test_is_ready_invalid_status(status):
    with pytest.raises(ValueError):
        is_ready(status)

# We testing TypeError for non-integer inputs
@pytest.mark.parametrize("status", [
    None,
    "10",
    10.5,
    True,
    False,
    b"\x01",
    [],
    {},
])
def test_invalid_status_type(status):
    with pytest.raises(TypeError):
        validate_status(status)