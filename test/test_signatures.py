from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec

from device.signatures import verify_signature


def test_valid_signature():

    private_key = ec.generate_private_key(
        ec.SECP256R1()
    )

    public_key = private_key.public_key()

    firmware = b"Firmware version 1"

    signature = private_key.sign(
        firmware,
        ec.ECDSA(hashes.SHA256())
    )

    assert verify_signature(
        firmware, signature, public_key
    ) is True

#  Valid firmware + valid signature + wrong public key
def test_invalid_signature_wrong_public_key():

    private_key = ec.generate_private_key(
        ec.SECP256R1()
    )

    public_key = private_key.public_key()

    wrong_private_key = ec.generate_private_key(
        ec.SECP256R1()
    )

    wrong_public_key = wrong_private_key.public_key()

    firmware = b"Firmware version 1"

    signature = private_key.sign(
        firmware,
        ec.ECDSA(hashes.SHA256())
    )

    assert verify_signature(
        firmware, signature, wrong_public_key
    ) is False

#  Valid firmware + wrong signature + valid public key
def test_invalid_signature_wrong_signature():

    private_key = ec.generate_private_key(
        ec.SECP256R1()
    )

    public_key = private_key.public_key()

    firmware = b"Firmware version 1"

    wrong_firmware = b"Firmware version 2"

    signature = private_key.sign(
        wrong_firmware,
        ec.ECDSA(hashes.SHA256())
    )

    assert verify_signature(
        firmware, signature, public_key
    ) is False
#  Valid firmware + valid signature + modified firmware
def test_invalid_signature_modified_firmware():

    private_key = ec.generate_private_key(
        ec.SECP256R1()
    )

    public_key = private_key.public_key()

    firmware = b"Firmware version 1"

    modified_firmware = b"Firmware version 2"

    signature = private_key.sign(
        firmware,
        ec.ECDSA(hashes.SHA256())
    )

    assert verify_signature(
        modified_firmware, signature, public_key
    ) is False
        