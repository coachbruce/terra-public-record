# Public Forum Revision & Post-Sequence Audit (`forum.phoenix.money`)

Discourse exposes post edit histories publicly via `/posts/<post_id>/revisions/<version>.json` when public edit history is enabled (the standard Discourse default). All records below are derived directly from those public JSON endpoints as observed on `2026-12-03`.

**Selection Criteria:**
- **Section 1** audits all active `forum.phoenix.money` governance and foundation-oversight threads from October–December 2026 (`Topics #47, #62, #64, #72, #87, #104`).
- **Section 2** indexes every publicly accessible opening-post (`Post #1`) revision endpoint (`version >= 2`) across governance-proposal, chain-upgrade, and foundation-charter threads (`Topics #10, #42, #45, #47`).

## 1. Post-Number Sequence Gaps on Governance Threads

In Discourse, missing `post_number` integers within a topic's public `post_stream` indicate posts that are not publicly visible (for example: author-deleted posts, moderator-removed posts, unlisted/split posts, or staff whispers).

| Topic ID | Governance Thread Scope | Public Posts | Highest Post `#` | Post Numbers Not Publicly Visible |
| ---: | :--- | ---: | ---: | :--- |
| [47](https://forum.phoenix.money/t/47) | Emergency Supervisor Appointment Thread | 92 | 100 | `#64`, `#68`, `#69`, `#70`, `#77`, `#93`, `#94`, `#99` |
| [62](https://forum.phoenix.money/t/62) | Alliance Rewards Suspension Thread | 8 | 10 | `#4`, `#6` |
| [64](https://forum.phoenix.money/t/64) | Foundation Funding & Oversight Changes Thread | 5 | 6 | `#4` |
| [72](https://forum.phoenix.money/t/72) | Foundation Governance Authority Discussion Thread | 40 | 40 | None |
| [87](https://forum.phoenix.money/t/87) | TLA Incentives & Validator Stake Governance Thread | 19 | 20 | `#7` |
| [104](https://forum.phoenix.money/t/104) | TLA & Treasury Upgrade Authority Transfer Thread | 1 | 1 | None |

## 2. Opening-Post (`Post #1`) Public Revision Endpoints

| Topic | Post `#` | Version | Revision Timestamp (UTC) | Public Discourse JSON Endpoint | Response `SHA-256` (`2026-12-03`) |
| ---: | ---: | :--- | :--- | :--- | :--- |
| `47` | `#1` | `v2` | `2026-10-16T12:20:08.973Z` | [https://forum.phoenix.money/posts/139/revisions/2.json](https://forum.phoenix.money/posts/139/revisions/2.json) | `51fb5f28e5bb52d0c61f2aa7527e2d1ac615395be960cd4c72f1ec265dd0ebbc` |
| `47` | `#1` | `v3` | `2026-10-16T14:13:21.171Z` | [https://forum.phoenix.money/posts/139/revisions/3.json](https://forum.phoenix.money/posts/139/revisions/3.json) | `459c5d07db0b56576a059917ccd3cb6d315e0cfc3f25fd27d4bd6ce68273e8b8` |
| `47` | `#1` | `v4` | `2026-10-19T09:11:56.264Z` | [https://forum.phoenix.money/posts/139/revisions/4.json](https://forum.phoenix.money/posts/139/revisions/4.json) | `6cf3317558c030d6445b5b0a2c6ad333d34b8546ef2193a3d1778e51ffec9bdb` |
| `47` | `#1` | `v5` | `2026-10-23T02:20:07.043Z` | [https://forum.phoenix.money/posts/139/revisions/5.json](https://forum.phoenix.money/posts/139/revisions/5.json) | `15557db9d781ff088ced771447867b29c3b6a96930af9e5ddd05813e6befeff9` |
| `10` | `#1` | `v2` | `2025-11-25T08:33:35.702Z` | [https://forum.phoenix.money/posts/11/revisions/2.json](https://forum.phoenix.money/posts/11/revisions/2.json) | `1c595347855bc3a4bd90e1d248fbd21031db718ec3c79afeb38a636ce80daea8` |
| `10` | `#1` | `v3` | `2025-11-27T10:48:27.199Z` | [https://forum.phoenix.money/posts/11/revisions/3.json](https://forum.phoenix.money/posts/11/revisions/3.json) | `4b2d0217bdb2dd86a9fa9fc8583c945e04f7d01d73091aa05681ac7c1a4f594c` |
| `10` | `#1` | `v4` | `2025-12-11T18:19:58.093Z` | [https://forum.phoenix.money/posts/11/revisions/4.json](https://forum.phoenix.money/posts/11/revisions/4.json) | `aeed8fb6b5fcec090dfa050fc5f4dcabbaf928531420646b229628060fe6a763` |
| `42` | `#1` | `v2` | `2026-09-11T08:57:14.751Z` | [https://forum.phoenix.money/posts/127/revisions/2.json](https://forum.phoenix.money/posts/127/revisions/2.json) | `8f42dee80e75315a96660cf22d74640cb69aaa04d4fee545a7fae733f11198f9` |
| `42` | `#1` | `v3` | `2026-09-11T10:18:16.613Z` | [https://forum.phoenix.money/posts/127/revisions/3.json](https://forum.phoenix.money/posts/127/revisions/3.json) | `564fc0ee65a0a6fad3dab80f48b2c50ac67471910cd5d6e760d7027dae6ba917` |
| `42` | `#1` | `v4` | `2026-09-11T10:26:24.089Z` | [https://forum.phoenix.money/posts/127/revisions/4.json](https://forum.phoenix.money/posts/127/revisions/4.json) | `7d4278aa37b1aa71dd2dbf4dc21dedbd581631d469051b022d16233091d541ac` |
| `45` | `#1` | `v2` | `2026-10-06T01:04:59.723Z` | [https://forum.phoenix.money/posts/136/revisions/2.json](https://forum.phoenix.money/posts/136/revisions/2.json) | `8b12d443babf4fabbf94bbed3f47980fca74d3c966238acca1486dd9c666ebee` |
