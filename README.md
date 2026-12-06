# Gouvra

**The open-source, self-hosted control room to build, run and supervise AI agents, with honest costs and local models.**

[![CI](https://img.shields.io/github/actions/workflow/status/octavebahoun/gouvra/ci.yml?branch=main&label=CI)](https://github.com/octavebahoun/gouvra/actions)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-0.1.0-green.svg)](CHANGELOG.md)

## 🚀 Try the live demo

| | |
|---|---|
| **Open** | **https://gouvra.excellenceteam.site** |
| **E-mail** | `gouvra@send.excellenceteam.site` |
| **Password** | `gouvra-demo` |

One account shared by every visitor, with real agents, runs (including a failed one to diagnose), an evaluation, a workflow and automations. Sign-up is closed, real model calls are capped at about $1 a day, and everything is reset every night at 04:00 UTC.

![Gouvra — a real agent run followed live, in dark mode: each model call and tool call appears as it happens, with its tokens and cost](docs/images/execution-live.gif)

---

## 🎯 Who is it for?

Gouvra is built for:

- **Teams building AI agents** who want full observability (traces, costs, errors) without sending data to a third-party SaaS.
- **EU/France companies** needing data sovereignty — your data, your infrastructure, your control.
- **Cost-conscious projects** that want to mix commercial APIs with local models (Ollama, vLLM, LM Studio) and see real, honest costs — never invented numbers.
- **Agencies** installing and running Gouvra for clients who need a white-label agent platform.

---

## 🔍 How it compares

Gouvra combines features typically split across multiple tools:

| Feature | Gouvra | Langfuse | LangSmith | Dify |
|---------|--------|----------|-----------|------|
| **Agent builder** | ✅ Versioned agents + tools | ❌ | ❌ | ✅ |
| **Execution traces** | ✅ Live + post-mortem | ✅ | ✅ | ✅ |
| **Evaluations** | ✅ Suites + LLM judges | ✅ | ✅ | ❌ |
| **Visual workflows** | ✅ Graph editor + live runs | ❌ | ❌ | ✅ |
| **Self-hosted** | ✅ One command | ✅ | ✅ (limited) | ✅ |
| **French UI** | ✅ EN + FR | ❌ | ❌ | ❌ |
| **Local models** | ✅ Ollama, vLLM, etc. | ✅ | ✅ | ✅ |
| **Honest costs** | ✅ Provider-reported or published prices | ⚠️ Estimated | ⚠️ Estimated | ❌ |

**In short:** Gouvra is the only open-source control room that bundles agent building, traces, evals, workflows, automations, and a French interface — all self-hosted, with honest cost tracking.

---

## ✨ Features

### Agents with versions

Build agents with instructions, model, parameters, tools and limits. Every change creates a new version you can restore. Readiness checks prevent incomplete agents from running.

<p align="center">
  <img src="docs/images/agents.png" width="80%" alt="Agent builder with versioning" />
</p>

### Model providers

Connect DeepSeek (official API), Anthropic, any OpenAI-compatible API — hosted or [on your own network](docs/operations.md#a-model-on-your-own-network-ollama-lm-studio-vllm) (Ollama, LM Studio, vLLM) — plus an offline scripted model for demos and tests. Keys are encrypted at rest and never shown again.

### Safe tools

Built-in tools (calculator, clock, dates, JSON, text, HTTP to allow-listed hosts), custom HTTP tools with strict JSON Schemas and server-side credentials, and code tools (Python, JavaScript) that run in throwaway containers without network access. Test every tool in a console and review its call history.

### Live executions

Asynchronous runs with limits (turns, tool calls, tokens, cost, time). Watch the trace build itself in real time. Cancel, retry, or export to JSON. When a run fails, Gouvra explains why in plain language.

<p align="center">
  <img src="docs/images/execution-live-dark.png" width="49%" alt="Live execution trace, dark mode" />
  <img src="docs/images/execution-failed.png" width="49%" alt="Failed execution with diagnosis" />
</p>

### Honest costs

Costs are reported by the provider, estimated from published prices, or marked unavailable — **never an invented number**. Track usage by period, agent and model.

<p align="center">
  <img src="docs/images/overview.png" width="49%" alt="Overview with live metrics" />
  <img src="docs/images/usage-dark.png" width="49%" alt="Usage with cost provenance, dark mode" />
</p>

### Workflows

Chain agents, tools, conditions and transforms in a visual editor. Test the draft, publish versions, and watch each run move through the graph live.

<p align="center">
  <img src="docs/images/workflow-run.png" width="80%" alt="A workflow run drawn on its graph: the urgent branch taken" />
</p>

### Automations

Schedules (cron, with time zones) and signed, idempotent webhooks (GitHub's format too) start agents or workflows. Every delivery is recorded with its outcome.

### Connectors

Slack, Discord, GitHub and signed outgoing webhooks become tools for your agents. Credentials are sealed. A registry shows every model and tool, its price and who uses it.

### Evaluations

Create suites of test cases. Grade them by exact match, keywords, regex, JSON Schema or an LLM judge. Run evaluations on any agent version or variant, then compare two runs case by case.

<p align="center">
  <img src="docs/images/evaluation-compare-dark.png" width="80%" alt="Two evaluation runs compared case by case, dark mode" />
</p>

### Teams

Workspaces with roles (owner, admin, member, viewer), invitations, service keys, and an audit log. Isolation between workspaces is tested on every route.

### Ready to run as a service

Plans with monthly quotas, Stripe Checkout and billing portal (test mode included), budgets with alerts and a hard stop, data retention, exports without secrets, and an instance administration console. Billing is **off by default** when self-hosting.

### Yours

Self-hosted with one command. Apache-2.0 license. Documented REST API. English and French interface. Light and dark themes. Accessible (WCAG 2.2 AA) and responsive — works on mobile too.

<p align="center">
  <img src="docs/images/mobile-execution.png" width="40%" alt="Execution trace on mobile" />
</p>

---

## 🚀 Quick start (under 5 minutes)

**Requirements:** Docker with Compose v2.

```bash
git clone https://github.com/octavebahoun/gouvra && cd gouvra
scripts/gen-secrets          # generates every internal secret into .env
docker compose up -d         # first build takes a few minutes
```

On **your own install** (not the live demo above), open **http://localhost:8080** and sign in with the local demo account:
- Email: `demo@gouvra.dev`
- Password: `DEMO_PASSWORD` from your `.env` (written by `scripts/gen-secrets`)

The workspace is labelled *Demo*. Or create your own account — confirmation e-mails land in Mailpit at **http://localhost:8025**.

To use a real model, add a provider in *Providers* (e.g. a DeepSeek key) — or put `DEEPSEEK_API_KEY` in `.env` before the first start to get two real runs in the demo.

| Service | URL |
|---------|-----|
| Interface | http://localhost:8080 |
| API reference | http://localhost:8080/api/docs |
| E-mails (Mailpit) | http://localhost:8025 |

---

## 🏭 Production deployment

[`docker-compose.prod.yml`](docker-compose.prod.yml) adds automatic HTTPS (Caddy), keeps the database and queue off any public network, and runs the worker separately:

```bash
scripts/gen-secrets   # then set DOMAIN, ACME_EMAIL, APP_URL and an e-mail provider in .env
docker compose -f docker-compose.prod.yml up -d --build
```

Configuration, backups and restores, secret rotation and upgrades are described in [`docs/operations.md`](docs/operations.md).

---

## 🏗️ Architecture

Gouvra is built with:

- **Backend:** FastAPI (Python 3.13) + PostgreSQL 17 + Valkey (Redis fork) + Celery
- **Frontend:** React 19 + Vite + TanStack Query + Tailwind CSS + Radix UI
- **Sandbox:** Isolated Docker containers for code tool execution (Python, JavaScript)
- **Deployment:** Docker Compose + Caddy for HTTPS

**Key components:**

- **API** (`api/`): REST API with OpenAPI docs, encrypted secrets, workspace isolation, and SSE for live traces.
- **Web** (`web/`): Responsive UI in English and French, light/dark themes, accessible (WCAG 2.2 AA).
- **Worker** (`worker/`): Celery workers for async agent executions, automations, and scheduled tasks.
- **Sandbox** (`sandbox/`): Restricted runtime for code tools (no network, read-only, unprivileged).

See [`docs/architecture.md`](docs/architecture.md) for request and execution lifecycles, and the security model.

---

## ⚠️ Known limitations

- **Single instance:** No horizontal scaling yet (PostgreSQL + Valkey + worker on one host).
- **No SSO:** Only email/password, GitHub, and Google sign-in. No SAML/OIDC (yet).
- **Stripe billing:** USD only. Incomplete price catalogs for some model providers.
- **No multi-tenant isolation at DB level:** Workspaces are isolated by application-layer checks (tested per route).

See [CHANGELOG.md](CHANGELOG.md) and [`RELEASE_NOTES.md`](RELEASE_NOTES.md) for more.

---

## 🗺️ Roadmap

Planned for future releases:

- Horizontal scaling (worker pool, Redis Cluster)
- SSO (SAML, OIDC)
- More model providers (Mistral, Cohere, AWS Bedrock)
- Richer workflow nodes (loops, parallel branches)
- Multi-language support beyond EN/FR (ES, DE, etc.)
- Mobile app (React Native)

See [GitHub issues](https://github.com/octavebahoun/gouvra/issues) for details.

---

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for conventions and the definition of done.

**Development setup:**

```bash
# Services (Postgres, Valkey, Mailpit)
scripts/gen-secrets && docker compose up -d postgres valkey mailpit

# API (Python 3.13, uv)
cd api && uv sync && uv run pytest

# Interface (Node 24, pnpm)
cd web && pnpm install && pnpm dev     # http://localhost:5173, proxies /api to :8000

# Everything the CI runs
scripts/ci-local
```

---

## 📄 License

[Apache-2.0](LICENSE).

---

## 📚 Documentation

- [Architecture](docs/architecture.md) — components, lifecycles, security
- [Operations](docs/operations.md) — config, backups, rotation, upgrades
- [Automations](docs/automations.md) — schedules, webhooks, connectors
- [API reference](docs/api/openapi.json) — OpenAPI 3.1, also at `/api/docs`
- [Security policy](SECURITY.md) · [Changelog](CHANGELOG.md)

---

## 🇫🇷 En français

**Gouvra** est la *control room* open-source et auto-hébergée pour construire, exécuter et superviser des agents IA, avec des coûts honnêtes et des modèles locaux.

### 🚀 Essayer la démo en ligne

| | |
|---|---|
| **Adresse** | **https://gouvra.excellenceteam.site** |
| **E-mail** | `gouvra@send.excellenceteam.site` |
| **Mot de passe** | `gouvra-demo` |

Un seul compte partagé par tous les visiteurs. Les inscriptions sont fermées, les appels aux vrais modèles sont plafonnés à environ 1 $ par jour, et tout est remis à zéro chaque nuit à 4 h UTC.

**Pourquoi Gouvra ?**

- **Souveraineté des données :** tout chez vous, rien dans un SaaS tiers.
- **Coûts transparents :** chiffres réels (fournisseur ou prix publié), jamais inventés.
- **Modèles locaux :** utilisez Ollama, vLLM, LM Studio sans quitter votre réseau.
- **Interface française :** toute l'UI en français (et en anglais).

**Démarrage rapide :**

```bash
git clone https://github.com/octavebahoun/gouvra && cd gouvra
scripts/gen-secrets
docker compose up -d
```

Sur **votre propre installation** (pas la démo en ligne), ouvrez **http://localhost:8080** et connectez-vous avec `demo@gouvra.dev` ; le mot de passe est `DEMO_PASSWORD` dans votre `.env`, écrit par `scripts/gen-secrets`.

**Licence :** Apache-2.0. **Documentation :** voir ci-dessus.

---

<p align="center">
  <img src="docs/images/landing.png" width="80%" alt="Gouvra landing page" />
</p>

---

**Made by [Octave Bahoun](https://github.com/octavebahoun) computer science student**
