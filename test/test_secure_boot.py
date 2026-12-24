from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec

from device.secure_boot import SecureBoot, firmware_message


def test_secure_boot_valid_firmware():

    private_key = ec.generate_private_key(
        ec.SECP256R1()
    )

    public_key = private_key.public_key()

    firmware = b"Firmware version 2"
    version = 2

    signature = private_key.sign(
        firmware_message(version, firmware),
        ec.ECDSA(hashes.SHA256())
    )

    boot = SecureBoot(public_key, minimum_version=2)

    assert boot.can_boot(
        firmware, signature, version
    ) is True
#Valid signature, version 2
def test_secure_boot_invalid_signature():

    private_key = ec.generate_private_key(
        ec.SECP256R1()
    )

    public_key = private_key.public_key()

    wrong_private_key = ec.generate_private_key(
        ec.SECP256R1()
    )

    firmware = b"Firmware version 2"
    version = 2

    signature = wrong_private_key.sign(
        firmware_message(version, firmware),
        ec.ECDSA(hashes.SHA256())
    )

    boot = SecureBoot(public_key, minimum_version=2)

    assert boot.can_boot(
        firmware, signature, version
    ) is False
#Valid signature, version 1 (below minimum)
def test_secure_boot_invalid_version():

    private_key = ec.generate_private_key(
        ec.SECP256R1()
    )

    public_key = private_key.public_key()

    firmware = b"Firmware version 1"
    version = 1

    signature = private_key.sign(
        firmware_message(version, firmware),
        ec.ECDSA(hashes.SHA256())
    )

    boot = SecureBoot(public_key, minimum_version=2)

    assert boot.can_boot(
        firmware, signature, version
    ) is False
#Valid signature, version 2, but version is not an integer
def test_secure_boot_invalid_version_type():

    private_key = ec.generate_private_key(
        ec.SECP256R1()
    )

    public_key = private_key.public_key()

    firmware = b"Firmware version 2"
    version = "2"  # Invalid type, should be int

    signature = private_key.sign(
        firmware_message(2, firmware),
        ec.ECDSA(hashes.SHA256())
    )

    boot = SecureBoot(public_key, minimum_version=2)

    assert boot.can_boot(
        firmware, signature, version
    ) is False  
#Valid signature, version 2, but version is out of range
def test_secure_boot_invalid_version_range():

    private_key = ec.generate_private_key(
        ec.SECP256R1()
    )

    public_key = private_key.public_key()

    firmware = b"Firmware version 2"
    version = 0x1FFFFFFFF  # Invalid range, should be <= 0xFFFFFFFF

    signature = private_key.sign(
        firmware_message(2, firmware),
        ec.ECDSA(hashes.SHA256())
    )

    boot = SecureBoot(public_key, minimum_version=2)

    assert boot.can_boot(
        firmware, signature, version
    ) is False
#Modified firmware, valid signature, version 2
def test_secure_boot_modified_firmware():

    private_key = ec.generate_private_key(
        ec.SECP256R1()
    )

    public_key = private_key.public_key()

    firmware = b"Firmware version 2"
    modified_firmware = b"Firmware version 3"
    version = 2

    signature = private_key.sign(
        firmware_message(version, firmware),
        ec.ECDSA(hashes.SHA256())
    )

    boot = SecureBoot(public_key, minimum_version=2)

    assert boot.can_boot(
        modified_firmware, signature, version
    ) is False
#Invalid signature, valid firmware, version 2
def test_secure_boot_invalid_signature_modified_firmware():

    private_key = ec.generate_private_key(
        ec.SECP256R1()
    )

    public_key = private_key.public_key()

    firmware = b"Firmware version 2"
    modified_firmware = b"Firmware version 3"
    version = 2

    signature = private_key.sign(
        firmware_message(version, modified_firmware),
        ec.ECDSA(hashes.SHA256())
    )

    boot = SecureBoot(public_key, minimum_version=2)

    assert boot.can_boot(
        firmware, signature, version
    ) is False
#Wrong public key, valid firmware, version 2
def test_secure_boot_invalid_public_key():

    private_key = ec.generate_private_key(
        ec.SECP256R1()
    )

    public_key = private_key.public_key()

    wrong_private_key = ec.generate_private_key(
        ec.SECP256R1()
    )

    firmware = b"Firmware version 2"
    version = 2

    signature = private_key.sign(
        firmware_message(version, firmware),
        ec.ECDSA(hashes.SHA256())
    )

    boot = SecureBoot(wrong_private_key.public_key(), minimum_version=2)

    assert boot.can_boot(
        firmware, signature, version
    ) is False
#Negative version, valid signature, valid firmware
def test_secure_boot_negative_version():

    private_key = ec.generate_private_key(
        ec.SECP256R1()
    )

    public_key = private_key.public_key()

    firmware = b"Firmware version 2"
    version = -1  # Invalid negative version

    signature = private_key.sign(
        firmware_message(2, firmware),
        ec.ECDSA(hashes.SHA256())
    )

    boot = SecureBoot(public_key, minimum_version=2)

    assert boot.can_boot(
        firmware, signature, version
    ) is False
#Modifiued firmware, valid signature, version 2, but version is below minimum
def test_secure_boot_modified_firmware_below_minimum():

    private_key = ec.generate_private_key(
        ec.SECP256R1()
    )

    public_key = private_key.public_key()

    firmware = b"Firmware version 2"
    modified_firmware = b"Firmware version 3"
    version = 1  # Below minimum version

    signature = private_key.sign(
        firmware_message(version, modified_firmware),
        ec.ECDSA(hashes.SHA256())
    )

    boot = SecureBoot(public_key, minimum_version=2)

    assert boot.can_boot(
        modified_firmware, signature, version
    ) is False

#Modified firmware, valid signature, version 3, but version is above minimum
def test_modified_firmware_version():

    private_key = ec.generate_private_key(
        ec.SECP256R1()
    )
    public_key = private_key.public_key()

    firmware = b"Old vulnerable firmware"

    signature = private_key.sign(
        firmware_message(1, firmware),
        ec.ECDSA(hashes.SHA256())
    )

    boot = SecureBoot(public_key, minimum_version=2)

    assert boot.can_boot(
        firmware, signature, version=3
    ) is False                                   
#   test_rollback_protection
def test_rollback_protection():

    private_key = ec.generate_private_key(
        ec.SECP256R1()
    )
    public_key = private_key.public_key()

    # Simulate a firmware version that is lower than the minimum allowed version
    firmware = b"Old vulnerable firmware"
    version = 1  # This is lower than the minimum_version we will set

    signature = private_key.sign(
        firmware_message(version, firmware),
        ec.ECDSA(hashes.SHA256())
    )

    # Set minimum_version to 2 to enforce rollback protection
    boot = SecureBoot(public_key, minimum_version=2)

    # The device should not boot because the firmware version is below the minimum
    assert boot.can_boot(
        firmware, signature, version
    ) is False
     