# embedded-security-verification
Python-based verification framework for a simulated embedded security device, covering cryptographic operations, secure boot, register validation and automated security testing.
## Architecture

The framework provides a modular Python-based testing
environment for simulated embedded security devices.

```mermaid
flowchart TD
    QA[Pytest Test Automation]

    QA --> RT[Register Tests]
    QA --> DT[Device Tests]
    QA --> FT[Factory Tests]
    QA --> CT[Cryptography Tests]

    DT --> PF[Pytest Fixtures]
    PF --> DF[Device Factory]
    FT --> DF
    DF --> DS[Device Simulator]

    DS -. Implements .-> DI[Device Interface]
    DS --> SR[Status Registers]
    RT --> SR

    CT --> CE[Crypto Engine]
    CE --> AES[AES Block Encryption]
    CE --> GCM[AES-GCM]
    CE --> NT[Nonce Tracking]

    AES --> CL[Cryptography Library]
    GCM --> CL
```