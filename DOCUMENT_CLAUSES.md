# Indexed Public Governance & Legal Clauses (As Published `2026-12-03`)

This index records short, factual excerpts of key operational, governance, and legal clauses from public documentation alongside their archival links and `2026-12-03` HTTP `SHA-256` digests. Full documents remain hosted at their original URLs and linked Internet Archive snapshots.

---

## 1. ERIS Protocol — `Amp Governance` Documentation
- **Live URL:** `https://docs.erisprotocol.com/products/amp-governance/`
- **2026-12-03 HTTP SHA-256:** `5ec88d899202705c8b7b4f7fe29b28f80177e806e0752cb06ed4297bd0b3ff6a` *(see `data/archive-manifest.json`)*
- **Wayback Snapshot:** <https://web.archive.org/web/20230930165130/https://docs.erisprotocol.com/products/amp-governance/>
- **Upstream Git Repository (`erisprotocol/docs`):** `HEAD` commit `f7e1f222ad1d5c48ea49127a5154058ee2c7da7c` (`2025-04-27T15:57:44Z`)

### Recorded Clauses
- **Validator Selection & Delegation Control:**
  > *"We want to allow a diversified set of validators without us interfering or controlling delegations."*
- **Critique of Closed-Door Validator Selection:**
  > *"Using friendly or own validators: Other protocols, while communicating decentralization, are selecting friendly validators or even delegate to their own validators. Many of these deals happen behind closed doors and the process is intransparent."*
- **Purpose of `vAMP` Gauge:**
  > *"This is a major step for a LSD, as it gives back the delegation and governance power of the protocol funds back to the user, as each user can participate and vote on the protocol delegations."*

### Subsequent Public Announcement & Code Changes (`2026-11-30` – `2026-12-03`)
- **`erisprotocol/contracts-terra` Commit `e74ae5fdbb6caf6461eed3ff62bdc3260b5f30bb` (`2026-11-30T02:30:08Z`):** Commit message `"allow orderly shutdown"` bumping `eris-gov-voting-escrow` to `1.5.0`.
- **Medium Announcement (`2026-12-03T03:51:19Z`):** `https://medium.com/@eris_protocol/eris-protocol-changes-to-amp-governance-d98b792b84cc` — announces discontinuation of `vAMP` governance over delegations.
- **`erisprotocol/contracts-terra` Commit `ad7c0cfd9067d99300da67679ba02306f1a3af40` (`2026-12-03T04:08:28Z`):** Commit message `"voting_escrow: keep push update compatible with deployed gauges"` bumping `eris-gov-voting-escrow` to `1.5.1`, noting in `packages/eris/src/voting_escrow.rs`:
  > *"Receivers parse it with `deny_unknown_fields` (cw_serde), so this field set is frozen: adding a field breaks every deployed receiver (and with it every lock / withdraw)."*

---

## 2. ERIS Protocol — `Disclaimer`
- **Live URL:** `https://docs.erisprotocol.com/legal/disclaimer/`
- **Wayback Snapshot:** <https://web.archive.org/web/20250904182015/https://docs.erisprotocol.com/legal/disclaimer/>

### Recorded Clauses
- **Open-Source Release Statement:**
  > *"The smart-contracts will be closed source until a full external code audit has been fulfilled. Afterwards the contracts will be released as open-source for anybody to review."*
- **No Ongoing Management Expectation:**
  > *"No ongoing management. Consistent with the ethos of community governance embodied by decentralised finance, following the launch of the Platform, neither ERIS Personnel, nor any service providers, should be expected or relied upon to have a material ongoing role in the development or maintenance of the ERIS platform."*

---

## 3. ERIS Protocol — `Website Terms & Conditions`
- **Live URL:** `https://docs.erisprotocol.com/legal/toc/`
- **Wayback Snapshot (`2026-12-02`):** <https://web.archive.org/web/20261202212915/https://docs.erisprotocol.com/legal/toc/>

### Recorded Clauses
- **Section 1 (Frontend Independence & Autonomous Smart Contracts):**
  > *"There is no further control by or interaction with the Site Operator (or the relevant affiliate) which had deployed the smart contract."*
  > *"Using Terra or the ERIS Smart Contract Protocol does not require use of the Websites."*
- **Section 2.3 (No Ongoing Maintenance Role):**
  > *"No person, including, but not limited to, the Site Operator, should be expected or relied upon to have an ongoing role in the development or maintenance of the Websites."*
- **Section 3.2 (Code License Reference):**
  > *"The licence in respect of the code used in connection with Eris Protocol is available at [https://github.com/erisprotocol/eris-contracts], and will be freely licensed under the applicable licence set out thereon."* *(Note: `erisprotocol/contracts-terra` includes a root `GPL-3.0` `LICENSE` alongside `Apache-2.0` crate headers and a `README.md` restriction notice on `contracts/arb-vault`.)*
- **Section 8 (Governing Law & Arbitration):**
  > *"These Terms will be governed by and construed in accordance with the laws of Germany... referred to and finally resolved by arbitration administered by the German Institution for Arbitration - Deutschen Institution für Schiedsgerichtsbarkeit ('DIS')... The seat of the arbitration shall be Germany."*

---

## 4. Phoenix Directive / Forum — `Community Guidelines` & Subdomains
- **Repository File:** `https://github.com/phoenix-directive/docs/blob/main/community-guidelines.md` (commit `ee361d66c5f9e3603ba2efa55376914caed2eb95`, `2026-10-19T02:18:12Z`)
- **Bylaws Document in Same Repository:** `https://github.com/phoenix-directive/docs/blob/main/Phoenix%20Foundation%20-%20Bylaws.pdf` (commit `264ae4d`, `2026-10-14`, Wayback repo snapshot <https://web.archive.org/web/20261202213611/https://github.com/phoenix-directive/docs>)
- **Subdomain Status (`https://docs.phoenix.money/`):** Returned `HTTP 404` on `2026-12-03`; prior capture preserved at <https://web.archive.org/web/20260412164301/http://docs.phoenix.money/>.

### Recorded Clause (`community-guidelines.md`)
- **Data-Backed Criticism Standard:**
  > *"Constructive criticism is encouraged as long as it is clearly backed up by data or other sources of information."*
