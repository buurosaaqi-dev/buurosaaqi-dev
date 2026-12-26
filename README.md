<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/cover-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/cover-light.svg" />
  <img alt="0xVektor (@buurosaaqi-dev) — Security Researcher & Open Source Contributor" src="./assets/cover-dark.svg" width="100%" />
</picture>

<br />

```text
vektor@lab:~$ whoami --verbose
handle   : 0xVektor (@buurosaaqi-dev)
name     : Updyrahmaan Omer Hussein
origin   : Somaliland
focus    : Open Source Engineering · Security Research · White-Box Auditing · Reliability
approach : Read the code, map every invariant, prove root cause, ship regression-tested fixes
```

### About

I'm **Updyrahmaan Omer Hussein** (**`0xVektor` / `@buurosaaqi-dev`**), a **Computer Engineering** student, **Security Researcher**, and **Open-Source Contributor** based in **Somaliland**.

I work on deep source-code auditing, reliability engineering, and web/API security — tracing parsers, authentication layers, backup and deletion pipelines, and concurrent state machines to turn subtle edge cases into minimal reproductions, strict regression tests, and clean upstream patches. My merged work spans **Python, TypeScript, Go, Java, and PHP** codebases, from Apache frameworks to e-commerce platforms and security tooling.

<p>
  <img alt="26 merged upstream PRs" src="https://img.shields.io/badge/merged_upstream_PRs-26-2ea44f?style=flat-square" />
  <img alt="81% upstream merge rate" src="https://img.shields.io/badge/upstream_merge_rate-81%25-2ea44f?style=flat-square" />
  <img alt="Apache contributor" src="https://img.shields.io/badge/Apache-Wicket_%26_Struts-d22128?style=flat-square" />
  <img alt="OpenCart contributor" src="https://img.shields.io/badge/OpenCart-12_merged_PRs-23a1d1?style=flat-square" />
</p>

---

### Merged Upstream Open-Source Contributions

**26 merged pull requests** across 7 upstream projects. Highlights by project:

