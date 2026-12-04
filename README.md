# terra-public-record

Cryptographically timestamped public-record index, `SHA-256` manifest, Internet Archive (`web.archive.org`) and Software Heritage (`archive.softwareheritage.org`, Inria in partnership with UNESCO) registry, mechanical forum revision/sequence inventory, and assembled on-chain governance records for Terra (`phoenix-1`), Phoenix Directive / Phoenix Foundation, ERIS Protocol, Creda, Votion, and ecosystem governance.

## Architecture (3-Layer Public Preservation)

1. **`terra-public-record` (This Repository — Core Proof & Index Layer):**
   - **[`ARCHIVE_INDEX.md`](./ARCHIVE_INDEX.md)** & **[`data/archive-manifest.json`](./data/archive-manifest.json)** — Master index of `28` upstream git repositories (with verified `2026-12-02` `HEAD` commits & offline bundle `SHA-256` digests), `40` Internet Archive (`web.archive.org`) snapshots (including raw `id_` payloads for static pages and compiled SPA JS bundles), and `21` HTTP `SHA-256` baselines (`2026-12-03`).
   - **[`FORUM_REVISIONS.md`](./FORUM_REVISIONS.md)** — Complete, unfiltered forum-wide inventory across all `56` `forum.phoenix.money` topics (`10` topics with post-number discrepancies [`6` mid-stream gaps + `4` tail count offsets] and `20` topics with edited opening posts / `36` opening-post revision endpoints).
   - **[`DOCUMENT_CLAUSES.md`](./DOCUMENT_CLAUSES.md)** — Short attributed excerpts of key operational, licensing, and governing-law clauses from public documentation.
   - **[`captures/onchain-proposals/`](./captures/onchain-proposals/)** (`12` files) — Assembled public LCD governance proposal exports covering `32` selected Terra L1 governance proposals (`2022–2026`, within `#3460–#4862`) and `11` DAO DAO / CW3 multisig governance contracts.
   - **[`proofs/`](./proofs/)** — Multi-authority RFC 3161 timestamp tokens (**DigiCert**, **Sectigo**, **Apple** `.tsr`) and **OpenTimestamps** calendar receipts (`.ots`, `PendingAttestation` until Bitcoin block confirmation via `ots upgrade`) sealing **both** this repository (`SHA256SUMS.txt`, covering all `23` non-proof files here) **and** all `335` files in the companion captures repository (`CAPTURES_SHA256SUMS.txt`).
2. **[`terra-public-captures`](https://github.com/coachbruce/terra-public-captures) (Companion Raw Captures Mirror):** Full public website HTML/CSS snapshots, `1440×2400` viewport SPA captures, `42` verbatim Commonwealth Markdown backups, `56` complete `forum.phoenix.money` topic JSONs + `123` raw revision JSONs, and cross-chain forum exports.
3. **Native GitHub Forks & [`terra-continuity-register`](https://github.com/coachbruce/terra-continuity-register):** Full branch-and-tag forks of the `28` upstream `erisprotocol/*`, `phoenix-directive/*`, and `credafinance/creda-docs` repositories, plus the `84`-contract `phoenix-1` control-surface register and frontend-independent CLI runbook.

## Verify Cryptographic Integrity & RFC 3161 Proofs Locally

```bash
# 1. Verify all 23 non-proof files in terra-public-record match proofs/SHA256SUMS.txt
shasum -a 256 -c proofs/SHA256SUMS.txt

# 2. Verify RFC 3161 Time Stamping Authority signatures (OpenSSL 3.x + system CA bundle)
openssl ts -verify -data proofs/SHA256SUMS.txt -in proofs/SHA256SUMS.digicert.tsr -CAfile /etc/ssl/cert.pem
openssl ts -verify -data proofs/CAPTURES_SHA256SUMS.txt -in proofs/CAPTURES_SHA256SUMS.digicert.tsr -CAfile /etc/ssl/cert.pem

# (Note: macOS built-in LibreSSL rejects Sectigo ESS-signing-cert-v2 under -verify; use Homebrew OpenSSL 3: /opt/homebrew/opt/openssl@3/bin/openssl ts -verify ...)
openssl ts -reply -in proofs/SHA256SUMS.digicert.tsr -text
openssl ts -reply -in proofs/SHA256SUMS.sectigo.tsr -text
openssl ts -reply -in proofs/SHA256SUMS.apple.tsr -text

# 3. Inspect or upgrade OpenTimestamps calendar receipts
ots info proofs/SHA256SUMS.txt.ots
```

## Non-Affiliation Notice
Independent community archival and governance research repository; not affiliated with, endorsed by, or operated on behalf of Terraform Labs, Phoenix Foundation, Phoenix Directive, ERIS Protocol, Backbone Labs, Creda, Votion, Astroport, or DAO DAO. Original indexing scripts and metadata are MIT-licensed (`LICENSE`); referenced upstream materials remain subject to their respective licenses.
