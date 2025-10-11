# Data Classification (sample)

| Class         | Examples                          | Storage Requirements                      |
|---------------|-----------------------------------|-------------------------------------------|
| Secret        | Auth tokens, encryption keys      | Encrypted at rest with HSM-backed keys    |
| Confidential  | Account balances, PII             | Encrypted at rest, strict access controls |
| Internal      | Telemetry, non-PII logs           | Minimize PII; retention ≤ 90 days         |
