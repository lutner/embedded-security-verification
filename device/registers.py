# Bit 0: Device is ready
READY = 0b00000001

# Bit 1: An error has occurred
ERROR = 0b00000010

# Bit 2: Operation is complete
COMPLETE = 0b00000100

# Bit 3: Device is busy
BUSY = 0b00001000

# Edge cases validation
def validate_status(status: int) -> None:
    if type(status) is not int:
        raise TypeError("Register status must be an integer")
    if not 0 <= status <= 255:
        raise ValueError("Invalid register value")

def is_ready(status: int) -> bool:
    # Validate the 8-bit register range
    validate_status(status)

    # Check whether the READY bit is set
    return bool(status & READY)

def has_error(status: int) -> bool:
    # Validate the 8-bit register range
    validate_status(status)

    # Check whether the ERROR bit is set
    return bool(status & ERROR)

def is_complete(status: int) -> bool:
    # Validate the 8-bit register range
    validate_status(status)

    # Check whether the COMPLETE bit is set
    return bool(status & COMPLETE)
def all_null(status: int) -> bool:
    # Validate the 8-bit register range
    validate_status(status)

    # Check whether all bits are unset
    return status == 0
# Additional function to check if the device is busy
def is_busy(status: int) -> bool:
    validate_status(status)
    return bool(status & BUSY)


