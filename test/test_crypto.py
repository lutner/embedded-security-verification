# Test based on NIST AES Known Answer Test Vectors (KATs)
from device.crypto_engine import CryptoEngine
import pytest
import secrets
from cryptography.exceptions import InvalidTag

# Added test for AES encryption using known answer
# test vectors from NIST for 128, 192, and 256-bit keys. 
# The expected ciphertext is compared against the actual 
# output of the encrypt_block method. 
@pytest.mark.parametrize("key_hex, expected_hex", [
    (
        "000102030405060708090a0b0c0d0e0f",
        "69c4e0d86a7b0430d8cdb78070b4c55a"
    ),
    (
        "000102030405060708090a0b0c0d0e0f1011121314151617",
        "dda97ca4864cdfe06eaf70a0ec0d7191"
    ),
    (
        "000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f",
        "8ea2b7ca516745bfeafc49904b496089"
    ),
], ids=["AES-128", "AES-192", "AES-256"])

def test_aes_known_answer(key_hex, expected_hex):
    engine = CryptoEngine()

    plaintext = bytes.fromhex(
        "00112233445566778899aabbccddeeff"
    )

    key = bytes.fromhex(key_hex)
    expected = bytes.fromhex(expected_hex)

    actual = engine.encrypt_block(plaintext, key)

    assert actual == expected

# Testing invalid plaintext size
@pytest.mark.parametrize("size", [0, 15, 17, 32])
def test_invalid_plaintext_length(size):
    engine = CryptoEngine()

    plaintext = bytes(size)
    key = bytes(16)

    with pytest.raises(ValueError):
        engine.encrypt_block(plaintext, key)

# Testing invalid key sizes
@pytest.mark.parametrize("key_size", [0, 15, 17, 23, 25, 31, 33])
def test_invalid_key_length(key_size):
    engine = CryptoEngine()

    plaintext = bytes(16)
    key = bytes(key_size)

    with pytest.raises(ValueError):
        engine.encrypt_block(plaintext, key)        
# Same test but with a more specific error message check
@pytest.mark.parametrize("size", [0, 15, 17, 23, 25, 31, 33])
def test_invalid_key_length_message(size):
    engine = CryptoEngine()

    plaintext = bytes(16)
    key = bytes(size)

    with pytest.raises(ValueError, match="Invalid AES key length"):
        engine.encrypt_block(plaintext, key)

# Testing AES GCM encryption and decryption with random keys and nonces
def test_aes_gcm_large_message():
    engine = CryptoEngine()

    plaintext = b"A" * 1000
    key = secrets.token_bytes(32)
    nonce = secrets.token_bytes(12)

    encrypted = engine.encrypt_message(
        plaintext, key, nonce
    )

    decrypted = engine.decrypt_message(
        encrypted, key, nonce
    )

    assert decrypted == plaintext
    assert len(encrypted) == 1016     

# Testing if first byte of ciphertext is different from plaintext for GCM mode
def test_aes_gcm_tampered_ciphertext():
    engine = CryptoEngine()

    plaintext = b"Hello Rambus"
    key = secrets.token_bytes(32)
    nonce = secrets.token_bytes(12)

    encrypted = engine.encrypt_message(
        plaintext, key, nonce
    )

    tampered = bytearray(encrypted)
    tampered[0] ^= 0x01

    with pytest.raises(InvalidTag):
        engine.decrypt_message(
            bytes(tampered), key, nonce
        )    
# Using parametrize to test multiple plaintexts for AES GCM mode,
# we can replace code above with this more generic test 
# that covers multiple scenarios.
@pytest.mark.parametrize("target", [
    "ciphertext",
    "key",
    "nonce",
    "tag",
])
def test_aes_gcm_tampering(target):
    engine = CryptoEngine()

    plaintext = b"Hello Rambus"
    key = secrets.token_bytes(32)
    nonce = secrets.token_bytes(12)

    encrypted = engine.encrypt_message(
        plaintext, key, nonce
    )

    if target == "ciphertext":
        modified = bytearray(encrypted)
        modified[0] ^= 0x01
        encrypted = bytes(modified)

    elif target == "key":
        modified = bytearray(key)
        modified[0] ^= 0x01
        key = bytes(modified)

    elif target == "nonce":
        modified = bytearray(nonce)
        modified[0] ^= 0x01
        nonce = bytes(modified)

    elif target == "tag":
        modified = bytearray(encrypted)
        modified[-1] ^= 0x01
        encrypted = bytes(modified)

    with pytest.raises(InvalidTag):
        engine.decrypt_message(
            encrypted, key, nonce
        )
# Very important test for verification Nonce Reuse in AES GCM mode.
def test_aes_gcm_nonce_reuse():
    engine = CryptoEngine()

    key = secrets.token_bytes(32)
    nonce = secrets.token_bytes(12)

    engine.encrypt_message(
        b"Message one", key, nonce
    )

    with pytest.raises(ValueError, match="Nonce reuse"):
        engine.encrypt_message(
            b"Message two", key, nonce
        )        

