# terra-public-record

Cryptographically indexed public documentation, Internet Archive (`web.archive.org`) snapshots, Software Heritage (`archive.softwareheritage.org`, Inria in partnership with UNESCO) git repository captures, and opening-post Discourse revision records for Terra (`phoenix-1`) governance and ecosystem protocols.

## Contents

- **[`ARCHIVE_INDEX.md`](./ARCHIVE_INDEX.md)** — Master table of `33` Internet Archive captures, `8` Software Heritage permanent git repository snapshots, and `21` live HTTP `SHA-256` baselines.
- **[`DOCUMENT_CLAUSES.md`](./DOCUMENT_CLAUSES.md)** — Indexed operational, governance, and legal clauses from published documentation (`Amp Governance`, `Disclaimer`, `Website Terms & Conditions`, `Community Guidelines`) as live on `2026-12-03`, alongside historical Wayback snapshots and commit timestamps.
- **[`FORUM_REVISIONS.md`](./FORUM_REVISIONS.md)** — Chronological log of public opening-post (`Post #1`) Discourse revision endpoints (`/posts/<id>/revisions/<v>.json`) and post-number sequence audits on `forum.phoenix.money`.
- **[`data/archive-manifest.json`](./data/archive-manifest.json)** — Machine-readable dataset (`SHA-256`: `337bcd335fcb2dc3e6ad2ba48182204229a2447423e6bdc7a0aa5de36bad50e0`).
- **[`proofs/archive-manifest.json.ots`](./proofs/archive-manifest.json.ots)** — OpenTimestamps cryptographic timestamp proof of `data/archive-manifest.json`.
- **[`scripts/check_drift.py`](./scripts/check_drift.py)** — Zero-dependency Python 3 CLI verifier (`python3 scripts/check_drift.py`) that compares live documentation pages against their `2026-12-03` `SHA-256` baseline to detect edits or removals.

## Verify Locally (Python 3, Zero Dependencies)

```bash
python3 scripts/check_drift.py
shasum -a 256 -c proofs/archive-manifest.json.sha256
# With opentimestamps-client installed:
ots info proofs/archive-manifest.json.ots
ots verify -f data/archive-manifest.json proofs/archive-manifest.json.ots
```

## Non-Affiliation & Fair-Excerpt Notice
Independent community governance research; not affiliated with, endorsed by, or operated on behalf of Terraform Labs, Phoenix Foundation, Phoenix Directive, ERIS Protocol, Backbone Labs, Astroport, or DAO DAO. Repository metadata and original scripts are licensed under MIT (`LICENSE`); short quotations in `DOCUMENT_CLAUSES.md` remain the property of their respective authors and are reproduced strictly for factual archival verification and governance commentary with full attribution to original public URLs.

See [`DISCLOSURE.md`](./DISCLOSURE.md) and [`CORRECTIONS.md`](./CORRECTIONS.md) for methodology, hash notes, and correction procedures.
