# TRNG using secrets module for cryptographic secure random number generation.
import secrets


class RandomSource:

    def generate(self, length: int) -> bytes:

        if type(length) is not int:
            raise TypeError("Length must be an integer")

        if length <= 0:
            raise ValueError("Length must be positive")

        return secrets.token_bytes(length)
