# Created key ID and key management for the device.
import secrets
from uuid import uuid4

from device.crypto_engine import CryptoEngine


class KeyManager:

    def __init__(self):
        self._keys = {}
        self._engine = CryptoEngine()
        self._retired_keys = set()

    def generate_key(self) -> str:
        key_id = uuid4().hex
        self._keys[key_id] = secrets.token_bytes(32)
        return key_id

    def encrypt(self, key_id: str,
            plaintext: bytes, nonce: bytes) -> bytes:

        key = self._keys[key_id]

        if key_id in self._retired_keys:
            raise ValueError("Key is retired")

        return self._engine.encrypt_message(
            plaintext, key, nonce
        )

    def decrypt(self, key_id: str,
                ciphertext: bytes, nonce: bytes) -> bytes:

        key = self._keys[key_id]

        if key_id in self._retired_keys:
            raise ValueError("Key is retired")

        return self._engine.decrypt_message(
            ciphertext, key, nonce
        )

    def delete_key(self, key_id: str) -> None:
        # pop(..., None) removes the key if present and does nothing
        # otherwise, so deleting an unknown key is safe (idempotent).
        self._keys.pop(key_id, None)
        self._retired_keys.discard(key_id)
    
    def rotate_key(self, key_id: str) -> str:
        if key_id not in self._keys:
            raise KeyError("Unknown key")

        if key_id in self._retired_keys:
            raise ValueError("Key already retired")

        new_key_id = self.generate_key()

        self._retired_keys.add(key_id)

        return new_key_id