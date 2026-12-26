# Embedded Security Verification

A Python and pytest project for testing a simulated embedded device and security software without a physical board. The suite covers device state transitions, cryptographic operations, firmware authentication, key rotation and entropy-source health checks.

## Architecture

Arrows show which components the tests exercise and which dependencies each component uses. The entropy checks run on sample data independently of key generation.

```mermaid
flowchart TD
    QA["pytest"]
    QA --> D["Device tests"]
    QA --> C["Cryptography and key tests"]
    QA --> B["Firmware tests"]
    QA --> R["Randomness tests"]

    D --> F["Fixture and factory"]
    F --> S["DeviceSimulator"]
    S -. implements .-> I["DeviceInterface"]
    D --> P["Poller with mocked device or clock"]
    P --> I
    P --> REG["Status register flags"]
    S --> REG

    C --> K["KeyManager: in-memory AES-256 keys"]
    K --> E["CryptoEngine"]
    C --> E
    E --> A["AES block and AES-GCM with nonce tracking"]
    E --> H["SHA-256 and HMAC"]

    B --> SB["SecureBoot: signed version and firmware"]
    SB --> SIG["ECDSA verification"]
    SB --> V["Minimum version policy"]

    R --> RS["RandomSource"]
    RS --> OS["Python secrets"]
    K --> OS
    R --> EH["Byte samples: RCT and APT"]
```

## Running the tests

From the repository root on macOS or Linux, run the following commands.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
```

For a short demonstration, run the polling, secure boot and entropy tests with individual test names visible.

```bash
python -m pytest -v test/test_mocking.py test/test_secure_boot.py test/test_entropy_health.py
```

## Verification coverage

| Area | Verification focus |
| --- | --- |
| Device abstraction | Interfaces, factory, fixtures, independent simulator instances |
| Registers and device states | Bit masks, input validation, status transitions and reset |
| Polling and mocking | Completion, error reporting, timeout handling, simulated responses |
| Cryptography | AES known-answer vectors, AES-GCM round trips, authentication failures and nonce reuse |
| Integrity and authentication | SHA-256, HMAC-SHA-256 and ECDSA verification |
| Secure boot | Firmware authenticity, signed version metadata and minimum-version checks |
| Key management | AES-256 generation, key handles, rotation, retirement, deletion and invalid key access |
| Random byte generation | Output type and length, invalid inputs and a basic two-output comparison |
| Entropy health checks | Repetition Count Test (RCT), Adaptive Proportion Test (APT), cutoff behavior and invalid input |

## Example: two checks on the same samples

For the eight byte values `[0, 0, 1, 0, 0, 1, 0, 0]`, the longest run of identical bytes is two. RCT passes with a cutoff of five. APT counts the first value, zero, six times in the window. It fails at a cutoff of six. This example shows how a source can produce a frequent value without long consecutive runs.

## Scope and limitations

This is an educational software simulator, not a production hardware security module.

- Keys and nonce-tracking state are held in memory; they do not survive restart.
- Key handles identify keys but do not implement authorization or hardware-enforced isolation.
- In the current implementation, retirement blocks both encryption and decryption using the retired key. Deletion removes the dictionary entry, not necessarily every copy in memory.
- AES-ECB is used only for single-block known-answer verification, not general data encryption.
- Secure boot models an authentication and minimum-version decision; it does not boot real firmware or implement protected persistent rollback counters.
- Random key generation uses Python's system-backed `secrets` module, not a physical TRNG.
- RCT and APT use illustrative cutoffs and finite byte samples. Passing these checks does not establish entropy quality or standards compliance.

## Next steps

- Add exact-cutoff and invalid-cutoff cases for APT.
- Failure injection and recovery scenarios for the key lifecycle.
- Continuous integration and automated test reporting.
