# Bit 0: Device is ready
READY = 0b00000001

# Bit 1: An error has occurred
ERROR = 0b00000010

# Bit 2: Operation is complete
COMPLETE = 0b00000100


def is_ready(status: int) -> bool:
    # Validate the 8-bit register range
    if not 0 <= status <= 255:
        raise ValueError("Status must be between 0 and 255")

    # Check whether the READY bit is set
    return bool(status & READY)

def has_error(status: int) -> bool:
    # Validate the 8-bit register range
    if not 0 <= status <= 255:
        raise ValueError("Status must be between 0 and 255")

    # Check whether the ERROR bit is set
    return bool(status & ERROR)

def is_complete(status: int) -> bool:
    # Validate the 8-bit register range
    if not 0 <= status <= 255:
        raise ValueError("Status must be between 0 and 255")

    # Check whether the COMPLETE bit is set
    return bool(status & COMPLETE)
def all_null(status: int) -> bool:
    # Validate the 8-bit register range
    if not 0 <= status <= 255:
        raise ValueError("Status must be between 0 and 255")

    # Check whether all bits are unset
    return status == 0