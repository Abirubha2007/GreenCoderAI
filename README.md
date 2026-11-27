# Green Coder AI

<div align="center">

**Write. Run. Optimize. Evolve.**

*Sustainable software engineering and AI-assisted code refactoring platform designed to eliminate inefficient computation, enforce empirical verification, and guarantee behavioral parity with Proof-Carrying Optimization.*

[![React 19](https://img.shields.io/badge/Frontend-React%2019%20%2B%20TypeScript-61DAFB?logo=react&logoColor=black)](client/)
[![FastAPI](https://img.shields.io/badge/Backend-FastAPI%20%2B%20Python%203.11+-009688?logo=fastapi&logoColor=white)](server/)
[![Groq LPU](https://img.shields.io/badge/AI%20Inference-Groq%20LPU%20(Llama--3.3--70B)-F55036?logo=groq&logoColor=white)](https://groq.com)
[![OnlineCompiler Sandbox](https://img.shields.io/badge/Execution-OnlineCompiler.io%20Sandbox-10B981)](https://api.onlinecompiler.io)
[![Tests Passing](https://img.shields.io/badge/Tests-76%20Passed%20(33%20Client%20%2B%2043%20Server)-brightgreen)](server/tests)
![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[Features](#key-features) • [Architecture](#system-architecture) • [API Endpoints](#api-endpoints) • [Quick Start](#quick-start) • [Verification & PCO](#proof-carrying-optimization-pco) • [Academic Docs](#academic-documentation) • [Testing](#running-tests)

</div>

---

## Overview

Software bloat and inefficient algorithms consume unnecessary compute cycles and energy across modern infrastructure. While LLMs can suggest code optimizations, unverified refactoring frequently introduces subtle regressions, altered edge-case behavior, or unsubstantiated performance claims.

**Green Coder AI** (`RecodeX`) bridges generative AI with empirical software engineering:
1. **Analyzes code deterministically** using Python AST inspection and C pattern matching to detect nested loops, repeated calls in loops, string concatenation anti-patterns, and estimated Big-O time/space complexity.
2. **Generates targeted optimizations** via Groq LPU inference (`llama-3.3-70b-versatile` with configured fallback models).
3. **Executes code safely** in an isolated remote sandbox across 8 languages without running untrusted code in the host Python process.
4. **Verifies behavioral equivalence** with side-by-side differential testing (*Green Diff*) across identical test inputs.
5. **Calculates an explainable Green Score (0–100)** from algorithmic efficiency (35%), memory efficiency (25%), runtime performance (25%), and static code quality (15%).
6. **Produces Proof-Carrying Optimization (PCO) Evidence Bundles** — structured JSON reports with SHA-256 source/output digests, secret redaction, and self-contained downloadable HTML audit certificates.

---

## Key Features

| Feature | Description | Status |
|---|---|:---:|
| **Monaco Editor Playground** | Interactive editor with multi-language syntax highlighting, sample algorithms per language, `stdin` input, live execution telemetry, and inline analysis/AI sidebars. | ✅ Ready |
| **Multi-Language Sandbox** | Remote execution via OnlineCompiler.io across Python 3.14, C (GCC 15), C++ (G++ 15), JavaScript (Node.js 24), TypeScript (Deno 2), Java (OpenJDK 25), Go 1.26, and Rust 1.93. | ✅ Ready |
| **Deterministic AST & Complexity Analysis** | Python `ast.NodeVisitor` and C pattern detectors scanning for nested loops (`PY001`), repeated calls/string concatenation in loops, plus conservative Big-O time & auxiliary space estimation. | ✅ Ready |
| **Groq LPU AI Assistant** | Fast code explanations, error diagnostics, complexity explanations, diff rationales, edge-case suggestions, and structured JSON code optimizations. | ✅ Ready |
| **Green Diff Verifier** | Dual-pane Monaco `DiffEditor` comparing original vs. candidate code side-by-side with differential execution across up to 5 test inputs and verdict classification. | ✅ Ready |
| **Explainable Green Score** | Transparent 0–100 composite score weighting Algorithmic Efficiency (35%), Memory Efficiency (25%), Runtime Performance (25%), and Static Code Quality (15%) without fabricating missing metrics. | ✅ Ready |
| **Proof-Carrying Optimization (PCO)** | SHA-256 source/output fingerprints, execution parity verification, automated credential redaction, and exportable standalone HTML audit certificates. | ✅ Ready |
| **Empirical Benchmarking** | Multi-input, multi-repetition execution runner (up to 30 total runs per request) with averaged latency/memory charts. | ✅ Ready |
| **Academic Deliverables** | Complete 25-slide presentation deck (`Green_Coder_AI_Final_Presentation.pptx`) and LaTeX/DOCX academic project reports. | ✅ Included |

---

## System Architecture

```mermaid
flowchart TD
    subgraph Client["Frontend Client (React 19 + TypeScript + Vite)"]
        UI[Landing & Monaco Playground]
        AnalysisUI[Static Analysis & Green Score]
        DiffUI[Green Diff Verifier]
        PCOUI[Proof Report & HTML Certificate]
        BenchUI[Benchmarking Charts]
    end

    subgraph API["FastAPI Application Server (Python 3.11+)"]
        Router["REST API (/api/v1/*)"]
        ASTService[AST Analyzer & Complexity Estimator]
        ScoreService[Explainable Green Score Engine]
        BenchService[Benchmark & Compare Engine]
        PCOService[PCO Proof & Redaction Service]
    end

    subgraph External["External Cloud Infrastructure"]
        Groq["Groq LPU Cloud (llama-3.3-70b-versatile)"]
        Sandbox["OnlineCompiler.io Sandbox"]
    end

    UI -->|Code & Language| Router
    Router --> ASTService
    Router -->|Execution & Compare Runs| Sandbox
    Router -->|Explain & Optimize Prompts| Groq
    Groq -->|Structured Refactoring| Router
    Router --> ScoreService
    Router --> BenchService
    BenchService --> PCOService
    PCOService -->|SHA-256 Proof & HTML Export| PCOUI
    Router -->|Diff & Parity Results| DiffUI
    Sandbox -->|Runtime & Memory Telemetry| BenchUI
    ASTService -->|Findings & Big-O| AnalysisUI
```

---

## Repository Structure

```
RecodeX/
├── client/                               # React 19 + TypeScript + Vite frontend
│   ├── src/
│   │   ├── components/
│   │   │   ├── ai-assistant/             # AI explanation & optimization panel
│   │   │   ├── analysis/                 # Static analysis sidebar
│   │   │   └── layout/                   # AppShell, navigation, brand logos
│   │   ├── pages/                        # Landing, Playground, Analysis, Green Diff, Proof Report, Benchmark, Settings
│   │   ├── services/                     # API client (api.ts) & proof report store
│   │   ├── types/api.ts                  # TypeScript API schemas
│   │   └── test/                         # Vitest suite (33 unit & component tests)
│   ├── public/                           # SVG logos, icons, and favicons
│   ├── package.json                      # Frontend dependencies and scripts
│   └── vite.config.ts                    # Vite bundler configuration & /api proxy
├── server/                               # FastAPI Python backend
│   ├── app/
│   │   ├── api/routes/                   # REST routes: health, languages, execute, analyze, ai, compare, benchmark, green_score
│   │   ├── core/config.py                # Pydantic v2 settings and environment validation
│   │   ├── schemas/__init__.py           # Pydantic request/response contracts
│   │   └── services/                     # analysis, benchmark, complexity, execution, green_score, groq, optimization, proof
│   ├── tests/                            # Pytest suite (43 unit & integration tests)
│   ├── Dockerfile                        # Backend-only container image
│   └── requirements.txt                  # Python dependencies
├── docs/
│   ├── green-coder-ai-presentation/      # 25-slide presentation (.pptx), build_deck.py, summary & assets
│   └── project-report/                   # Academic project report LaTeX sources, main.pdf, and figures
├── Batch 21 Project Report.docx          # Academic project report document
├── .env.example                          # Environment variable template
├── Dockerfile                            # Multi-stage production Docker build (client + server)
├── render.yaml                           # Render Blueprint (API web service + static client)
└── requirements.txt                      # Root Python dependencies for Docker builds
```

---

## API Endpoints

All backend endpoints are mounted under `/api/v1`:

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/v1/health` | Service health status, version, environment, and configured feature flags (`execution`, `ai`). |
| `GET` | `/api/v1/languages` | Lists the 8 supported languages, versions, and OnlineCompiler compiler IDs. |
| `POST` | `/api/v1/execute` | Executes source code with optional `stdin` in the remote OnlineCompiler.io sandbox. |
| `POST` | `/api/v1/analyze` | Runs deterministic static analysis and time/space complexity estimation. |
| `POST` | `/api/v1/ai/explain` | Explains code, errors, complexity, diffs, or edge cases via Groq LPU. |
| `POST` | `/api/v1/ai/optimize` | Generates a structured optimization proposal with rationale and suggested tests. |
| `POST` | `/api/v1/compare` | Runs differential execution between original and candidate code (up to 5 test inputs) and returns a `ProofReport`. |
| `POST` | `/api/v1/compare/report` | Generates and returns the structured JSON `ProofReport`. |
| `POST` | `/api/v1/compare/report/html` | Exports a self-contained HTML Proof-Carrying Optimization audit certificate. |
| `POST` | `/api/v1/benchmark` | Benchmarks execution across multiple inputs and repetitions (max 30 total runs). |
| `POST` | `/api/v1/green-score` | Computes the explainable 0–100 Green Score from analysis and execution metrics. |

---

## Quick Start

### Prerequisites
- **Node.js**: v20.x or higher
- **Python**: v3.11 or higher (Python 3.11–3.14 supported; verified on Python 3.14.3)

### 1. Clone & Configure Environment

```bash
git clone https://github.com/Abirubha2007/RecodeX.git
cd RecodeX
cp .env.example .env
```

Edit `.env` with your API keys:
```env
# Server
PORT=8000
APP_ENV=development
APP_DEBUG=true

# AI Optimization (Free tier available at console.groq.com)
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.3-70b-versatile

# Sandboxed Code Execution (Free tier at api.onlinecompiler.io)
EXECUTION_PROVIDER=onlinecompiler
ONLINECOMPILER_BASE_URL=https://api.onlinecompiler.io
ONLINECOMPILER_API_KEY=your_onlinecompiler_api_key_here
```

*(Note: The application starts cleanly without external API keys; missing keys return clear configuration status messages rather than crashing.)*

### 2. Start the Backend Server

```bash
cd server
python -m venv .venv

# On Linux / macOS:
source .venv/bin/activate
# On Windows (PowerShell):
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
- Backend API: **http://localhost:8000**
- Interactive OpenAPI docs (when `APP_DEBUG=true`): **http://localhost:8000/docs**

### 3. Start the Frontend Client

In a separate terminal:
```bash
cd client
npm install --legacy-peer-deps
npm run dev
```
- Frontend app: **http://localhost:5173** *(Vite dev server proxies `/api` requests to `http://localhost:8000`)*

---

## Environment Variables

| Variable | Required | Default | Description |
|---|---|---|---|
| `PORT` | Optional | `8000` | Port for the FastAPI application server. |
| `APP_ENV` | Optional | `development` | Application environment (`development`, `production`, etc.). |
| `APP_DEBUG` | Optional | `True` | Enables `/docs`, `/redoc`, and uvicorn auto-reload in local dev. |
| `GROQ_API_KEY` | Optional | `None` | Groq Cloud API key for AI explanations and refactoring. |
| `GROQ_MODEL` | Optional | `llama-3.3-70b-versatile` | Primary Groq LLM model identifier. |
| `CORS_ORIGINS` | Optional | `["http://localhost:5173"]` | JSON array or comma-separated list of allowed frontend origins. |
| `EXECUTION_PROVIDER` | Optional | `onlinecompiler` | Remote execution provider identifier. |
| `ONLINECOMPILER_BASE_URL` | Optional | `https://api.onlinecompiler.io` | OnlineCompiler.io REST API base URL. |
| `ONLINECOMPILER_API_KEY` | Optional | `None` | OnlineCompiler.io API key for remote sandbox execution. |
| `DATABASE_URL` | Optional | `None` | Optional database URL (leave empty for stateless MVP mode). |
| `EXECUTION_TIMEOUT_SECONDS` | Optional | `5` | Sandbox execution timeout in seconds (clamped 1–30s). |
| `MAX_CODE_SIZE_KB` | Optional | `100` | Maximum source code payload size in KB. |
| `MAX_OUTPUT_SIZE_KB` | Optional | `256` | Maximum output size configuration in KB. |

---

## Proof-Carrying Optimization (PCO)

Traditional AI refactoring tools ask developers to trust generated code blindly. Green Coder AI enforces **Proof-Carrying Optimization (PCO)** via `compare_versions` and `proof_service.py`:

1. **Cryptographic Fingerprinting**: Computes SHA-256 digests of the original source, candidate source, test inputs, and execution outputs.
2. **Deterministic Parity Verification**: Executes original and candidate code against identical test vectors in the remote sandbox, separating correctness parity from performance gains/regressions.
3. **Secret Sanitization**: Automatically redacts API keys, credentials, and `DATABASE_URL` values before persisting or exporting reports.
4. **Standalone Audit Certificate**: Exports an offline, self-contained HTML certificate alongside the structured `ProofReport` JSON evidence bundle.

---

## Academic Documentation

The repository includes academic documentation and presentation materials:

- **25-Slide Presentation Deck**: [`docs/green-coder-ai-presentation/Green_Coder_AI_Final_Presentation.pptx`](docs/green-coder-ai-presentation/Green_Coder_AI_Final_Presentation.pptx)
- **Deck Generator & Summary**: [`docs/green-coder-ai-presentation/build_deck.py`](docs/green-coder-ai-presentation/build_deck.py) and [`presentation_summary.md`](docs/green-coder-ai-presentation/presentation_summary.md)
- **LaTeX Academic Project Report**: [`docs/project-report/main.tex`](docs/project-report/main.tex) and compiled [`main.pdf`](docs/project-report/main.pdf)
- **Word Project Report**: [`Batch 21 Project Report.docx`](Batch%2021%20Project%20Report.docx)

To regenerate the presentation deck:
```bash
cd docs/green-coder-ai-presentation
python -m pip install python-pptx Pillow
python build_deck.py
```

---

## Running Tests

### Backend Tests (Pytest)
```bash
cd server
pytest tests/ -v
```
- **Suite**: 43 tests across `test_api.py`, `test_config.py`, `test_execution.py`, and `test_proof_report.py`.

### Frontend Tests (Vitest)
```bash
cd client
npm test
```
- **Suite**: 33 tests in `src/test/app.test.tsx` covering pages, routing, proof report store, and UI interactions.

### Frontend Production Build Verification
```bash
cd client
npm run build
```
- Runs TypeScript compilation (`tsc -b`) and Vite production bundling (`vite build`).

---

## Security & Sandboxing Architecture

- **Zero In-Process Execution**: Untrusted code is never executed inside the FastAPI host process; all execution is delegated to OnlineCompiler.io.
- **Strict Resource Clamps**: Enforces configurable execution timeouts (`EXECUTION_TIMEOUT_SECONDS=5`), source code size limits (`MAX_CODE_SIZE_KB=100`), output size limits (`MAX_OUTPUT_SIZE_KB=256`), and `stdin` size limits (`64 KB`).
- **Server-Side Credential Isolation**: `GROQ_API_KEY` and `ONLINECOMPILER_API_KEY` stay strictly on the backend and are never exposed to the client or health endpoints.
- **Prompt Injection Defense & Secret Redaction**: AI prompts treat submitted code and error output strictly as data, and proof reports scrub credentials via `redact_string`.

---

## Deployment

### Render Blueprint (Automated)
This repository includes a [`render.yaml`](render.yaml) blueprint for deploying both the FastAPI backend (`green-coder-ai-api`) and static React frontend (`green-coder-ai-client`) on [Render](https://render.com):
1. Connect this repository to Render as a **Blueprint Instance**.
2. Set `GROQ_API_KEY` and `ONLINECOMPILER_API_KEY` in the Render dashboard.
3. Render automatically builds and deploys the API and static site.

### Multi-Stage Docker Build
```bash
docker build -t green-coder-ai .
docker run -p 8000:8000 \
  -e GROQ_API_KEY=your_key \
  -e ONLINECOMPILER_API_KEY=your_key \
  green-coder-ai
```

---

## License

MIT License
