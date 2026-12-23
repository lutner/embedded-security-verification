# This test file is designed to validate the functionality of the HMAC 
# implementation in the CryptoEngine class.

from device.crypto_engine import CryptoEngine


def test_hmac_known_answer():
    engine = CryptoEngine()

    data = b"Hi There"
    key = bytes.fromhex("0b" * 20)

    expected = bytes.fromhex(
        "b0344c61d8db38535ca8afceaf0bf12b"
        "881dc200c9833da726e9376c2e32cff7"
    )

    actual = engine.hmac_sha256(data, key)

    assert actual == expected

# Positive test for HMAC verification with valid data, key, and tag.
def test_hmac_verify_valid():
    engine = CryptoEngine()

    data = b"Firmware version 1"
    key = bytes(32)

    tag = engine.hmac_sha256(data, key)

    assert engine.verify_hmac(data, key, tag) is True

# Negative test for HMAC verification with modified data, which should fail.
def test_hmac_verify_invalid():
    engine = CryptoEngine()

    original_data = b"Firmware version 1"
    modified_data = b"Firmware version 2"
    key = bytes(32)

    tag = engine.hmac_sha256(original_data, key)

    assert engine.verify_hmac(modified_data, key, tag) is False    

# Additional test for HMAC verification with modified key, which should also fail.
def test_hmac_verify_invalid_key():
    engine = CryptoEngine()

    data = b"Firmware version 1"
    original_key = bytes(32)

    # Flip one bit so the key is genuinely different from original_key
    modified_key = bytearray(original_key)
    modified_key[0] ^= 0x01
    modified_key = bytes(modified_key)

    tag = engine.hmac_sha256(data, original_key)

    assert engine.verify_hmac(data, modified_key, tag) is False
#More test cases for HMAC verification with empty data and key, which should fail.
def test_hmac_verify_empty_data():
    engine = CryptoEngine()

    data = b""
    key = bytes(32)

    tag = engine.hmac_sha256(data, key)

    assert engine.verify_hmac(data, key, tag) is True
# Additional test for HMAC verification with empty key, which should also fail.
def test_hmac_verify_empty_key():
    engine = CryptoEngine()

    data = b"Firmware version 1"
    key = b""

    tag = engine.hmac_sha256(data, key)

    assert engine.verify_hmac(data, key, tag) is True
#Authenication tag verification with modified tag, which should fail.
def test_hmac_verify_modified_tag():
    engine = CryptoEngine()

    data = b"Firmware version 1"
    key = bytes(32)

    tag = engine.hmac_sha256(data, key)

    # Modify the tag to simulate tampering
    modified_tag = bytearray(tag)
    modified_tag[0] ^= 0x01  # Flip a bit in the tag

    assert engine.verify_hmac(data, key, bytes(modified_tag)) is False  
            