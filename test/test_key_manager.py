import secrets
import pytest
from cryptography.exceptions import InvalidTag

from device.key_manager import KeyManager

def test_key_generation():
    manager = KeyManager()

    key_id = manager.generate_key()

    assert isinstance(key_id, str)
    assert len(key_id) == 32
    assert key_id in manager._keys
    assert len(manager._keys[key_id]) == 32
#  Test encryption and decryption
def test_encrypt_decrypt():
    manager = KeyManager()

    key_id = manager.generate_key()
    plaintext = b"Hello, World!"
    nonce = secrets.token_bytes(12)

    ciphertext = manager.encrypt(key_id, plaintext, nonce)
    decrypted = manager.decrypt(key_id, ciphertext, nonce)

    assert decrypted == plaintext   
#  Test key deletion
def test_delete_key():
    manager = KeyManager()

    key_id = manager.generate_key()
    assert key_id in manager._keys

    manager.delete_key(key_id)
    assert key_id not in manager._keys  

# Test encryption with a non-existent key   
def test_encrypt_with_nonexistent_key():
    manager = KeyManager()

    plaintext = b"Hello, World!"
    nonce = secrets.token_bytes(12)

    with pytest.raises(KeyError):
        manager.encrypt("nonexistent_key", plaintext, nonce)    
# Use deleted key
def test_use_deleted_key():
    manager = KeyManager()

    key_id = manager.generate_key()
    manager.delete_key(key_id)
    assert key_id not in manager._keys

    plaintext = b"Hello, World!"
    nonce = secrets.token_bytes(12)

    with pytest.raises(KeyError):
        manager.encrypt(key_id, plaintext, nonce)
#  Decrypt with wrong key   
def test_decrypt_with_wrong_key():
    manager = KeyManager()

    key_id1 = manager.generate_key()
    key_id2 = manager.generate_key()

    plaintext = b"Hello, World!"
    nonce = secrets.token_bytes(12)

    ciphertext = manager.encrypt(key_id1, plaintext, nonce)

    # key_id2 exists, so the lookup succeeds (no KeyError). The key is
    # simply the wrong one, so AES-GCM authentication fails instead.
    with pytest.raises(InvalidTag):
        manager.decrypt(key_id2, ciphertext, nonce)
# Decrypt with wrong nonce  
def test_decrypt_with_wrong_nonce():
    manager = KeyManager()

    key_id = manager.generate_key()

    plaintext = b"Hello, World!"
    nonce = secrets.token_bytes(12)
    wrong_nonce = secrets.token_bytes(12)

    ciphertext = manager.encrypt(key_id, plaintext, nonce)

    with pytest.raises(Exception):
        manager.decrypt(key_id, ciphertext, wrong_nonce)
# Encrypt with a different nonce: this is normal, correct usage,
# so it must succeed and produce a different ciphertext.
def test_encrypt_with_different_nonce():
    manager = KeyManager()

    key_id = manager.generate_key()

    plaintext = b"Hello, World!"
    nonce = secrets.token_bytes(12)
    other_nonce = secrets.token_bytes(12)

    ciphertext1 = manager.encrypt(key_id, plaintext, nonce)
    ciphertext2 = manager.encrypt(key_id, plaintext, other_nonce)

    assert ciphertext1 != ciphertext2

# Encrypt twice with the SAME nonce and key: this is the dangerous case,
# so it must be rejected.
def test_encrypt_with_reused_nonce():
    manager = KeyManager()

    key_id = manager.generate_key()

    plaintext = b"Hello, World!"
    nonce = secrets.token_bytes(12)

    manager.encrypt(key_id, plaintext, nonce)

    with pytest.raises(ValueError, match="Nonce reuse"):
        manager.encrypt(key_id, plaintext, nonce)
#  Rotate key
def test_rotate_key():
    manager = KeyManager()

    key_id = manager.generate_key()
    old_key = manager._keys[key_id]

    # Rotate the key by generating a new one
    new_key_id = manager.generate_key()
    new_key = manager._keys[new_key_id]

    assert old_key != new_key
    assert new_key_id in manager._keys
#  Test encryption and decryption with the new key
def test_encrypt_decrypt_with_new_key():
    manager = KeyManager()

    key_id = manager.generate_key()
    plaintext = b"Hello, World!"
    nonce = secrets.token_bytes(12)

    ciphertext = manager.encrypt(key_id, plaintext, nonce)
    decrypted = manager.decrypt(key_id, ciphertext, nonce)

    assert decrypted == plaintext

    # Rotate the key by generating a new one
    new_key_id = manager.generate_key()
    new_nonce = secrets.token_bytes(12)

    new_ciphertext = manager.encrypt(new_key_id, plaintext, new_nonce)
    new_decrypted = manager.decrypt(new_key_id, new_ciphertext, new_nonce)

    assert new_decrypted == plaintext
