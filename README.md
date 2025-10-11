# Banking App Threat Model

A living, versioned threat model for a retail banking platform (mobile + web + APIs).

## Quick start
1. Read `/docs/overview.md` and `/docs/trust-boundaries.md`.
2. Pick a component under `/models/*`.
3. Add/modify threats in `threats_stride.yml` (or `threats_linddun.yml` for privacy).
4. Validate: `python3 scripts/validate.py` (or rely on GitHub Actions).

## Methodologies
- STRIDE (security) and LINDDUN (privacy)
- Risk scoring: Likelihood × Impact (1–5) with calibrated anchors in `/docs/risk-scoring.md`
- Attack trees + misuse/abuse cases (Mermaid in `/models/*/*.mmd`)
- Control mappings: DORA, PSD2/SCA, MiCA, PCI-DSS, NIST 800-53

## Contributing
- Open an issue using the “New Threat” template
- One PR per feature or integration
- CI must pass (schema + links + diagram render)

## Repo map
```
docs/                  # Overview, scope, trust boundaries, diagrams
models/                # Component threat models (YAML + Mermaid attack trees)
controls/              # Control catalog (app, infra, crypto, privacy)
mappings/              # Standard crosswalks (DORA, PSD2, MiCA, PCI, NIST)
checklists/            # Release/feature/vendor checklists
schemas/               # JSON Schemas for YAML validation
scripts/               # Local helpers (validation, diagram rendering hooks)
automation/            # GitHub Actions workflows
.github/ISSUE_TEMPLATE # Issue templates
examples/              # Sample threats & misuse cases
```
