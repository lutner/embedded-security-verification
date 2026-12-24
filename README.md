# embedded-security-verification

Python-based verification framework for a simulated embedded security device. The project demonstrates security-focused QA, cryptographic verification, device abstraction, and automated testing without requiring physical hardware.

## Architecture

```mermaid
flowchart TD
    QA["Pytest verification suite"]

    subgraph HW["Device simulation and control"]
        direction TB
        FIX["Pytest fixtures"]
        FACT["Device factory"]
        IF["Device interface"]
        SIM["Device simulator"]
        REG["8-bit status registers"]
        POLL["Polling and timeout handling"]
        FIX --> FACT
        FACT --> SIM
        SIM -. implements .-> IF
        SIM --> REG
        POLL --> IF
        POLL --> REG
    end

    subgraph CR["Cryptographic operations and key management"]
        direction TB
        KM["Key manager"]
        KEYS["In-memory AES-256 keys and lifecycle state"]
        RNG["Python secrets / OS random source"]
        CE["Crypto engine"]
        AES["AES block known-answer testing"]
        GCM["AES-GCM authenticated encryption"]
        NT["In-memory key and nonce tracking"]
        HASH["SHA-256 and HMAC-SHA-256"]
        LIB["Python cryptography library"]
        KM --> KEYS
        KM --> RNG
        KM --> CE
        CE --> AES
        CE --> GCM
        CE --> NT
        CE --> HASH
        AES --> LIB
        GCM --> LIB
    end

    subgraph BOOT["Firmware authentication"]
        direction TB
        SB["Secure boot decision"]
        MSG["Signed firmware version and payload"]
        SIG["ECDSA signature verification"]
        TRUST["Configured trusted public key"]
        VER["Minimum permitted firmware version"]
        SB --> MSG
        SB --> SIG
        SIG --> TRUST
        SIG --> LIB
        SB --> VER
    end

    QA --> FIX
    QA --> REG
    QA --> POLL
    QA --> CE
    QA --> KM
    QA --> SB
    QA --> SIG
    QA -. mock device responses .-> IF

    classDef tests fill:#1d4ed8,color:#fff,stroke:#1e40af
    class QA tests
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

## Running the tests

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

## Scope and limitations

This is an educational software simulator, not a production hardware security module.

- Keys and nonce-tracking state are held in memory; they do not survive restart.
- Key handles identify keys but do not implement authorization or hardware-enforced isolation.
- In the current implementation, retirement blocks both encryption and decryption using the retired key. Deletion removes the dictionary entry, not necessarily every copy in memory.
- AES-ECB is used only for single-block known-answer verification, not general data encryption.
- Secure boot models an authentication and minimum-version decision; it does not boot real firmware or implement protected persistent rollback counters.
- Random key generation uses Python's system-backed `secrets` module, not a physical TRNG.

## Next steps

- Random-source interface verification and simulated entropy-source health checks (RCT and APT).
- Failure injection and recovery scenarios for the key lifecycle.
- Continuous integration and automated test reporting.
