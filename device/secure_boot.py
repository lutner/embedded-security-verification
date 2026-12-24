#Secure Boot implementation for the device.
# It verifies the authenticity and integrity of the firmware before 
#allowing the device to boot.
from device.signatures import verify_signature


def firmware_message(version: int, firmware: bytes) -> bytes:
    return version.to_bytes(4, "big") + firmware


class SecureBoot:

    def __init__(self, public_key, minimum_version: int):
        self._public_key = public_key
        self._minimum_version = minimum_version

    def can_boot(self, firmware, signature, version) -> bool:

        if type(version) is not int:
            return False

        if not 0 <= version <= 0xFFFFFFFF:
            return False

        message = firmware_message(version, firmware)

        if not verify_signature(
            message, signature, self._public_key
        ):
            return False

        if version < self._minimum_version:
            return False

        return True
