# Adding AES GCM mode support to the CryptoEngine class. 
# AES GCM is an authenticated encryption mode that provides both confidentiality 
# and integrity. It is widely used in modern cryptographic applications.

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# After I installed the cryptography library,
# I realized that I can use it to implement AES encryption 
# in my CryptoEngine class. The cryptography library provides a
# high-level interface for symmetric encryption, which is exactly what 
# I need for my project.

from cryptography.hazmat.primitives.ciphers import (
    Cipher, algorithms, modes
)


import hashlib


class CryptoEngine:

    def __init__(self):
        # Remembers every (key, nonce) pair this engine has encrypted with.
        # We store a SHA-256 fingerprint of the key, not the key itself,
        # so secret keys are not kept around in memory longer than needed.
        self._used_nonces = set()

    def encrypt_block(self, plaintext: bytes, key: bytes) -> bytes:

        if len(plaintext) != 16:
            raise ValueError("Plaintext must be 16 bytes")

        if len(key) not in (16, 24, 32):
            raise ValueError("Invalid AES key length")

        cipher = Cipher(algorithms.AES(key), modes.ECB())

        encryptor = cipher.encryptor()

        return encryptor.update(plaintext) + encryptor.finalize()
    
    def encrypt_message(self, plaintext, key, nonce):
        aes = AESGCM(key)

        # AES-GCM must never encrypt twice with the same key + nonce:
        # doing so leaks the XOR of the plaintexts and lets an attacker
        # forge authentication tags. The library does not check this,
        # so the engine does.
        pair = (hashlib.sha256(key).digest(), nonce)
        if pair in self._used_nonces:
            raise ValueError("Nonce reuse detected for this key")

        ciphertext = aes.encrypt(nonce, plaintext, None)
        self._used_nonces.add(pair)
        return ciphertext

    def decrypt_message(self, ciphertext, key, nonce):
        aes = AESGCM(key)

        return aes.decrypt(nonce, ciphertext, None)