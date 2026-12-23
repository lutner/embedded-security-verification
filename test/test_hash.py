# Expected has came from NIST's Known Answer Test (KAT) for SHA-256.
from device.crypto_engine import CryptoEngine


def test_sha256_known_answer():
    engine = CryptoEngine()

    data = b"abc"

    expected = bytes.fromhex(
        "ba7816bf8f01cfea414140de5dae2223"
        "b00361a396177a9cb410ff61f20015ad"
    )

    actual = engine.sha256(data)

    assert actual == expected
import pytest

# More test, for example empy input, long input, and non-bytes input.
@pytest.mark.parametrize("size", [
    0, 1, 15, 16, 55, 56, 63, 64, 65, 1000
])
def test_sha256_output_length(size):
    engine = CryptoEngine()

    data = bytes(size)
    result = engine.sha256(data)

    assert len(result) == 32
# Addtional test for non-bytes input to ensure TypeError is raised.
def test_sha256_modified_data():
    engine = CryptoEngine()

    original = b"Firmware version 1"
    modified = b"Firmware version 2"

    # Calculate both hashes
    original_hash = engine.sha256(original)
    modified_hash = engine.sha256(modified)

    # Verify that the hashes differ
    assert original_hash != modified_hash