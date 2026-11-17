<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/cover-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/cover-light.svg" />
  <img alt="0xVektor (@buurosaaqi-dev) — Bug Bounty Hunter, AppSec & Systems Researcher" src="./assets/cover-dark.svg" width="100%" />
</picture>

<br />

```text
vektor@lab:~$ whoami --verbose
handle   : 0xVektor (@buurosaaqi-dev)
origin   : Somaliland
focus    : Bug Bounty Hunting · Web/API Exploitation · Source Code Audit · Fuzzing
approach : Read the code, map every trust boundary, break the invariant, prove root cause
```

### About `0xVektor`

I'm **`0xVektor` (`@buurosaaqi-dev`)**, a **Computer Engineering** student and **Bug Bounty Hunter / Security Researcher** based in **Somaliland**, specializing in **Web & API exploitation** and **white-box source code auditing** across Go and Python ecosystems.

My hunting style goes beyond automated scanners: I trace how parsers, reverse proxies, authorization middleware, and concurrent state machines behave under adversarial input — turning subtle protocol mismatches, race windows, and boundary assumptions into deterministic PoCs and clean upstream fixes.

---

### Bug Hunting & Security Research Experience

#### 1. Web, API & Authorization Exploitation
- **Access Control & Trust Boundaries:** Hunting **IDOR / BOLA**, horizontal/vertical privilege escalation, multi-tenant isolation flaws, and token/claim validation bypasses across REST, GraphQL, and microservice gateways.
- **Proxy Routing & Parser Differentials:** Auditing HTTP reverse proxies and edge routers for host/path normalization mismatches, TLS vs. non-TLS routing parity gaps, special-rule bypasses, and header/request smuggling vectors.
- **Server-Side & Race Conditions:** Exploiting **SSRF** chains, backend-for-frontend trust mismatches, **TOCTOU** windows, and parallel state-mutation race conditions in payment, session, and account workflows.
- **Authentication & Session Security:** Testing OAuth/OIDC callback validation, JWT/signature edge cases, replay/nonce flaws, and weak password-reset or MFA state transitions.

#### 2. Source Code Auditing & Custom Fuzzing
- **White-Box Code Review (`Go` & `Python`):** Tracing attacker-controlled sources to sensitive sinks across routing engines, TLS/ACME handlers, file/path operations, serialization layers, and subprocess wrappers.
- **Fuzzing & Boundary Validation:** Building targeted fuzzing harnesses and payload generators in Python & Go to uncover parser panics, state desynchronization, resource contention, and unhandled edge cases.
- **Root-Cause PoC Engineering:** Isolating bugs down to the exact failing invariant with minimal, zero-noise reproduction scripts, regression unit tests, and production-ready remediation patches.
- **Offensive Tooling & Recon Automation:** Developing custom reconnaissance pipelines, diff-monitoring scripts, and parallel verification engines for continuous attack surface discovery.

---

### Research Methodology

```text
  [01] Attack Surface & Diff Mapping
        └─ Enumerate exposed endpoints, proxy rules, specs, and recent code changes
  [02] Protocol & Source Code Audit
        └─ Trace auth middleware, TLS/non-TLS parity, mutexes, and trust boundaries
  [03] Fuzzing & Concurrency Probing
        └─ Stress parsers, timeout bounds, and parallel state transitions (TOCTOU)
  [04] Minimal PoC & Root-Cause Fix
        └─ Deliver reproducible exploit chains, severity clarity, and regression tests
```

---

### Technical Arsenal

| Domain | Capabilities & Focus |
| --- | --- |
| **Vulnerability Classes** | Broken Access Control (IDOR/BOLA), SSRF, Auth/Session Bypass, Race Conditions, HTTP Request Smuggling, Path Traversal, Proxy/ACL Parity Bugs |
| **Auditing & Fuzzing** | White-box Source Review (`Go`, `Python`), Sink-to-Source Taint Tracing, Custom Fuzz Harnesses, Concurrency & Listener Contention Testing |
| **Languages & Tooling** | `Go`, `Python`, `Bash`, `SQL` · Burp Suite / HTTP Proxy Inspection, `go test -race`, `go vet`, Static Analysis, Custom Automation Scripts |
| **Systems & Protocols** | HTTP/1.1, HTTP/2, TLS / ACME (`HTTP-01`, `DNS-01`), Reverse Proxy Internals, Linux Networking, Docker, GitHub Actions CI |

---

### Open-Source & Public Engineering Proof

Rather than just claiming security expertise on paper, my public code demonstrates root-cause analysis inside real networking and security-sensitive systems:

- **[`tobychui/zoraxy#1373`](https://github.com/tobychui/zoraxy/pull/1373)** — Identified and fixed a security/routing parity flaw where special proxy rules bypassed enforcement in plain HTTP (`handleNonTLSRequest`) inside the Go reverse proxy engine.
- **[`buurosaaqi-dev/zoraxy` (`fix/acme-http01-port-contention`)](https://github.com/buurosaaqi-dev/zoraxy/tree/fix/acme-http01-port-contention)** — Audited ACME TLS issuance lifecycles in Go and engineered a shared HTTP-01 challenge listener, bounded `ObtainCertContext` timeouts, and proxy-readiness gating with full concurrency unit tests.
- **[`buurosaaqi-dev/kaggle-sync`](https://github.com/buurosaaqi-dev/kaggle-sync)** — Automated sync infrastructure bridging remote GPU compute sessions with GitHub workflows.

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

#### Recent upstream contributions

- [`bndr/pipreqs#563`](https://github.com/bndr/pipreqs/pull/563) — Modernized local package detection and non-UTF-8 handling; added regression coverage.
- [`projectdiscovery/nuclei-templates#17896`](https://github.com/projectdiscovery/nuclei-templates/pull/17896) — Prevented intrusive PHP2Shell probes against patched PHP versions.
- [`florimondmanca/djangorestframework-api-key#276`](https://github.com/florimondmanca/djangorestframework-api-key/pull/276) — Added per-request API-key validation caching with tests.
- [`andreyfedoseev/django-static-precompiler#179`](https://github.com/andreyfedoseev/django-static-precompiler/pull/179) — Added TypeScript compiler support and test coverage.

#### Current engineering goals

`More upstream fixes` · `Reproducible security research` · `Regression tests first` · `Maintainer-quality documentation`

---

<p align="center">
  <sub>📍 Somaliland &nbsp;·&nbsp; Alias: <b>0xVektor</b> &nbsp;·&nbsp; <a href="https://github.com/buurosaaqi-dev">@buurosaaqi-dev</a></sub>
</p>