# Test encryption and decryption with the old key after rotation   
def test_encrypt_decrypt_with_old_key_after_rotation():
    manager = KeyManager()

    key_id = manager.generate_key()
    plaintext = b"Hello, World!"
    nonce = secrets.token_bytes(12)

    ciphertext = manager.encrypt(key_id, plaintext, nonce)
    decrypted = manager.decrypt(key_id, ciphertext, nonce)

    assert decrypted == plaintext

    # Rotate the key by generating a new one
    new_key_id = manager.generate_key()
    new_nonce = secrets.token_bytes(12)

    new_ciphertext = manager.encrypt(new_key_id, plaintext, new_nonce)
    new_decrypted = manager.decrypt(new_key_id, new_ciphertext, new_nonce)

    assert new_decrypted == plaintext

    # Ensure that the old key can still decrypt its own ciphertext
    old_decrypted_after_rotation = manager.decrypt(key_id, ciphertext, nonce)
    assert old_decrypted_after_rotation == plaintext
# Deleted key can not be used for encryption or decryption                                    
def test_deleted_key_cannot_be_used():
    manager = KeyManager()

    key_id = manager.generate_key()
    plaintext = b"Hello, World!"
    nonce = secrets.token_bytes(12)

    # Delete the key
    del manager._keys[key_id]

    # Attempt to use the deleted key for encryption.
    # The key ID is no longer in the dictionary, so the lookup raises
    # KeyError (same behaviour as test_use_deleted_key).
    with pytest.raises(KeyError):
        manager.encrypt(key_id, plaintext, nonce)

    # Attempt to use the deleted key for decryption
    with pytest.raises(KeyError):
        manager.decrypt(key_id, b"dummy ciphertext", nonce)
    
def test_key_rotation():
    manager = KeyManager()

    old_key = manager.generate_key()
    new_key = manager.rotate_key(old_key)

    assert old_key != new_key    

def test_retired_key_cannot_encrypt():
    manager = KeyManager()

    old_key = manager.generate_key()
    manager.rotate_key(old_key)

    with pytest.raises(ValueError, match="Key is retired"):
        manager.encrypt(
            old_key,
            b"Test message",
            secrets.token_bytes(12)
        )    
# Test that a retired key cannot be used for decryption
def test_retired_key_cannot_decrypt():
    manager = KeyManager()

    old_key = manager.generate_key()
    new_key = manager.rotate_key(old_key)

    plaintext = b"Hello, World!"
    nonce = secrets.token_bytes(12)

    # Encrypt with the new key
    ciphertext = manager.encrypt(new_key, plaintext, nonce)

    # Attempt to decrypt with the retired old key
    with pytest.raises(ValueError, match="Key is retired"):
        manager.decrypt(old_key, ciphertext, nonce)
#  test_new_key_can_encrypt_and_decrypt
def test_new_key_can_encrypt_and_decrypt():
    manager = KeyManager()

    old_key = manager.generate_key()
    new_key = manager.rotate_key(old_key)

    plaintext = b"Hello, World!"
    nonce = secrets.token_bytes(12)

    # Encrypt with the new key
    ciphertext = manager.encrypt(new_key, plaintext, nonce)

    # Decrypt with the new key
    decrypted = manager.decrypt(new_key, ciphertext, nonce)

    assert decrypted == plaintext   
# Test that rotating a non-existent key raises KeyError
def test_rotate_nonexistent_key():
    manager = KeyManager()

    with pytest.raises(KeyError, match="Unknown key"):
        manager.rotate_key("nonexistent_key")
# Test that rotating a retired key raises ValueError
def test_rotate_retired_key():
    manager = KeyManager()

    old_key = manager.generate_key()
    manager.rotate_key(old_key)  # Retire the old key

    with pytest.raises(ValueError, match="Key already retired"):
        manager.rotate_key(old_key)
# Test that deleting a retired key does not raise an error
def test_delete_retired_key():
    manager = KeyManager()

    old_key = manager.generate_key()
    manager.rotate_key(old_key)  # Retire the old key

    # Deleting a retired key should not raise an error
    manager.delete_key(old_key)

    assert old_key not in manager._keys
# Test that deleting a non-existent key does not raise an error
def test_delete_nonexistent_key():
    manager = KeyManager()

    # Deleting a non-existent key should not raise an error
    manager.delete_key("nonexistent_key")
#  test_rotate_unknown_key  
def test_rotate_unknown_key():
    manager = KeyManager()

    with pytest.raises(KeyError, match="Unknown key"):
        manager.rotate_key("unknown_key")
#  test_rotate_already_retired_key  
def test_rotate_already_retired_key():
    manager = KeyManager()

    old_key = manager.generate_key()
    manager.rotate_key(old_key)  # Retire the old key

    with pytest.raises(ValueError, match="Key already retired"):
        manager.rotate_key(old_key)
                                                    