#### OpenCart — 12 merged PRs (security hardening, 4.1.x.x & 4.2.x.x)
| Pull Requests | Impact & Summary |
| --- | --- |
| [#15885](https://github.com/opencart/opencart/pull/15885) · [#15886](https://github.com/opencart/opencart/pull/15886) | Enforced backup table exclusions, SQL filename validation, and a restore table allowlist. |
| [#15887](https://github.com/opencart/opencart/pull/15887) · [#15888](https://github.com/opencart/opencart/pull/15888) | Enforced OCMOD path boundaries; hardened the extension installer and marketplace downloads. |
| [#15889](https://github.com/opencart/opencart/pull/15889) · [#15890](https://github.com/opencart/opencart/pull/15890) | Enforced filemanager, theme, and log path boundaries; sanitized mail headers and SMTP data. |
| [#15854](https://github.com/opencart/opencart/pull/15854) · [#15855](https://github.com/opencart/opencart/pull/15855) | Enforced canonical controller routes in Factory, Action, and the startup API gate. |
| [#15856](https://github.com/opencart/opencart/pull/15856) · [#15857](https://github.com/opencart/opencart/pull/15857) | Validated checkout payment eligibility, reward/credit balances, and cart option pricing. |
| [#15858](https://github.com/opencart/opencart/pull/15858) · [#15859](https://github.com/opencart/opencart/pull/15859) | Isolated the subscription cron customer session and removed unconditional invocation. |

#### Apache — Wicket & Struts
| Repository | Pull Request | Impact & Summary |
| --- | --- | --- |
| [`apache/wicket`](https://github.com/apache/wicket) | [#2088](https://github.com/apache/wicket/pull/2088) | Authorized thumbnail originals through `IAuthorizationStrategy` and cached scaled images by content, closing an authorization bypass and a cross-session cache leak in `ThumbnailImageResource`. |
| [`apache/wicket`](https://github.com/apache/wicket) | [#2089](https://github.com/apache/wicket/pull/2089) | Added `includeSubpackages` option to `PackageMapper` for encoding and decoding. |
| [`apache/struts`](https://github.com/apache/struts) | [#2218](https://github.com/apache/struts/pull/2218) | WW-5904: bounded pattern-resolved definitions cached per locale in the Tiles plugin. |

#### Security tooling & reliability
| Repository | Pull Request | Impact & Summary |
| --- | --- | --- |
| [`projectdiscovery/nuclei-templates`](https://github.com/projectdiscovery/nuclei-templates) | [#17860](https://github.com/projectdiscovery/nuclei-templates/pull/17860) | Added KEV detection template for `CVE-2026-102895` (GPUStack authentication bypass). |
| [`projectdiscovery/nuclei-templates`](https://github.com/projectdiscovery/nuclei-templates) | [#17864](https://github.com/projectdiscovery/nuclei-templates/pull/17864) | Added detection template for `CVE-2026-100397` (Rucio authentication bypass via SSH challenge token). |
| [`projectdiscovery/nuclei-templates`](https://github.com/projectdiscovery/nuclei-templates) | [#17896](https://github.com/projectdiscovery/nuclei-templates/pull/17896) | Refined PHP2Shell detection to skip intrusive crash probes against upstream-patched PHP versions. |
| [`FilipNone/cloudflare-ddns-webui`](https://github.com/FilipNone/cloudflare-ddns-webui) | [#23](https://github.com/FilipNone/cloudflare-ddns-webui/pull/23) | Implemented WebAuthn passkey authentication with cryptographic challenge verification. |
| [`FilipNone/cloudflare-ddns-webui`](https://github.com/FilipNone/cloudflare-ddns-webui) | [#24](https://github.com/FilipNone/cloudflare-ddns-webui/pull/24) | Added open-source licensing and contributor documentation. |
| [`Effect-TS/effect`](https://github.com/Effect-TS/effect) | [#11147](https://github.com/Effect-TS/effect/pull/11147) | Added `position` support to `String.indexOf` and `String.lastIndexOf`. |

#### Data-loss prevention — icloud_photos_downloader (5 merged PRs)
| Pull Request | Impact & Summary |
| --- | --- |
| [#1514](https://github.com/icloud-photos-downloader/icloud_photos_downloader/pull/1514) | Guarded `--delete-after-download` against deleting cloud assets when local downloads or companion files are incomplete. |
| [#1515](https://github.com/icloud-photos-downloader/icloud_photos_downloader/pull/1515) | Accounted for missing Live Photo video companions in `--until-found` pagination to avoid premature scan termination. |
| [#1516](https://github.com/icloud-photos-downloader/icloud_photos_downloader/pull/1516) | Prevented accidental iCloud deletion of Live Photos when combining `--delete-after-download` and `--skip-live-photos`, with unit tests. |
| [#1517](https://github.com/icloud-photos-downloader/icloud_photos_downloader/pull/1517) | Keyed `--delete-list` by unique `CPLAsset` record IDs so shared-master duplicates are reported as ambiguous; safely handled damaged assets missing `resOriginalRes`. |
| [#1518](https://github.com/icloud-photos-downloader/icloud_photos_downloader/pull/1518) | Preserved `0.0` GPS latitude/longitude and tolerated undecodable `captionEnc`/`extendedDescEnc` in XMP sidecars without dropping the full sidecar. |

---

### Selected Public Projects

| Project | Stack | Description |
| --- | --- | --- |
| [`ActionReady`](https://github.com/buurosaaqi-dev/ActionReady) | `Python` | Open-source GitHub Actions security and policy migration toolkit — offline workflow readiness scanner with SARIF reporting. |
| [`security-agent-chain`](https://github.com/buurosaaqi-dev/security-agent-chain) | `Python` | Security assessment orchestration pipeline connecting recon, DAST, SAST, and secrets detection with structured JSON output. |
| [`security-lab-cloud`](https://github.com/buurosaaqi-dev/security-lab-cloud) | `Docker` | Pre-configured cloud-native security research and assessment environment for GitHub Codespaces. |

---

### Core Engineering & Security Focus

#### 1. White-Box Auditing & Reliability Engineering
- **Invariant & State-Machine Analysis:** Tracing file-system I/O, backup deletion guards, serialization layers, routing engines, and error-handling paths to eliminate data-loss and edge-case bugs.
- **Access Control & Trust Boundaries:** Auditing authorization strategies, IDOR/BOLA, multi-tenant isolation, token/claim validation, and WebAuthn/OAuth/OIDC session workflows.
- **Path & Parser Boundaries:** Enforcing canonical routes and filesystem path boundaries; analyzing HTTP proxies and parsers for normalization mismatches.
- **Strict Verification & Regression Testing:** Minimal reproductions, tests that fail before the fix and pass after, strict typing and lint-clean patches.

#### 2. Security Detection & Automation
- Authoring high-signal Nuclei templates for known exploited vulnerabilities (KEV) with low false-positive rates.
- Building structured security orchestration and GitHub Actions policy tooling.

---

### Engineering Workflow

```text
  [01] Attack Surface & Codebase Mapping
        └─ Read source, map trust boundaries, CI constraints, and failure invariants
  [02] Root-Cause Isolation
        └─ Trace exact state transitions, parser edge cases, and data-integrity guards
  [03] Regression-First Verification
        └─ Write failing tests first; run strict linters, type checks, and full suites
  [04] Maintainer-Ready Patch
        └─ Ship minimal diffs, clear rationale, changelog entries, and signed commits
```

---

### Technical Stack

| Domain | Tools & Capabilities |
| --- | --- |
| **Languages** | `Python`, `TypeScript`, `Go`, `Java`, `PHP`, `Bash`, `SQL` |
| **Testing & Quality** | `pytest`, `mypy --strict`, `ruff`, `go test -race`, `go vet`, GitHub Actions CI |
| **Security & AppSec** | White-box Source Review, Nuclei Templates, Access Control & Auth Auditing, WebAuthn/OIDC, Burp Suite |
| **Systems & Infra** | HTTP/1.1 & HTTP/2, TLS / ACME, Reverse Proxies, Linux Networking, Docker, Devcontainers |

---

### Contribution Stats

<!-- STATS:START -->
| Metric | Value |
| --- | --- |
| Merged upstream PRs | **27** |
| Upstream projects contributed to | **8** (`Effect-TS/effect`, `FilipNone/cloudflare-ddns-webui`, `apache/struts`, `apache/wicket`, `biolend83/tubehaus`, `icloud-photos-downloader/icloud_photos_downloader`, `opencart/opencart`, `projectdiscovery/nuclei-templates`) |
| Upstream merge rate | **82%** |
| Total PRs authored | **53** (33 merged · 13 open) |
| Total stars earned | **2** |

<sub>Auto-updated daily by GitHub Actions · Last updated: 26 December 2026</sub>
<!-- STATS:END -->

#### Engineering Standards

`Regression tests first` · `Strict type & lint hygiene` · `Signed commits` · `Maintainer-grade PRs`

---

<p align="center">
  <sub>📍 Somaliland &nbsp;·&nbsp; <b>Updyrahmaan Omer Hussein</b> (<b>0xVektor</b>) &nbsp;·&nbsp; <a href="https://github.com/buurosaaqi-dev">@buurosaaqi-dev</a></sub>
</p>
