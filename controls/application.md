# Application Controls

- Input validation & canonicalization
- Centralized auth (OIDC), WebAuthn where possible
- Session rotation on privilege change; SameSite=strict; short TTL
- SAST/DAST/SCA in CI; dependency pinning; commit signing
- Anti-automation: rate-limits, CAPTCHA alternatives, challenge-based bot mgmt
