<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/cover-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/cover-light.svg" />
  <img alt="Updyrahmaan Omer Hussein — Systems, Networking & Security Engineering" src="./assets/cover-dark.svg" width="100%" />
</picture>

<br />

### About

I'm **Updyrahmaan Omer Hussein**, a **Computer Engineering** student based in **Somaliland**, building and auditing **networking software, backend systems, and security-critical infrastructure** in **Go** and **Python**.

- **Systems & Networking:** HTTP reverse proxies, ACME/TLS certificate automation, concurrent listener lifecycles, and Linux networking.
- **Security Engineering:** Root-cause vulnerability analysis, boundary validation, fuzzing workflows, and proof-of-concept verification.
- **Open Source:** Debugging concurrency races, protocol edge cases, and CI reliability in Go services.

---

### Core Focus

| Area | What I Work On |
| --- | --- |
| **Systems & Reverse Proxy** | Go HTTP/TLS routing, ACME HTTP-01 challenge orchestration, graceful shutdown & timeout bounds |
| **Security Research** | Static/dynamic code auditing, fuzzing harnesses, vulnerability triage & reproducible verification |
| **Tooling & Automation** | Python CLI/automation pipelines, Linux environments, GitHub Actions CI (`go vet`, unit/race tests) |

---

### Open-Source & Public Work

- **[`tobychui/zoraxy#1373`](https://github.com/tobychui/zoraxy/pull/1373)** — Fixed special routing rules bypass in plain HTTP (`handleNonTLSRequest`) inside the dynamic reverse proxy (`Go`).
- **[`buurosaaqi-dev/zoraxy` (`fix/acme-http01-port-contention`)](https://github.com/buurosaaqi-dev/zoraxy/tree/fix/acme-http01-port-contention)** — Shared ACME HTTP-01 challenge listener, bounded `ObtainCertContext` timeouts, and proxy-readiness gating for startup auto-renewal (`v3.3.6`).
- **[`buurosaaqi-dev/kaggle-sync`](https://github.com/buurosaaqi-dev/kaggle-sync)** — Automated workspace synchronization utilities connecting remote compute notebooks with GitHub.

---

### Technical Stack

- **Languages:** `Go` · `Python` · `Bash` · `SQL`
- **Networking & Security:** `HTTP/1.1 & HTTP/2` · `TLS / ACME` · `Reverse Proxy Architecture` · `Fuzzing & Static Analysis`
- **Infrastructure:** `Linux` · `Docker` · `Git` · `GitHub Actions`

---

<p align="center">
  <sub>📍 Somaliland &nbsp;·&nbsp; <a href="https://github.com/buurosaaqi-dev">@buurosaaqi-dev</a></sub>
</p>
