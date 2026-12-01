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

I'm **Updyrahmaan Omer Hussein** (**`0xVektor` / `@buurosaaqi-dev`**), a **Computer Engineering** student, **Security Researcher**, and **Open-Source Contributor** based in **Somaliland**, working across **Python**, **TypeScript**, and **Go**.

I focus on deep source-code auditing, reliability engineering, and web/API security — tracing parsers, authentication layers, backup pipelines, and concurrent state machines to turn subtle edge cases into minimal reproductions, strict regression tests, and clean upstream patches.

---

### Merged Upstream Open-Source Contributions

| Repository | Pull Request | Impact & Summary |
| --- | --- | --- |
| [`icloud-photos-downloader/icloud_photos_downloader`](https://github.com/icloud-photos-downloader/icloud_photos_downloader) | [`#1518`](https://github.com/icloud-photos-downloader/icloud_photos_downloader/pull/1518) | Preserved `0.0` GPS latitude/longitude and tolerated undecodable `captionEnc`/`extendedDescEnc` in XMP sidecars without dropping the full sidecar. |
| [`icloud-photos-downloader/icloud_photos_downloader`](https://github.com/icloud-photos-downloader/icloud_photos_downloader) | [`#1517`](https://github.com/icloud-photos-downloader/icloud_photos_downloader/pull/1517) | Keyed `--delete-list` by unique `CPLAsset` record IDs so shared-master duplicates are reported as ambiguous, and safely handled damaged assets missing `resOriginalRes`. |
| [`icloud-photos-downloader/icloud_photos_downloader`](https://github.com/icloud-photos-downloader/icloud_photos_downloader) | [`#1516`](https://github.com/icloud-photos-downloader/icloud_photos_downloader/pull/1516) | Prevented accidental iCloud deletion of Live Photos when combining `--delete-after-download` and `--skip-live-photos`, with unit tests. |
| [`icloud-photos-downloader/icloud_photos_downloader`](https://github.com/icloud-photos-downloader/icloud_photos_downloader) | [`#1515`](https://github.com/icloud-photos-downloader/icloud_photos_downloader/pull/1515) | Accounted for missing Live Photo video companions in `--until-found` pagination logic to avoid premature scan termination. |
| [`icloud-photos-downloader/icloud_photos_downloader`](https://github.com/icloud-photos-downloader/icloud_photos_downloader) | [`#1514`](https://github.com/icloud-photos-downloader/icloud_photos_downloader/pull/1514) | Guarded `--delete-after-download` against deleting cloud assets when local downloads or companion files are incomplete. |
| [`projectdiscovery/nuclei-templates`](https://github.com/projectdiscovery/nuclei-templates) | [`#17896`](https://github.com/projectdiscovery/nuclei-templates/pull/17896) | Refined PHP2Shell detection logic to skip intrusive crash probes against upstream-patched PHP versions. |
| [`projectdiscovery/nuclei-templates`](https://github.com/projectdiscovery/nuclei-templates) | [`#17860`](https://github.com/projectdiscovery/nuclei-templates/pull/17860) | Added KEV detection template for `CVE-2026-102895` (GPUStack authentication vulnerability). |
| [`FilipNone/cloudflare-ddns-webui`](https://github.com/FilipNone/cloudflare-ddns-webui) | [`#23`](https://github.com/FilipNone/cloudflare-ddns-webui/pull/23) | Implemented WebAuthn passkey authentication with cryptographic challenge verification. |
| [`FilipNone/cloudflare-ddns-webui`](https://github.com/FilipNone/cloudflare-ddns-webui/pull/24) | [`#24`](https://github.com/FilipNone/cloudflare-ddns-webui/pull/24) | Added open-source licensing and contributor documentation. |

---

### Selected Public Projects

| Project | Stack | Description |
| --- | --- | --- |
| [`ActionReady`](https://github.com/buurosaaqi-dev/ActionReady) | `Python` | Open-source GitHub Actions security and policy migration toolkit. |
| [`security-agent-chain`](https://github.com/buurosaaqi-dev/security-agent-chain) | `Python` | Autonomous security & assessment orchestration pipeline connecting recon, DAST, SAST, and secrets detection with structured JSON output. |
| [`security-lab-cloud`](https://github.com/buurosaaqi-dev/security-lab-cloud) | `Docker` | Pre-configured cloud-native security research and assessment environment for GitHub Codespaces. |

---

### Core Engineering & Security Focus

#### 1. White-Box Auditing & Reliability Engineering
- **Invariant & State-Machine Analysis (`Python`, `TypeScript`, `Go`):** Tracing file-system I/O, backup deletion guards, serialization layers, routing engines, and error-handling paths to eliminate data-loss and edge-case bugs.
- **Strict Verification & Regression Testing:** Delivering minimal reproductions, strict static typing (`mypy --strict`), lint-clean patches (`ruff`, `go vet`), and tests that fail before the fix and pass after.
- **Security Detection & Automation:** Authoring high-signal Nuclei templates and structured security orchestration pipelines with low false-positive rates.

#### 2. Web, API & Protocol Security Research
- **Access Control & Trust Boundaries:** Auditing IDOR/BOLA, multi-tenant isolation, token/claim validation, and WebAuthn/OAuth/OIDC session workflows.
- **Proxy Routing & Parser Differentials:** Analyzing HTTP reverse proxies and edge routers for host/path normalization mismatches, TLS vs. non-TLS routing parity gaps, and header parsing issues.
- **Concurrency & Boundary Validation:** Probing TOCTOU windows, parallel state mutations, timeout bounds, and resource contention with targeted harnesses.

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
| **Languages** | `Python`, `TypeScript`, `Go`, `Bash`, `SQL` |
| **Testing & Quality** | `pytest`, `mypy --strict`, `ruff`, `go test -race`, `go vet`, GitHub Actions CI |
| **Security & AppSec** | White-box Source Review, Nuclei Templates, Access Control & Auth Auditing, WebAuthn/OIDC, Burp Suite |
| **Systems & Infra** | HTTP/1.1 & HTTP/2, TLS / ACME, Reverse Proxies, Linux Networking, Docker, Devcontainers |

---

### Contribution Dashboard

<p align="center">
  <a href="https://github.com/buurosaaqi-dev">
    <img height="165" src="https://github-readme-stats.vercel.app/api?username=buurosaaqi-dev&show_icons=true&hide_border=true&rank_icon=github&theme=transparent" alt="GitHub statistics" />
  </a>
  <a href="https://github.com/buurosaaqi-dev">
    <img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=buurosaaqi-dev&layout=compact&hide_border=true&theme=transparent" alt="Top languages" />
  </a>
</p>

#### Engineering Standards

`Regression tests first` · `Strict type & lint hygiene` · `Signed commits` · `Maintainer-grade PRs`

---

<p align="center">
  <sub>📍 Somaliland &nbsp;·&nbsp; <b>Updyrahmaan Omer Hussein</b> (<b>0xVektor</b>) &nbsp;·&nbsp; <a href="https://github.com/buurosaaqi-dev">@buurosaaqi-dev</a></sub>
</p>
