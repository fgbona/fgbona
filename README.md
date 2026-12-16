<div align="center">
  <img src="./assets/generated/galaxy-header.svg" width="850" alt="Galaxy Header"/>
</div>

<br/>

<div align="center">
  <img src="./assets/generated/stats-card.svg" width="850" alt="Mission Telemetry"/>
</div>

<br/>

<div align="center">
  <img src="./assets/generated/tech-stack.svg" width="850" alt="Tech Stack"/>
</div>

<br/>

<div align="center">
  <img src="./assets/generated/projects-constellation.svg" width="850" alt="Featured Projects"/>
</div>

<br/>

<details>
<summary><strong>What I'm building</strong></summary>

<br/>

DevSecOps engineer who builds and operates infrastructure meant to run unattended — and the
platforms that run on top of it. Most of that product work lives in private repositories, so
here is what it actually does.

### Healthcare platforms

- **Clinical workflow** — computerized provider order entry and electronic medication
  administration, with pharmacy and surgical-implant dispensing that attributes cost at the
  moment of use.
- **Claim exchange (TISS)** — XML generation and submission to Brazilian health insurers,
  including the per-operator quirks that decide whether a batch is accepted or silently rejected.
- **Reference data pipelines** — ANS and TUSS catalogues refreshed on schedule, so coding never
  drifts out of date.
- **Riskentia** — ICU severity scoring (SAPS 3) with standardized mortality ratio reporting.
- **Elaboral** — occupational health: exams, compliance documents and workforce risk analytics.
- Role-based access control and audit trails throughout, with data handling built for LGPD.

### Financial & fiscal automation

- **Recurring billing** — subscription cycles, invoice lifecycle, dunning and reconciliation.
- **Electronic invoicing** — NFS-e Nacional issuance and cancellation against the national API.
- **Banking integration** — Banco Inter v3 over OAuth2 + mTLS: boleto issuance, full-account
  reconciliation and payment notifications that fire the moment money lands.
- **Shared integration packages** — a Python monorepo of reusable clients (invoicing, banking,
  payments, social) consumed by every platform instead of copy-pasted per project.

### Infrastructure I run

- **Hardened container standard** — multi-stage builds, digest-pinned bases, non-root, read-only
  root filesystems, dropped capabilities and resource limits, applied from day one rather than
  retrofitted.
- **Zero-downtime delivery** — health-gated rolling replicas behind Caddy, driven by pull-based
  CD that only ever deploys a commit with green CI.
- **Observability** — Prometheus, Grafana, node_exporter and cAdvisor, with alert thresholds
  tuned to real saturation instead of numbers that cry wolf.
- **Host security** — CSF/LFD, ModSecurity, malware scanning, automated abuse reporting and
  age-encrypted offsite backups.
- Kubernetes (RKE2), Proxmox, multi-cloud and high-performance on-prem.

### Applied AI

- LLM agents wired into day-to-day operations through MCP — diagnosis, review and toil removal.
- Prompt libraries treated as code: versioned, tested with promptfoo and gated in CI.

### Open source

| Project | What it is |
|---|---|
| [OpenSonicX](https://github.com/fgbona/OpenSonicX) | Editor for Sonicake pedals — web, desktop, USB MIDI and Bluetooth, with an MCP agent that builds your tone |
| [kubebeaver](https://github.com/fgbona/kubebeaver) | Kubernetes troubleshooting assistant: gathers cluster signals, returns root causes and kubectl fixes |
| [aegis-playbook](https://github.com/fgbona/aegis-playbook) | Versioned prompt library for operational AI, tested with promptfoo and gated in CI |
| [galaxy-profile](https://github.com/fgbona/galaxy-profile) | The generator behind this page — GitHub profiles rendered as a galaxy |
| [csf-post-docker](https://github.com/fgbona/csf-post-docker) | Keeps CSF firewall rules consistent across Docker containers |
| [meumetronomo.com.br](https://github.com/fgbona/meumetronomo.com.br) | Free online metronome |

</details>

<br/>

<div align="center">
  <a href="mailto:fernandobona@gmail.com">
    <img src="https://img.shields.io/badge/-Email-080c14?style=for-the-badge&logo=gmail&logoColor=00d4ff" alt="Email"/>
  </a>
  <a href="https://www.linkedin.com/in/fbona/">
    <img src="https://img.shields.io/badge/-LinkedIn-080c14?style=for-the-badge&logo=linkedin&logoColor=a78bfa" alt="LinkedIn"/>
  </a>
  <a href="https://appsec.com.br">
    <img src="https://img.shields.io/badge/-Website-080c14?style=for-the-badge&logo=firefox&logoColor=ffb020" alt="Website"/>
  </a>
  <a href="https://github.com/fgbona">
    <img src="https://img.shields.io/badge/-GitHub-080c14?style=for-the-badge&logo=github&logoColor=f1f5f9" alt="GitHub"/>
  </a>
</div>
