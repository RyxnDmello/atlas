# Atlas — Server Engineering Standards

Server-specific contract for FastAPI, canonical PostgreSQL state, authorized retrieval and backend lifecycle; applies to `server/**`.

- [Root AGENTS](../AGENTS.md) — inherited repository-wide policy.
- [Client AGENTS](../client/AGENTS.md) — browser/API consumer boundary.
- [RAG SKILL](../.agents/skills/rag/SKILL.md) — authoritative pipeline mechanics and trusted citations.
- Preserve verified Phase 2 behavior; report new implementation and verification only with evidence.

---

## 0. DOCUMENT ROLE & INSTRUCTION HIERARCHY

### Authority

Read the **numbered, linked files in order**. Then read the approved PLAN, current evidence and targeted source/tests.

- Server
  1. [Root AGENTS](../AGENTS.md)
  2. [Server AGENTS](AGENTS.md)
- Server + RAG
  1. [Root AGENTS](../AGENTS.md)
  2. [Server AGENTS](AGENTS.md)
  3. [RAG SKILL](../.agents/skills/rag/SKILL.md)
- Cross-Boundary
  1. [Root AGENTS](../AGENTS.md)
  2. [Server AGENTS](AGENTS.md)
  3. [Client AGENTS](../client/AGENTS.md)
  4. [RAG SKILL](../.agents/skills/rag/SKILL.md)
- Root instructions take precedence; this file specializes server domain/API/runtime contracts.
- The RAG skill—not this file—owns chunking, embeddings, Qdrant payload shapes, retrieval algorithms, grounding and citations.
- Read latest relevant **CONTEXT.md** evidence and **MANUAL.md** reproduction steps; avoid repo-wide scans.

### Instruction Inheritance

- Keep FastAPI authentication/authorization, owner scopes and canonical state server-side.
- Public route and DTO changes require an approved PLAN/AMENDMENT; browser behavior cannot define backend trust.
- Do not silently replace inherited `LOCKED` contracts with future planning assumptions.

---

## 1. PURPOSE & ENGINEERING OBJECTIVES

### Server Objective

Deliver secure canonical Drive services and a trusted RAG retrieval/generation pipeline, extending the verified single-file boundary into Folder and later Project Ask only through approved scope resolution.

**Backend Features:**

- **Canonical Drive — Verified**
  - PostgreSQL users, verifications, sessions, owned folders/files, metadata and `processing`/`ready`/`deleting` states.
  - Transient original upload bytes; Qdrant is a derived vector index.
- **File Ask — Verified Unified Citations**
  - Preserve `POST /files/{file_id}/ask`, request validation, exact authorized ready-file retrieval, fallback and native SSE.
  - PLAN_01 deliberately supersedes the historical five-field citation DTO and file-local source indexes with one unified eight-field DTO and request-local indexes.
- **Folder Ask — PHASE_03_PLAN_01**
  - `POST /folders/{folder_id}/ask`; include only immediate, owned, `ready` child files.
  - Reuse a server-authorized multi-file retrieval operation, unique request-local source markers and trusted file-attributed citations.
  - No folder depth or recursion; PLAN_01 was verified without a new PostgreSQL migration.
- **Projects — Later PHASE_03 PLANS**
  - Independent owner-scoped PostgreSQL Projects; reference canonical file/folder UUIDs, never source copies.
  - PLAN_02 stores explicit direct memberships and resolves current canonical metadata; PLAN_03 recursively expands current descendants and deduplicates the effective owner-authorized ready-file scope.
  - Database-enforced membership cleanup on final canonical deletion; removing a membership or deleting a Project preserves Drive sources. Persistence, CRUD and direct membership are `VERIFIED` under PLAN_02 Amendments 01–03 with their recorded dispositions. Project RAG and Projects UI remain pending; see [PLAN_02 CONTEXT](../prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02_CONTEXT.md).

**Deferred:** Entire-drive Ask, configurable folder depths, user-selected folder file subsets, sharing, original-file persistence, folder movement/deletion, new providers and unmeasured hybrid/reranking.

### Engineering Priorities

- PostgreSQL owns identity, scope, ownership and `ready` eligibility; Qdrant only ranks authorized source chunks.
- Filter permitted IDs **before vector ranking**; validate every returned chunk's canonical membership.
- Keep routers thin, domain orchestration in `pipeline/`, data models in `models/`, transport schemas in `schemas/` and reusable runtime in `core/`/`db/`.
- Preserve file ingestion/deletion compensation, explicit errors, streaming lifecycle and existing authentication/session behavior.
- Follow the RAG skill for detailed provider and provenance contracts; no new library or schema by default.
- Implement only explicitly approved AMENDMENTS and verification stages.

---

## 2. CURRENT STATE & DEVELOPMENT DESTINATION

This is a current-state snapshot. Dated implementation evidence belongs in PLAN **CONTEXT.md**.

### Status Vocabulary

Use exactly the root file's four statuses for PHASES, PLANS, AMENDMENTS and capabilities:

| Status        | Definition                                                       | Required Evidence                       |
| ------------- | ---------------------------------------------------------------- | --------------------------------------- |
| `PENDING`     | Planned or approved; implementation pending.                     | Approval/specification; no code claim.  |
| `BUILDING`    | Implementation underway; scope remains incomplete.               | Work in progress and open requirements. |
| `IMPLEMENTED` | Required code exists; full acceptance incomplete/failed/blocked. | Source evidence and remaining checks.   |
| `VERIFIED`    | Applicable acceptance passed and is recorded.                    | Executed tests/runtime evidence.        |

- Status is scope-specific; a verified PLAN does not verify the containing PHASE automatically.
- Historical CONTEXT/MANUAL retain original wording; do not reclassify known failures as passes.
- PLAN_02 Amendment 03 is `VERIFIED` at its recorded boundary; its last accepted deployment exposed 30 application operations. D-AM03.07/D-AM03.08 and the recorded acceptance dispositions apply; see [PLAN_02 CONTEXT](../prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02_CONTEXT.md). At that historical acceptance boundary, PLAN_02 and PHASE_03 remained `BUILDING`; current PLAN_02 closure is recorded under AM06.
- **PLAN_02 Amendment 04 — Runtime Standardization & Deployment Reliability (`VERIFIED`; retained deployment and final audit accepted):** exact local/Docker runtime, production graph/source parity and fresh applicable native/real-model checks passed. Final audit closure passed; see [PLAN_02 CONTEXT](../prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02_CONTEXT.md).
- **PLAN_02 Amendment 05 — Drive Lifecycle & Project Concurrency (`VERIFIED`; Path A acceptance complete):** all mandatory lifecycle, compensation, native concurrency, inherited regression, raw-evidence, exact cleanup, protected-state and deployment gates passed. Missing L04/L05 and R04 artifacts were captured and validated before fixture removal; prior failures remain historical. The narrow DNS representation exception retains its literal FAIL and unestablished cause. Original Atlas stopped state restored; PLAN_02/PHASE_03 remained `BUILDING` at that boundary; current integrated closure is under AM06. See [PLAN_02 CONTEXT](../prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02_CONTEXT.md).
- **PLAN_02 Amendment 06 — Integrated PLAN Acceptance & Closure (`VERIFIED`; Stage 02.7 final STOP):** all A01–A29 and independent PLAN AC-01–26 passed after final audit and post-writer seal verification. PLAN_02 `VERIFIED`; PHASE_03 `BUILDING`, PLAN_03/04 `PENDING`. Same Path A container/image/latest retained, original all-stopped service state restored, exact protected state and owned cleanup verified; host recovery/evidence preserved. Independent final seal verification passed; see the [completion receipt](../prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02_CONTEXT.md#amendment-06--final-seal-completion-receipt-and-documentation-reconciliation--2026-12-30). No Git or next-PLAN authority follows.

### Phase Roadmap

| PHASE                                   | Backend Boundary                                        | Status     |
| --------------------------------------- | ------------------------------------------------------- | ---------- |
| PHASE_01 — MVP Core RAG                 | Ingestion, exact-file retrieval, grounded SSE/citations | `VERIFIED` |
| PHASE_02 — Authenticated Personal Drive | PostgreSQL auth, Drive, ready-gated File Ask            | `VERIFIED` |
| PHASE_03 — Folder & Project RAG         | Scoped multi-file Folder Ask and live Project Ask       | `BUILDING` |

### Development Destination

- **Active direction:** PHASE_03 `BUILDING`; PLAN_01 and PLAN_02 `VERIFIED`. Project persistence, owner-scoped CRUD, direct membership and inherited lifecycle/concurrency are independently accepted through AM06; historical dispositions remain scoped to their runs.
- **PLAN_01 boundary:** File/Folder authorization, filtered retrieval, eight-field citations, shared grounding and native SSE are `VERIFIED`. The approved exact-input ceiling is 12,000 tokens. Evidence, generation qualifications and the Amendment 04 bridge exception: [PLAN_01 CONTEXT](../prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01_CONTEXT.md).
- **PLAN_01 server scope:** owner-checked direct ready-file resolver; bounded internal multi-file retrieval; unified File/Folder citations; `POST /folders/{folder_id}/ask` native SSE.
- **Remaining work:** PLAN_03 recursive Project RAG and PLAN_04 UI/PHASE acceptance remain `PENDING`. AM06 closes PLAN_02 with all26 criteria, original service-state restoration and verified final seal. STOP for owner review; no automatic implementation or execution authority.
- **Baseline:** PHASE_02 PLANs 01–04 are `VERIFIED`. File Ask remains verified with Amendment 03's unified citation/index representation; the historical five-field DTO is superseded. Amendment 04 canonical File chat runtime acceptance passed; Amendment 04 is VERIFIED with an accepted default-bridge preservation exception.
- **Git reference:** Inspect actual local Git state against the approved PLAN/AMENDMENT before implementation and do not switch branches without approval.

### PLAN_02 Persistence — Amendment 01 VERIFIED

- Amendment 01 is `VERIFIED` after approved packaged and disposable native PostgreSQL acceptance with exact preservation. Shared metadata registers eight application tables through `Project`, `ProjectFile` and `ProjectFolder`; source migration head is `0003_projects` after unchanged identity/Drive revisions.
- File now declares approved `uq_files_id_owner_id`; Project/native membership keys enforce same-owner references with association-only CASCADE and Project-to-User RESTRICT. Timestamps follow explicit assignment, without membership-driven Project updates.
- Native migration/integrity acceptance is recorded in [PLAN_02 CONTEXT](../prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02_CONTEXT.md). The last accepted normal schema head was `0003_projects`; historical predecessor states are not current migration instructions. Verify the actual installed state before any authorized migration.
- The last accepted deployment under Amendments 02/03 exposed Project CRUD and direct membership, for 30 application operations. The current source migration head remains `0003_projects`; installed schema and service availability require fresh inspection after the reported reset. Preserve the approved PUT-only CORS extension and inherited Drive/RAG/client contracts.

### Amendment 05 Client Integration Boundary

- PLAN_01 Amendment 05 is `VERIFIED`; the client uses the shared authenticated File/Folder POST-SSE boundary. Evidence and preservation qualifications: [PLAN_01 CONTEXT](../prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01_CONTEXT.md).
- Preserve the Folder question-only/global 12/max 100 contract, File default 5/range 1–20 and exact-input 12,000-token ceiling. Client integration does not change backend contracts.

### Integration Gate

- Server contract and deterministic authorization tests precede client integration.
- The detailed RAG SKILL and existing File Ask contracts remain binding unless a narrowly approved extension supersedes them.
- Stage 01 local implementation/checks must STOP for review; Stage 02 live/side-effectful verification needs fresh approval.

---

## 3. COMPLETED HISTORY & VERIFIED BASELINES

This section records completed, **`VERIFIED`** PHASES only. PHASE_03 belongs in Section 2 until independently verified.

### PHASE_01 — MVP Core RAG

**Objective:** Implement source-preserving ingestion, exact-file dense retrieval and grounded, streaming answers with trusted citations.

#### Verified Baseline

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#1e1e2e', 'primaryColor': '#45475a', 'primaryTextColor': '#cdd6f4', 'primaryBorderColor': '#89b4fa', 'lineColor': '#a6adc8', 'secondaryColor': '#313244', 'tertiaryColor': '#181825', 'fontFamily': 'Inter, sans-serif'}}}%%
flowchart TD
    Upload["Upload bytes"] --> Parse["Docling / OCR / chunk"]
    Parse --> Embed["BGE-M3 1024-dim dense"]
    Embed --> Qdrant[("Qdrant cosine index")]
    Qdrant --> Retrieve["Exact-file retrieval"]
    Retrieve --> Generate["Grounded Gemini"]
    Generate --> SSE["Native SSE + citations"]
    class Upload client;
    class Parse,Embed,Retrieve,Generate,SSE service;
    class Qdrant storage;
    classDef client fill:#2b3046,stroke:#89b4fa,stroke-width:1px,color:#cdd6f4;
    classDef service fill:#2c3642,stroke:#94e2d5,stroke-width:1px,color:#cdd6f4;
    classDef storage fill:#332e46,stroke:#cba6f7,stroke-width:1px,color:#cdd6f4;
    classDef verified fill:#2e363c,stroke:#a6e3a1,stroke-width:1px,color:#cdd6f4;
    classDef planned fill:#30323f,stroke:#b4befe,stroke-width:1px,color:#cdd6f4;
    classDef caution fill:#38362e,stroke:#f9e2af,stroke-width:1px,color:#cdd6f4;
    classDef denied fill:#39303d,stroke:#f38ba8,stroke-width:1px,color:#cdd6f4;
```

#### Verified Maturity

| Capability   | Delivered Behavior                                                       |
| ------------ | ------------------------------------------------------------------------ |
| Extraction   | Docling structure/OCR, contextual text and raw display provenance.       |
| Embeddings   | Shared BGE-M3 tokenizer/embedding space; dense 1024-dimensional vectors. |
| Vector Store | Qdrant cosine and file-associated payloads.                              |
| Retrieval    | Exact `file_id` filtering before grounded generation.                    |
| Generation   | Gemini provider abstraction, native SSE and trusted citations.           |

#### Completion Boundary

- Historical Phase 1 was single-user, unauthenticated and single-file only.
- Legacy upload/query routes were superseded by canonical authenticated Phase 2 contracts.

#### Evidence

| PLAN      | Records                                                                                                                               |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| `PLAN_01` | [CONTEXT](../prompts/PHASE_01/PLAN_01/PHASE_01_PLAN_01_CONTEXT.md) · [MANUAL](../prompts/PHASE_01/PLAN_01/PHASE_01_PLAN_01_MANUAL.md) |
| `PLAN_02` | [CONTEXT](../prompts/PHASE_01/PLAN_02/PHASE_01_PLAN_02_CONTEXT.md) · [MANUAL](../prompts/PHASE_01/PLAN_02/PHASE_01_PLAN_02_MANUAL.md) |
| `PLAN_03` | [CONTEXT](../prompts/PHASE_01/PLAN_03/PHASE_01_PLAN_03_CONTEXT.md) · [MANUAL](../prompts/PHASE_01/PLAN_03/PHASE_01_PLAN_03_MANUAL.md) |
| `PLAN_04` | [CONTEXT](../prompts/PHASE_01/PLAN_04/PHASE_01_PLAN_04_CONTEXT.md) · [MANUAL](../prompts/PHASE_01/PLAN_04/PHASE_01_PLAN_04_MANUAL.md) |

### PHASE_02 — Authenticated Personal Drive

**Objective:** Establish canonical identity, owned file/folder hierarchy, file lifecycle and owner/ready-gated File Ask.

#### Verified Baseline

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#1e1e2e', 'primaryColor': '#45475a', 'primaryTextColor': '#cdd6f4', 'primaryBorderColor': '#89b4fa', 'lineColor': '#a6adc8', 'secondaryColor': '#313244', 'tertiaryColor': '#181825', 'fontFamily': 'Inter, sans-serif'}}}%%
flowchart TD
    User["Authenticated user"] --> PG[("PostgreSQL canonical state")]
    PG --> Folder["Owned folder/file records"]
    Folder --> Ready["Owner + ready gate"]
    Ready --> Filter["Exact file_id Qdrant filter"]
    Filter --> Q[("Qdrant derived index")]
    Q --> SSE["Grounded file Ask / SSE"]
    class User client;
    class Folder,Ready,Filter,SSE service;
    class PG,Q storage;
    classDef client fill:#2b3046,stroke:#89b4fa,stroke-width:1px,color:#cdd6f4;
    classDef service fill:#2c3642,stroke:#94e2d5,stroke-width:1px,color:#cdd6f4;
    classDef storage fill:#332e46,stroke:#cba6f7,stroke-width:1px,color:#cdd6f4;
    classDef verified fill:#2e363c,stroke:#a6e3a1,stroke-width:1px,color:#cdd6f4;
    classDef planned fill:#30323f,stroke:#b4befe,stroke-width:1px,color:#cdd6f4;
    classDef caution fill:#38362e,stroke:#f9e2af,stroke-width:1px,color:#cdd6f4;
    classDef denied fill:#39303d,stroke:#f38ba8,stroke-width:1px,color:#cdd6f4;
```

#### Verified Maturity

| PLAN      | Delivered Behavior                                                                                            |
| --------- | ------------------------------------------------------------------------------------------------------------- |
| `PLAN_01` | Users/verifications/sessions, Argon2id, JWT, OTP, rotating single-use refresh and logout.                     |
| `PLAN_02` | Canonical folders/files, direct-child scope, transient upload, deletion/retry and ready-gated file retrieval. |
| `PLAN_03` | Historical Next.js browser auth, later retired.                                                               |
| `PLAN_04` | Consolidated folder/file APIs, Vite SPA, File Ask UI, root Compose and final Phase acceptance.                |

- **Acceptance evidence:** [PHASE_02 PLAN_04 CONTEXT](../prompts/PHASE_02/PLAN_04/PHASE_02_PLAN_04_CONTEXT.md).
- **Provider qualification:** Final Phase 2 RAG browser/integration used deterministic generation; no new live Gemini call.
- **Preservation qualification:** PHASE_02 retains an owner-approved historical builder-cache exception. The literal failed comparison and unestablished cause remain in [CONTEXT](../prompts/PHASE_02/PLAN_04/PHASE_02_PLAN_04_CONTEXT.md); the exception does not transfer to later work.

#### Completion Boundary

- `VERIFIED`: authentication, Drive canonical ownership/lifecycle, file Ask and 18-operation API baseline.
- Not part of Phase 2: Folder Ask, Projects, multi-file citations, entire-drive retrieval or configured depth controls.
- Do not silently claim original-file persistence, file/folder movement or folder deletion exists.

#### Evidence

| PLAN      | Records                                                                                                                               |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| `PLAN_01` | [CONTEXT](../prompts/PHASE_02/PLAN_01/PHASE_02_PLAN_01_CONTEXT.md) · [MANUAL](../prompts/PHASE_02/PLAN_01/PHASE_02_PLAN_01_MANUAL.md) |
| `PLAN_02` | [CONTEXT](../prompts/PHASE_02/PLAN_02/PHASE_02_PLAN_02_CONTEXT.md) · [MANUAL](../prompts/PHASE_02/PLAN_02/PHASE_02_PLAN_02_MANUAL.md) |
| `PLAN_03` | [CONTEXT](../prompts/PHASE_02/PLAN_03/PHASE_02_PLAN_03_CONTEXT.md) · [MANUAL](../prompts/PHASE_02/PLAN_03/PHASE_02_PLAN_03_MANUAL.md) |
| `PLAN_04` | [CONTEXT](../prompts/PHASE_02/PLAN_04/PHASE_02_PLAN_04_CONTEXT.md) · [MANUAL](../prompts/PHASE_02/PLAN_04/PHASE_02_PLAN_04_MANUAL.md) |

---

## 4. ARCHITECTURE & DATA FLOW

### Stack

| Layer           | Verified Selection                                                  |
| --------------- | ------------------------------------------------------------------- |
| Backend         | Python, FastAPI, Pydantic, SQLAlchemy/Alembic                       |
| Configuration   | `python-dotenv`, existing validated constants/schemas               |
| Canonical State | PostgreSQL owners, sessions, folders and files                      |
| Derived Index   | Self-hosted Qdrant, dense cosine vectors                            |
| Processing      | Docling, HybridChunker, RapidOCR and BGE-M3 via FlagEmbedding       |
| Generation      | Gemini Flash behind Atlas `LLMProvider`, official `google-genai`    |
| Deployment      | Root `compose.yml`, `atlas` project, server Docker image            |
| Deferred        | Redis, workers/queues, managed RAG and new orchestration frameworks |

### Runtime Standardization Boundary — PLAN_02 Amendment 04

- The root runtime reproducibility policy is `LOCKED`; its implementation and selected versions are verified under Amendment 04; evidence is in PLAN_02 CONTEXT.
- Retain CPython, pip, FastAPI, SQLAlchemy/Alembic, Docling, RapidOCR, BGE-M3/FlagEmbedding, Qdrant and the existing provider boundary. A supported newer RapidOCR integration may be evaluated with the ONNX Runtime backend under the approved Amendment scope; do not change OCR semantics, model identity, chunking, vector space, retrieval or provider policy without explicit approval.
- Historical local and Docker Python/dependency differences and the accepted requirements-text exception are recorded in PLAN_02 CONTEXT. They are not acceptable evidence of a newly standardized runtime.

### Backend Authority Boundaries

- `routers/` handles authenticated HTTP contracts and thin request dispatch; `pipeline/` owns application orchestration.
- `models/postgres/` and PostgreSQL own canonical identity, ownership, folder relationships, state and readiness.
- Qdrant stores derived chunks only; Qdrant metadata is **not** authorization authority.
- `core/` and `db/` own prepared runtime resources, configuration, storage interaction and lifecycle.
- `errors/` owns structured sanitized errors; no provider/raw source/secrets in response bodies.
- The [RAG SKILL](../.agents/skills/rag/SKILL.md) owns technical retrieval/generation/citation contracts.
- `main.py` is wiring only, never a place for domain logic.

### Verified File Ask Flow

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#1e1e2e', 'primaryColor': '#45475a', 'primaryTextColor': '#cdd6f4', 'primaryBorderColor': '#89b4fa', 'lineColor': '#a6adc8', 'secondaryColor': '#313244', 'tertiaryColor': '#181825', 'fontFamily': 'Inter, sans-serif'}}}%%
flowchart TD
    Browser["Authenticated File Ask"] --> API["FastAPI /files/:id/ask"]
    API --> PG[("PostgreSQL owner + ready gate")]
    PG --> Query["Exact-file Qdrant filter"]
    Query --> Q[("Qdrant chunks")]
    Q --> Gen["Grounded generation"]
    Gen --> SSE["Native SSE + trusted file citations"]
    class Browser client;
    class API,Query,Gen,SSE service;
    class PG,Q storage;
    classDef client fill:#2b3046,stroke:#89b4fa,stroke-width:1px,color:#cdd6f4;
    classDef service fill:#2c3642,stroke:#94e2d5,stroke-width:1px,color:#cdd6f4;
    classDef storage fill:#332e46,stroke:#cba6f7,stroke-width:1px,color:#cdd6f4;
    classDef verified fill:#2e363c,stroke:#a6e3a1,stroke-width:1px,color:#cdd6f4;
    classDef planned fill:#30323f,stroke:#b4befe,stroke-width:1px,color:#cdd6f4;
    classDef caution fill:#38362e,stroke:#f9e2af,stroke-width:1px,color:#cdd6f4;
    classDef denied fill:#39303d,stroke:#f38ba8,stroke-width:1px,color:#cdd6f4;
```

### PHASE_03 Verified & Planned Scope Flow

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#1e1e2e', 'primaryColor': '#45475a', 'primaryTextColor': '#cdd6f4', 'primaryBorderColor': '#89b4fa', 'lineColor': '#a6adc8', 'secondaryColor': '#313244', 'tertiaryColor': '#181825', 'fontFamily': 'Inter, sans-serif'}}}%%
flowchart TD
    Folder["Folder Ask /folders/:id/ask"] --> Owner["PostgreSQL: folder owner"]
    Owner --> Direct["Direct owned ready files"]
    Direct --> Set["Trusted file UUID set"]
    Project["Later: Project Ask"] --> ProjectScope["Live member + descendant expansion"]
    ProjectScope --> Set
    Set --> Filter["Qdrant permitted-ID filter BEFORE ranking"]
    Filter --> Validate["Validate payload membership"]
    Validate --> Cite["Unified eight-field citations / request-local indexes"]
    File["Verified File Ask / exact-file retrieval"] --> Cite
    Cite --> Stream["Grounded native SSE"]
    class Folder client;
    class File verified;
    class Owner,Direct,Set,Filter,Validate,Cite,Stream verified;
    class Project,ProjectScope planned;
    classDef client fill:#2b3046,stroke:#89b4fa,stroke-width:1px,color:#cdd6f4;
    classDef service fill:#2c3642,stroke:#94e2d5,stroke-width:1px,color:#cdd6f4;
    classDef storage fill:#332e46,stroke:#cba6f7,stroke-width:1px,color:#cdd6f4;
    classDef verified fill:#2e363c,stroke:#a6e3a1,stroke-width:1px,color:#cdd6f4;
    classDef planned fill:#30323f,stroke:#b4befe,stroke-width:1px,color:#cdd6f4;
    classDef caution fill:#38362e,stroke:#f9e2af,stroke-width:1px,color:#cdd6f4;
    classDef denied fill:#39303d,stroke:#f38ba8,stroke-width:1px,color:#cdd6f4;
```

- File Ask retains its exact-file filter, endpoint, fallback and SSE; its five-field DTO and file-local citation mapping are `SUPERSEDED` by the verified unified contract.
- Folder Ask selects immediate files only; PLAN_02 stores direct Project references, and PLAN_03 will expand referenced folders recursively for Project Ask.
- Empty eligible sets must bypass retrieval/provider work and use the approved scope-specific fallback.
- No global vector retrieval followed by owner filtering; revalidate each Qdrant result's membership.
- No long-lived PostgreSQL transaction spanning external retrieval/LLM streaming without approval.

---

## 5. REPOSITORY STRUCTURE & OWNERSHIP

### Verified Server Structure

```text
server/
├── AGENTS.md
├── .env                         # ignored private settings
├── .env.example                 # safe placeholders
├── Dockerfile
├── requirements.txt
├── app/
│   ├── main.py                  # FastAPI wiring only
│   ├── routers/                 # public API boundaries
│   ├── errors/                  # sanitized typed HTTP errors
│   ├── core/                    # config, lifespan, prepared runtime
│   ├── schemas/                 # API and internal validated DTOs
│   │   ├── folders/
│   │   ├── files/
│   │   ├── retrieval.py
│   │   └── generation.py
│   ├── models/
│   │   ├── postgres/            # canonical entities
│   │   └── qdrant/              # stored chunk payload mapping
│   ├── pipeline/
│   │   ├── folders.py
│   │   ├── files.py
│   │   ├── retrieval.py
│   │   └── generation/
│   └── db/                      # PostgreSQL/Qdrant mechanics
├── migrations/
└── tests/
```

### Runtime Layout — Amendment 04 Stage 01

```text
server/
├── .python-version          # exact approved Python patch
├── .venv/                   # disposable local interpreter environment
├── .evidence/               # persistent private evidence and recovery assets
├── requirements.txt         # exact production requirements
├── Dockerfile               # exact Python base and approved build inputs
└── tests/
    └── requirements.txt     # exact test requirements
```

- Maintain the resolved transitive constraints alongside their owning dependency inputs; select exact filenames/format in the authorized Amendment and record them in MANUAL.
- `.venv/` and `.evidence/` MUST be excluded from Git and the Docker build context. Neither is packaged into the server image. Preserve the private `.env` and fake `.env.test` boundaries.
- Amendment 04 Stage 01 establishes this local layout; actual setup, pins and preservation evidence are in PLAN_02 CONTEXT/MANUAL. Docker/native functional acceptance passed; corrected final audit passed.

### Ownership Boundaries

- `routers/folders.py` owns `/folders` resources; `routers/files.py` owns `/files`, including the verified native File Ask SSE.
- `pipeline/folders.py` owns current folder listing and folder metadata operations; PLAN_01 verified focused direct-file Ask scope resolution without altering listing behavior.
- `pipeline/retrieval.py` and `db/qdrant.py` own vector request mechanics; use RAG SKILL before editing them.
- `schemas/folders/`, `schemas/files/`, `schemas/generation.py` own validated DTOs and consistent errors.
- PostgreSQL `models/` contain storage entities, not app orchestration; SQL/database mechanics remain in the established `db/` boundaries.
- Startup-prepared embedding/provider/Qdrant resources are reused, never reconstructed per request.
- `main.py` only includes routers, exception handlers and lifespan.
- Preserve existing `ValidationRoute` semantics; file router has separate upload, metadata and Ask authentication/validation behavior.
- Do not revive removed `GET /drive`, `POST /files/{file_id}/query`, or Next.js-specific backend routes.
- PLAN_01 did not create Project schema or recursive folder resolver; PLAN_02 owns Project persistence and management APIs, PLAN_03 owns recursive Project Ask scope resolution. Follow existing router/pipeline/model/schema/error ownership; do not scaffold later capabilities.

---

## 6. ENGINEERING & DOCUMENTATION CONVENTIONS

### Naming

- Prefer single-word variable/function/parameter names where clear.
- Use multiple words only when needed for clarity.
- Follow adjacent established module naming when adding files.

### Imports

Order backend Python imports as:

1. standard library;
2. third-party;
3. internal `app.*`.

Within internal imports, group by top-level subpackage:

- `app.core`
- `app.db`
- `app.pipeline`
- `app.routers`
- `app.schemas`
- `app.models`
- `app.errors`

Use one blank line between groups and no blank line within a group.

### Comments & Docstrings

- Do not scatter inline comments explaining individual code lines.
- Use function/method docstrings to describe behavior, parameters, returns, lifecycle, or non-obvious contracts.

### Vertical Spacing

For new/edited code:

- no blank line between a function/method docstring and its first statement;
- one blank line between logical steps such as guard, try/except, logging, construction, return;
- no blank lines inside one tight logical step.

Apply this manually; formatter output does not replace the convention.

Example:

```python
def load(path: str) -> list[str]:
    """Read non-empty lines from a file."""
    if not path:
        raise ValueError("path required")

    try:
        with open(path) as handle:
            lines = handle.readlines()
    except OSError:
        logger.exception("Read failed: path=%s", path)

        raise

    logger.info("Read file: lines=%d", len(lines))

    return [line for line in lines if line.strip()]
```

New files mirror the latest established file in the same folder unless this documented convention intentionally supersedes it.

### Python & Dependency Management — LOCKED

- Use the exact same stable CPython major/minor/patch in the local Atlas `.venv` and Docker server. `server/.python-version` records the approved version; Dockerfile MUST select that exact patch and record the immutable base-image digest. Verify the actual executable version, not merely a tag, PATH alias or launcher default.
- Select the newest jointly compatible stable Python release against official Python, package and image metadata; verify installability on the actual Windows development host and Linux image, including native wheels, supported ABI and CPU architecture. A provisional release is not an installed runtime. If the newest target cannot satisfy the approved stack, report the blocking dependency and supported alternatives for owner decision; no silent downgrade or resolver bypass.
- Pin every direct production and test dependency using exact versions in `requirements.txt` and `tests/requirements.txt`. Include explicit Docker-installed packages (including the approved CPU Torch/Torchvision pair) in the controlled inputs. Preserve package extras and applicable platform markers; use trusted package indexes and the approved CPU distribution. Do not substitute GPU builds, incompatible wheels or prereleases.
- Evaluate the latest applicable stable releases as one compatible dependency graph. Record historical/current versions, available stable versions, selected pins, platform support, upstream compatibility changes and any justified non-latest selection. Verify declared and resolved graphs with fresh installs, installed inventories and `python -m pip check`. Pin transitive resolution with reproducible constraints; use platform-specific constraints only where necessary, with documented reasons. Shared applicable versions MUST agree between local and Docker; platform-specific wheel bytes need not match.
- Install only from reviewed pinned inputs with the selected interpreter. Do not use global pip, `--ignore-requires-python`, dependency suppression or uncontrolled `pip install --upgrade`. Do not silently refresh the complete OpenAPI baseline to absorb dependency changes. Preserve D-AM03.07/D-AM03.08; new public-contract differences require owner disposition.
- Keep production and test requirements distinct. Test-only dependencies MUST NOT change the production package graph or become required for normal server startup. Package tests may use isolated test-only tooling inside the retained candidate without altering installed production dependencies or overlaying production application/migration source.
- Recreate Atlas `.venv` from the selected interpreter when its runtime changes; never copy installed packages or stale environment files into a replacement. Keep IDE/Pylance/Pyright and actual test commands bound to the new interpreter. Future version changes require an approved focused scope and renewed relevant local/package/native evidence.

### One-Time Local Cleanup — PLAN_02 Amendment 04

- Before deleting `.venv`, inventory its private evidence, backups and reproducibility artifacts. Copy/move them to a dedicated ignored `server/.evidence/` location and independently verify inventories/checksums and backup readability. Record the old-to-new paths in CONTEXT/MANUAL without rewriting historical logs. Do not delete `.venv` until preservation is established.
- Inventory standalone Python installations, PATH/launcher registrations, dependent tools and unrelated projects. Under explicit Stage 01 authority, retain only the selected standalone Python version where safe; remove obsolete installations through their supported uninstall mechanisms. Never remove system-managed/embedded interpreters, shared runtimes required by other projects or unrelated environments. Unresolved conflicts require owner disposition.
- Delete the confirmed Atlas `.venv` directory (which removes its installed dependencies), create a fresh `.venv` with the selected exact interpreter, and install fresh pinned production and test dependencies. No global package purge, unrelated project changes or reuse of old site-packages. Preserve configuration, source, model identity and historical evidence. These destructive host operations require the authorized Amendment scope; no standing permission for subsequent host resets.

### Documentation & Ownership

- Inherit root PHASE / PLAN / AMENDMENT terminology and the status labels in Section 2.
- Codex maintains CONTEXT for execution/evidence and MANUAL for reproduced commands.
- Do not rewrite historical evidence to hide current failures or incomplete checks.
- Keep public contracts, schema ownership, and architecture choices under the approved PLAN.

---

## 7. TECHNICAL CONTRACTS & RUNTIME BEHAVIOR

### Configuration, Errors & Lifecycle

Atlas configuration uses:

```text
.env
-> python-dotenv loading in core/constants.py
-> Pydantic validation in schemas/constants.py
-> validated Constants groups
```

Rules:

- `.env` loading remains in `core/constants.py`.
- Validation remains in `schemas/constants.py`.
- Configuration groups remain 1:1 across those layers.
- Loading and validation are separate concerns.
- Do not introduce `pydantic-settings`.
- Preserve existing lazy validation where a verified subsystem intentionally validates only when prepared/used.
- `.env` is local/ignored.
- `.env.example` uses placeholders/safe examples only.
- Never print secrets through diagnostics or full environment dumps.
- Compose environment forwarding must stay aligned with validated settings.
- CORS uses an explicit configured allow-list; do not replace it with wildcard defaults.
- Verified Phase2 refresh-cookie auth retains explicit credentialed browser CORS. PLAN_02 Amendment03 verified only the approved PUT method addition, with allowed/disallowed-origin preflight and authenticated PUT in both isolated and normal native acceptance. Preserve every other CORS setting.

`server/app/errors/` uses one structured FastAPI-native pattern.

Requirements:

- one category-specific string error-code set per error category;
- one mapping from error code to HTTP status;
- base exception such as `ApiError` carrying message + code;
- consistent serialization:

```json
{ "error": "...", "code": "..." }
```

- one FastAPI exception handler registered in `main.py`;
- routers raise structured application errors rather than constructing ad hoc `HTTPException` responses;
- dependency/provider failures remain explicit;
- no silent conversion of operational failure into empty success;
- no raw provider/source/secret leakage through public errors.

The pattern was adapted from the human-provided TypeScript/Hono reference; preserve the pattern, not the original framework-specific implementation.

- Startup-prepared resources must not be reconstructed per request without an approved reason.
- Preserve current lifespan ownership.
- Keep provider/client lifecycle deterministic.
- Request-scoped cleanup must remain explicit where streaming/resources require it.
- Blocking synchronous work must not be run directly on an async event loop when the current architecture already provides the correct sync/threaded boundary.
- Do not introduce global provider state beyond established runtime ownership.
- Do not silently add background tasks/threads/queues for convenience.
- Lifecycle changes are material architecture when they alter service/resource ownership; stop and report before broadening scope.

### Authentication & Canonical State

#### Locked Credential Primitives

- Password hashing and verification use Argon2id server-side.
- Access tokens are short-lived HS256 JWTs validated by FastAPI.
- Refresh credentials are opaque, single-use tokens with only their hashes persisted.
- OTP generation uses a secure six-digit string; preserve leading zeroes.
- Browser refresh credentials use the verified HttpOnly `atlas_refresh` cookie contract.

These are cross-Amendment Phase 2 rules. Exact DTOs, ORM/migration tooling and layout, token TTL values, and endpoint error contracts belong in the applicable PLAN.

#### Users & Credentials

- `users.password` stores the password hash, never plaintext.
- Password hashing/verification is server-side.
- Never persist or log raw passwords.
- Normalize/validate identity input according to the approved server contract before canonical lookup/storage.

#### Verifications

- Canonical table name: `verifications`.
- Verification records carry a typed purpose that supports at least `auth`, `reset`, and `forgot`.
- Phase 2 product behavior uses `auth`; `reset` and `forgot` are schema-supported purposes, not implemented password flows.
- Phase 2 intentionally stores the development OTP so it can be inspected from PostgreSQL while email delivery is absent.
- Never log OTPs.
- Successful OTP use deletes the verification record.
- An encountered expired verification is invalid and is deleted during that request.
- No cron/background TTL mechanism is required.

#### Sessions & Refresh Tokens

- Canonical table name: `sessions`.
- Persist only a hash of each refresh token, never the raw token.
- A refresh token is single-use.
- Successful refresh atomically consumes/deletes the current session row before creating the replacement session and issuing the next access token.
- An encountered expired session is invalid and is deleted during that request.
- No revocation-history/family audit model or scheduled TTL cleanup is part of Phase 2 unless a later approved contract adds it.

Legend: a refresh credential is a single-use server session; the old session must disappear before its replacement becomes authoritative.

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#1e1e2e', 'primaryColor': '#45475a', 'primaryTextColor': '#cdd6f4', 'primaryBorderColor': '#89b4fa', 'lineColor': '#a6adc8', 'secondaryColor': '#313244', 'tertiaryColor': '#181825', 'fontFamily': 'Inter, sans-serif'}}}%%
flowchart LR
    Cookie["Refresh token<br/>HttpOnly cookie"] --> Lookup["Hash + lookup session"]
    Lookup --> Valid{"Exists and unexpired?"}
    Valid -- No --> Cleanup["Delete expired row if present<br/>Reject refresh"]
    Valid -- Yes --> Consume["Atomically delete current session"]
    Consume --> Access["Issue new access token"]
    Consume --> Replace["Create replacement session<br/>Set new refresh token"]
    class Cookie client;
    class Lookup,Consume,Access,Replace service;
    class Valid caution;
    class Cleanup denied;
    classDef client fill:#2b3046,stroke:#89b4fa,stroke-width:1px,color:#cdd6f4;
    classDef service fill:#2c3642,stroke:#94e2d5,stroke-width:1px,color:#cdd6f4;
    classDef storage fill:#332e46,stroke:#cba6f7,stroke-width:1px,color:#cdd6f4;
    classDef verified fill:#2e363c,stroke:#a6e3a1,stroke-width:1px,color:#cdd6f4;
    classDef planned fill:#30323f,stroke:#b4befe,stroke-width:1px,color:#cdd6f4;
    classDef caution fill:#38362e,stroke:#f9e2af,stroke-width:1px,color:#cdd6f4;
    classDef denied fill:#39303d,stroke:#f38ba8,stroke-width:1px,color:#cdd6f4;
```

#### Folders & Files

- **PLAN_04 Amendment 02 supersession (`VERIFIED`):** `GET /folders` returns logical-root `FolderListingResponse`; `GET /folders/{folder_id}` returns the owned selected folder and direct children. Both reject every query parameter using `FolderQuery` and shared `ValidationRoute` validation.
- `GET /files/{file_id}` uses `FileRoute` authentication before UUID parsing, one unlocked SQL SELECT by file ID AND owner, and existing ten-field `FileResponse` for all three statuses. No commit, write, readiness guard, Qdrant or provider access.
- `GET /drive` and `POST /files/{file_id}/query` are completely unregistered (ordinary framework 404), including OpenAPI. No alias or fallback is allowed; the shared `ValidationRoute` class remains for existing validation callers.
- The 19 inherited operations comprise system 2, auth 7, folders 5 and files 5; Amendment 02 adds five Project operations for 24 in source and accepted deployment; documentation facilities are excluded. Internal retrieval and public owner/ready-gated Ask/SSE remain intact. Historical PLAN_02 contracts retain their original verification evidence.
- Folders and files are canonical PostgreSQL records owned by one canonical user.
- Folders are owner-scoped and recursively nestable through a parent-folder relationship.
- A child folder's parent and a file's optional folder must belong to the same owner; cross-owner placement is invalid.
- Folder metadata includes user-facing name and description.
- Phase 2 supports folder creation and rename; it does not support folder deletion or movement.
- Files may be placed in one owned folder or at root; file movement is not supported in Phase 2.
- Duplicate sibling folder names and duplicate sibling file names are allowed, and files/folders may share the same display name. UUIDs establish identity; names do not.
- Original file bytes are not persistently stored in Phase 2.
- File name/description metadata changes do not imply content replacement or Qdrant reindexing.
- **PLAN_04 metadata read (`VERIFIED`):** `GET /files/{file_id}` returns the existing canonical File DTO for the authenticated owner. Missing and foreign IDs produce the same privacy-safe `404 FILE_NOT_FOUND`. File metadata reads are permitted for `processing`, `ready`, and `deleting`; internal retrieval and public `/ask` require `ready`. Do not add a schema migration, Qdrant call, download, preview, or RAG operation for this endpoint.
- This public file metadata contract is historically `VERIFIED`; any change requires renewed targeted verification.
- Canonical file lifecycle states are `processing`, `ready`, and `deleting`.
- Canonical upload creates the file UUID/`processing` row before ingestion, uses that exact UUID for Qdrant `file_id`, and transitions to `ready` only after confirmed indexing success.
- Known ingestion failure cleans any exact-file Qdrant writes and removes the temporary PostgreSQL file row; Phase 2 does not retain a durable `failed` file state.
- Only an owner-authorized `ready` file at the request-start authorization read may enter a new Ask scope.
- Permanent deletion transitions the canonical file to `deleting`, removes all derived Qdrant points for the exact `file_id`, then removes the PostgreSQL row. A `deleting` file is excluded from new Ask scopes and the operation is retryable; already-authorized requests may continue under the PLAN_01 snapshot policy.
- A file must be owner-authorized from PostgreSQL at request start before any Qdrant retrieval/generation access; later deletion does not mandate cancellation or revalidation.

#### PHASE_03_PLAN_02 — Project Persistence & Membership

**Persistence, CRUD and direct membership are `VERIFIED` under PLAN_02 Amendments 01–03.** Their recorded preservation dispositions remain applicable. Exact DDL, API/DTO/error contracts, lock sequences and acceptance criteria belong to PLAN_02 and its approved Amendments. PLAN_02 is `VERIFIED` after AM06 independent integrated closure; see [CONTEXT](../prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02_CONTEXT.md).

- Amendment 02 implements strict metadata DTOs, five routes through `ProjectRoute` authentication before validation, and `PROJECT_NOT_FOUND` (404). Reuse unchanged `current()`: missing/invalid/expired credentials and missing/unverified canonical users return 401 `INVALID_ACCESS_TOKEN`; authentication-flow 403 remains unchanged. PATCH/DELETE lock the owned Project row in one short transaction; commit before success, rollback/sanitize SQL failures. Reads are owner-filtered and unlocked; every valid metadata PATCH advances UTC `updated_at`. Deletion targets only the Project and relies on native association cascades; no Drive/storage/provider calls. Exact contracts remain in PLAN_02/Amendment 02.
- Amendment 02 retains its narrow owner-approved default-bridge preservation exception. See [CONTEXT](../prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02_CONTEXT.md) for the literal failed comparison and closure authority; future execution needs its own approval.
- PostgreSQL owns independent, single-owner Projects outside Drive and explicit typed `project_files` / `project_folders` associations. UUIDs identify canonical resources; never copy file bytes, chunks, vectors or resource metadata. Empty Projects and duplicate display names are valid.
- Preserve independent direct references, even if their folder coverage overlaps. Enforce membership uniqueness and same-owner integrity with native composite foreign keys and suitable referenced uniqueness guarantees; reconcile the existing file composite-key prerequisite before migration, rather than assuming the local model/migration/runtime state.
- Resolve identity from the authenticated verified user before request validation disclosure; authorize Project and attachment target server-side. Missing and foreign identities remain privacy-equivalent. Use separate Project CRUD and file/folder membership endpoints; membership DTOs compose existing canonical File/Folder responses.
- Membership addition and removal are idempotent under the approved eligibility and ownership rules. An existing eligible duplicate preserves its attachment timestamp; removal authorizes the Project without requiring the canonical target to exist. Project metadata `updated_at` remains unchanged by membership mutations or cascades.
- Use short PostgreSQL-only mutation transactions, targeted row locks in Project-then-resource order where needed, conflict-aware inserts and approved reverse reference indexes. Return success only after commit; reads use owner-scoped joins without explicit row locks or N+1 lookups.
- Project and canonical source deletion must cascade only to referencing associations; membership removal never deletes or modifies a Drive resource. Keep Project owner deletion restricted and preserve existing Drive lifecycle and recovery behavior.

| Canonical file state | New direct attachment | Existing membership metadata | New RAG eligibility |
| -------------------- | --------------------- | ---------------------------- | ------------------- |
| `processing`         | Allowed               | Visible                      | No                  |
| `ready`              | Allowed               | Visible                      | Yes, if authorized  |
| `deleting`           | Rejected              | Visible while row exists     | No                  |
| Physically deleted   | Not found             | Absent                       | No                  |

- Membership is user intent, not retrieval eligibility. Repeated attachment of a `deleting` file is rejected even if its association already exists. Any existing owned folder may be attached; the logical Drive root is not a folder reference.
- Normal Drive deletion and failed-upload compensation both physically remove canonical file rows only after the existing cleanup requirements are satisfied; PLAN_02 database cascades must then remove all direct references atomically. A `deleting` or retained recovery row keeps existing membership metadata visible while present. Do not add Project-owned Qdrant cleanup, workers, triggers or a parallel file-deletion mechanism.
- Project collection reads follow the current unpaginated Drive approach; use SQL owner filtering and joins. Pagination, collection quotas, caching and advanced collection optimization are deferred, not inherited from Folder Ask limits. No recursive source expansion, Project RAG, Project UI or new infrastructure belongs to PLAN_02.

### RAG Integration Boundary

Detailed RAG contracts remain authoritative in:

```text
../.agents/skills/rag/SKILL.md
```

Read that skill before modifying:

- extraction;
- Docling configuration/behavior;
- chunking;
- tokenizer/chunk limits;
- embeddings;
- BGE-M3;
- vector dimensions/schema;
- Qdrant retrieval/filtering;
- retrieval `top_k`/score behavior;
- grounding;
- Gemini provider behavior;
- citation marker parsing;
- trusted citation mapping;
- GroundedStream;
- public RAG SSE semantics.

#### Locked High-Level RAG Selections

These high-level selections remain resolved:

- Docling `DocumentConverter` + `HybridChunker`.
- Standard Docling pipeline + RapidOCR.
- No VLM tier.
- `pdfplumber`/`tiktoken` are superseded.
- Chunk tokenizer: `BAAI/bge-m3`.
- `DOCLING_MAX_CHUNK_TOKENS` controls chunk size; default `500`.
- Do not hardcode the configurable chunk size.
- `merge_peers=True`.
- BAAI/bge-m3 through FlagEmbedding `BGEM3FlagModel`.
- Dense-only MVP; hybrid remains deferred.
- The historical single-file baseline tolerated model size/latency; PHASE_03 multi-file scopes require explicit measured resource and latency budgets.
- Qdrant cosine dense retrieval baseline.
- Gemini Flash through official `google-genai`, behind `LLMProvider`.

Supported upload formats currently include:

- `.pdf`
- `.docx`
- `.pptx`
- `.xlsx`
- `.md`
- `.txt`
- `.html`
- `.csv`
- `.png`
- `.jpg`
- `.jpeg`
- `.tiff`
- `.bmp`
- `.webp`

Deferred formats:

- audio/video;
- EPUB;
- AsciiDoc;
- LaTeX;
- XML schemas.

Flag additions before implementing them.

If any high-level summary here conflicts with the RAG skill, stop and report the discrepancy; do not silently choose one.

### PHASE_03 Scope & Folder Ask API

**Public Folder API: `VERIFIED`; runtime checks passed, accepted default-bridge preservation exception. Project Ask: `PENDING`.** Internal scope/retrieval/grounding and unified File citations remain VERIFIED.

- `POST /folders/{folder_id}/ask` is the approved new Folder Ask endpoint. The selected real folder UUID must belong to the authenticated user; missing/foreign folders must share the non-disclosing 404 behavior.
- Resolve **only** direct `files.folder_id = folder_id`, owner-matching, `status = ready` canonical files. Exclude nested descendants, root, siblings, other users and non-ready files.
- Pass a **server-resolved** authorized UUID set and canonical request-time source metadata to a reusable internal retrieval operation; never accept arbitrary client-supplied allowed-file lists as authorization. Reuse the verified immutable `AuthorizedFileScope`/`FileSource` snapshot and `retrieve_scoped` operation.
- Embed the validated question using existing BGE-M3; apply Qdrant permitted-ID filtering **before ranking**. Validate all returned file IDs and stored payloads against authorized membership.
- Zero eligible files bypass embedding, Qdrant and Gemini; zero retrieved chunks bypass Gemini. Both use successful fallback with empty citations and `done`. Preserve structured pre-stream HTTP errors and native SSE error/cleanup lifecycle.
- Use unique request-local numeric source references for **all** Ask scopes; map `[[cite:N]]` to canonical `(file_id, chunk_index)` and trusted metadata. Model text must not author provenance.
- **Unified Citation DTO (`LOCKED`):** exactly `index`, `file_id`, `file_name`, `chunk_index`, `page`, `heading`, `section`, `excerpt`. Use request-local `index`, canonical PostgreSQL UUID/name snapshot and validated chunk provenance. Preserve nullable metadata and trusted source excerpt as defined in the RAG skill.
- The five-field File Ask citation DTO and file-local index are historically `VERIFIED` but `SUPERSEDED` for PLAN_01. Amendment 03 verified coordinated parser/prompt, serialization and client migration; preserve marker grammar and native SSE lifecycle.
- **Fallbacks (`LOCKED`):** File Ask retains `I don't have enough information in this file to answer that.` Folder Ask uses `I don't have enough information in this folder to answer that.` Never convert an authorization, dependency, parser or resource error into fallback.
- File Ask keeps `top_k=5` and range `1–20`; Folder Ask uses approved fixed global k=12 across the complete scope. Never use file-count-proportional top-k or arbitrary unmeasured thresholds.
- Bound eligible files, retrieved chunks, context, latency and response size using approved limits; never silently truncate the eligible UUID set. The approved Folder ceiling is 100 eligible files; 101 rejects before embedding. The approved default input-token ceiling is 12,000. Count exact final Gemini input/model before SSE for File/Folder; unsupported/failed counts reject safely with GENERATION_FAILED; no unbounded generation.
- Benchmark scope resolution/filtering at approximately 10/50/100/250 eligible files and compare k=5/8/12 on the same labeled corpus. Record quality, latency and context evidence; approve final limits before shipping. BGE-M3 token counts are not exact Gemini token counts.
- Oversized scope is an explicit pre-stream structured error, not fallback. The internal resolver already uses HTTP-compatible `409` / `FOLDER_SCOPE_LIMIT_EXCEEDED`; public Folder Ask serialization is `VERIFIED`; runtime acceptance passed, with an accepted Amendment 04 default-bridge preservation exception. Future file-subset selection is deferred.
- **Deletion Consistency (`LOCKED`):** preserve `ready → deleting → Qdrant cleanup → canonical delete`. Authorize once at request start; already-authorized Ask may continue after deletion begins.
- New File Ask rejects `deleting`/deleted sources; new Folder Ask excludes them, continuing with other eligible files or returning the exact fallback when empty. No mandatory pre-generation revalidation, continuous polling or long-held PostgreSQL locks.
- Qdrant cleanup racing retrieval may reduce/remove matches; normal empty-result fallback applies, but actual dependency failures stay errors.
- PLAN_01 was verified without a PostgreSQL migration. PLAN_02 Amendment 01's additive Project migration is `VERIFIED` in packaged/disposable-native acceptance; Amendment 02 separately approved and executed normal `0003_projects` migration and server promotion/consolidation. Amendment 02 is VERIFIED with an accepted default-bridge preservation exception; the literal comparison remains FAILED.
- PLAN_03 will supply the same internal authorized retrieval operation with a live recursive, deduplicated ready-file scope. PLAN_02 owns Project entities, schema and direct membership APIs only.

### Canonical File Lifecycle

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#1e1e2e', 'primaryColor': '#45475a', 'primaryTextColor': '#cdd6f4', 'primaryBorderColor': '#89b4fa', 'lineColor': '#a6adc8', 'secondaryColor': '#313244', 'tertiaryColor': '#181825', 'fontFamily': 'Inter, sans-serif'}}}%%
flowchart LR
    Upload["POST /files"] --> Processing["PostgreSQL: processing"]
    Processing --> Index["Index exact file_id in Qdrant"]
    Index -- "success" --> Ready["PostgreSQL: ready"]
    Index -- "known failure" --> Cleanup["Remove exact-file points and row"]
    Ready --> Delete["PostgreSQL: deleting"]
    Delete --> Remove["Exact Qdrant cleanup"]
    Remove --> Gone["Remove PostgreSQL row"]
    class Upload client;
    class Processing,Index,Delete,Remove service;
    class Ready verified;
    class Cleanup caution;
    class Gone storage;
    classDef client fill:#2b3046,stroke:#89b4fa,stroke-width:1px,color:#cdd6f4;
    classDef service fill:#2c3642,stroke:#94e2d5,stroke-width:1px,color:#cdd6f4;
    classDef storage fill:#332e46,stroke:#cba6f7,stroke-width:1px,color:#cdd6f4;
    classDef verified fill:#2e363c,stroke:#a6e3a1,stroke-width:1px,color:#cdd6f4;
    classDef planned fill:#30323f,stroke:#b4befe,stroke-width:1px,color:#cdd6f4;
    classDef caution fill:#38362e,stroke:#f9e2af,stroke-width:1px,color:#cdd6f4;
    classDef denied fill:#39303d,stroke:#f38ba8,stroke-width:1px,color:#cdd6f4;
```

---

### Amendment 04 — `VERIFIED`; Stage 02 accepted default-bridge preservation exception

- `POST /folders/{folder_id}/ask` is the fifth folder operation. `AskRoute` authenticates once before parsing/disclosure; `FolderAskRequest` accepts one trimmed nonblank question and forbids extras; `FolderQuery` rejects every query selector.
- Resolve once with max_files=100; missing/foreign folders share 404; overflow is existing 409. Empty scope bypasses storage/embedding/Qdrant/provider/count; zero hits bypass provider/count. Use `retrieve_scoped(..., 12)` and canonical `bind` before provider creation.
- File and Folder share the native SSE emitter: answer, trusted eight-field citations, one done; post-commit error has no citations/done. Preserve exact scope fallbacks and request-owned cleanup, including disconnect. File default/range 5/1–20 and exact MatchValue remain unchanged.
- `GeminiFlashProvider.preflight` counts the exact assembled Unicode input/model before SSE/generation. Default 12,000 is approved and forwarded through Compose/private `.env`. Excess returns approved 413 `GENERATION_INPUT_LIMIT_EXCEEDED`; count failure returns sanitized 502. No clipping or heuristic. Boundary-test evidence: [PLAN_01 CONTEXT](../prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01_CONTEXT.md).
- Amendment 04 is `VERIFIED` with its recorded default-bridge exception; PLAN_01 integrated acceptance is `VERIFIED` under Amendment 05. Sample provider-count measurements and test reports are in [PLAN_01 CONTEXT](../prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01_CONTEXT.md); they do not establish universal provider parity.

---

## 8. SECURITY & TRUST BOUNDARIES

Logging should support debugging/evaluation without leaking content.

At the relevant pipeline stages, log chunk count, embedding dimension, retrieval top-k scores, and generation token usage. These required diagnostics preserve the existing debugging baseline.

Safe examples when relevant:

- file_id;
- chunk count;
- embedding dimension;
- retrieval top_k;
- retrieval scores;
- durations;
- generation token usage;
- safe failure code/category.

Do not log:

- API keys;
- passwords or password hashes;
- OTPs;
- raw access/refresh tokens or refresh-token hashes;
- full sensitive source documents;
- unnecessary PII;
- full user questions unless an approved debugging policy explicitly permits it;
- generated answers by default;
- citation excerpts by default;
- raw provider request/response/error bodies.

Security boundaries:

- uploads are untrusted input;
- validate at trust boundaries;
- enforce retrieval scope server-side;
- never let the LLM decide authorization/scope;
- preserve CORS as browser-origin policy, not authentication;
- authentication does not replace owner authorization;
- client route state never establishes ownership;
- do not leak out-of-scope retrieval context.

### Non-Delegable Trust Decisions

- Treat uploaded bytes, browser IDs and model output as untrusted.
- Validate authorization server-side at request start, before retrieval and generation; use only the captured authorized scope thereafter.
- Preserve redaction and no-secret/no-content logging rules even in test output.
- Authentication uses the validated server dependency, never a browser-provided owner claim.

---

## 9. SCOPE & ARCHITECTURE GOVERNANCE

### Always Do

- Read root AGENTS, server AGENTS and the RAG skill for pipeline changes.
- Keep canonical ownership/readiness in PostgreSQL before all retrieval/generation.
- Preserve established configuration, error, runtime, provider, Qdrant and transaction boundaries.
- Retain File Ask endpoint, request validation, exact-file filter, fallback, SSE lifecycle and the verified unified citation/index migration.
- Run task-proportional tests and record actual failures, not inferred results.

### Requires Approval

- New or changed backend dependencies, Python versions, service boundaries, caches/queues, environment and Docker topology; interpreter installation/removal and destructive environment cleanup require explicit scoped authority.
- PostgreSQL migrations or public API/DTO changes beyond the approved scope.
- Changes to the `LOCKED` unified citation DTO, request-local mapping, exact fallback sentences or request-start deletion policy.
- Changes to approved Folder `top_k`, scope and input-token ceilings; final Project RAG scope, latency/context limits and other material resource policies not yet approved.
- Changes to approved Project membership architecture, constraints and routes; detailed PLAN_02 and AMENDMENT approval before implementation; reconcile schema prerequisites before migration.
- Changes to providers, embeddings, model/query settings, chunking, Qdrant schema/indexes or RAG policies.
- Any auth/session ownership or lifecycle redesign.

### Prohibited

- Implement Folder/Project RAG before the corresponding approved AMENDMENT and verification stage.
- Globally search Qdrant and filter unauthorized points afterward.
- Let client/model-supplied IDs, metadata or instructions authorize access or citations.
- Silently turn a Qdrant/embedding/LLM failure into insufficient-context success.
- Create duplicate runtime clients/provider initialization paths per request.
- Modify the verified File Ask backend behavior to simplify multi-file support without explicit supersession.
- Add original-file persistence, folder movement/deletion, entire-drive/depth UI or managed RAG without a new decision.
- Reset databases/collections or prune persistent/unrelated Docker resources during ordinary tests.

### Decision States

- `LOCKED`: approved; require user authorization to change.
- `PROVISIONAL`: recommended but unconfirmed.
- `OPEN`: blocks affected material implementation until approved.
- `SUPERSEDED`: prior contract replaced; preserve evidence/history.

---

## 10. GIT & REPOSITORY SAFETY

- Inherit all Git restrictions from [root AGENTS.md](../AGENTS.md).
- Inspect `git status` and diff before backend work; protect existing uncommitted changes.
- Do not commit, push, create/switch branches, reset, rewrite history or discard work without explicit authorization.
- Preserve PostgreSQL and Qdrant state; never reset databases, drop collections, delete volumes or broadly prune Docker as an incidental test step.
- Use the expected branch from the approved PLAN/AMENDMENT as a reference; inspect actual local Git state and never switch implicitly.
- Prefer `git diff --check` before completion; report all changed files.

---

## 11. VERIFICATION & ACCEPTANCE

Inherit root risk-based verification, Stage 01 STOP and independently authorized Stage 02 rules.

### Local Backend Checks

- Use the exact project interpreter from `server/` (`.venv/Scripts/python.exe` on Windows; `.venv/bin/python` on Linux). Before acceptance, verify `.python-version`, actual `sys.version_info`, installed pins/constraints and `python -m pip check`; fail on unexplained mismatch. For Amendments before runtime alignment, retain their historical environment qualifications.
- Use the applicable deterministic selection documented in the current PLAN MANUAL (test_01 and test_06 onward for PLAN_02, including configuration tests). Load only fake `.env.test` settings before imports and use the approved offline model flags. Do not treat `python -m tests.run` or real-model/extraction tests 02–05 as ordinary deterministic checks; inspect their effects and run only under applicable approval.
- Install requirements only within explicit scope using the selected interpreter and pinned inputs; do not change dependencies or model artifacts incidentally.
- Focus on changed authorization, request/stream, retrieval and citation tests; rerun the relevant existing single-file suite.
- Never claim local in-memory SQLite/Qdrant checks establish real PostgreSQL or persistent Qdrant behavior.

### PLAN_01 Verification Boundaries

- **Scope:** two-owner, missing/foreign folder, root/sibling/descendant exclusion, readiness and empty-scope tests.
- **Retrieval:** real Qdrant permitted-file filter before ranking; validate injected wrong-file/invalid payloads and bounded inputs.
- **Citations:** one eight-field DTO for File and Folder Ask; duplicate per-file chunk indexes across sources, request-local references, exact trusted metadata, unknown/malformed markers and deliberate File Ask migration regressions.
- **Streaming:** pre-stream auth/resource errors, provider bypass on empty evidence, exact File/Folder fallbacks, event order, disconnect cleanup, partial text/error handling and preserved File Ask lifecycle after citation migration.
- **Quality:** deterministic evaluation comparing k=5, 8, 12, source coverage, context use, retrieval latency; no invented optimum.
- **Concurrency:** new authorization excludes `deleting`/deleted files; already-authorized requests may continue. Test Qdrant cleanup races and new-scope exclusion; do not claim immediate in-flight revocation.
- **Real acceptance:** separately authorized packaged API, real PostgreSQL/Qdrant, production SPA/browser checks and exact synthetic fixture preservation.

### PLAN_02 Verification Boundaries

- **Migration:** verify fresh and predecessor-schema upgrades, native constraints, approved indexes and existing-row preservation; downgrade/re-upgrade only in a separately approved disposable database.
- **Ownership:** two-owner isolation, same-owner direct references, native rejection of invalid/cross-owner/dangling associations and privacy-safe authenticated HTTP errors.
- **Membership:** verify all approved CRUD and direct reference contracts, live canonical metadata, idempotence, independent overlapping references, file status eligibility and metadata-only Project timestamps.
- **Lifecycle/concurrency:** verify actual PostgreSQL cascades, normal Drive deletion and failed-upload compensation; use independent sessions, controlled synchronization and bounded test execution for competing attachments/removals and source/Project deletion. Mock/SQLite results do not establish PostgreSQL integrity or lock behavior.
- **HTTP:** verify all 11 approved Project operations (30 total), strict request validation, response schemas, status/error contracts and actual `PUT` CORS preflight; preserve the 19 inherited operation contracts and the exact approved D-AM03.07/D-AM03.08 schema deltas.
- **Regressions and preservation:** use relevant packaged backend, real PostgreSQL/Qdrant lifecycle, actual HTTP and deterministic File/Folder Ask regressions under separate Stage 02 approval. Inventory and exactly clean isolated synthetic fixtures, preserving existing rows/points/resources except explicitly approved additive changes. No Project browser workflow or live Gemini calls are required for PLAN_02; Project RAG and browser acceptance belong to PLAN_03/04 respectively.
- **Closure:** independently reconcile the approved PLAN_02 acceptance criteria in CONTEXT/MANUAL; do not infer verification from earlier AMENDMENTS, source inspection or historical acceptance exceptions.

### Amendment 04 Runtime Re-acceptance — VERIFIED

- Stage 01: establish selected runtime, clean local environment, exact dependency pins/constraints and compatibility fixes; run full applicable local deterministic regressions, tooling tests, typing, syntax, inventory and diff checks. Record actual results and STOP for human review.
- Stage 02: under fresh approval, rebuild the server using the reviewed dependency inputs, reconstruct only the confirmed absent Atlas infrastructure, and explicitly apply existing migrations through `0003_projects` to the fresh normal PostgreSQL database. Verify eight application tables, compatible 1024-dimensional cosine Qdrant configuration and exact new baseline. Never auto-migrate at startup, restore old data or drop a normal database for reversal testing.
- Execute fresh applicable Amendment 01 persistence (fresh/predecessor/reversal, native FK/unique/cascade integrity), Amendment 02 CRUD/auth/locking and Amendment 03 membership/auth/CORS/six native concurrency probes on the new environment. Use authorized disposable databases within the existing PostgreSQL service for migration reversal/recovery checks, independent real PostgreSQL sessions for lock evidence and ledgered fixtures for actual HTTP. Do not copy historical test counts or recreate historical temporary servers. Keep lifecycle/concurrency integration and independent PLAN closure in subsequent workstreams.
- Because runtime and ML dependencies change, require bounded real document extraction/OCR, BGE-M3 loading/embedding, 1024-dimensional vector output and real Qdrant compatibility, plus applicable auth/Drive/File/Folder Ask, fallback, citations and SSE regression checks. Preserve supported formats, approved model/configuration and security contracts. Distinguish real execution from deterministic provider injection; no live Gemini spending without separate authority.
- Require exact production package/source/dependency-input parity, matching runtime/installed graph, complete fixture cleanup, healthy retained services and final promotion evidence before Amendment 04 becomes `VERIFIED`. Amendments 01–03 retain their historical dispositions; fresh verification is separately recorded.

### Docker & Data Safety

- Follow root AGENTS §11 **Stage 02 — Retained Candidate Deployment** and **Preservation & Material STOP Conditions**. These prospectively supersede prior disposable-server and post-acceptance replacement workflows, not their recorded historical results. Fresh Stage 02 approval remains mandatory.
- Root `compose.yml` defines `atlas`; use `--env-file server/.env -f compose.yml` from repository root. Use an explicit configurable server image reference that defaults to `atlas-server:latest`; do not overwrite latest during candidate build. Use `atlas-server:phase-<NN>-plan-<NN>-am-<NN>` for the reviewed Amendment image.
- Preserve the previous latest image/configuration for rollback where present. Build the reviewed Dockerfile with the exact Python patch, approved pinned packages, existing CPU/model configuration and available cache; record base/image IDs and resolved build inputs. Reuse healthy PostgreSQL/Qdrant services and volumes unless fresh provisioning is specifically authorized. Necessary package/model downloads require approved scope; no silent version substitution.
- Start the candidate as the canonical Compose `server` (`atlas-server-1`) using the approved production configuration and actual PostgreSQL/Qdrant. Verify real target identity, health, immutable source/package parity and runtime/dependency parity. Use that actual container for all required packaged and native acceptance; no disposable server/datastore containers, application-source mounts or mutation of its production dependencies. For deterministic tests isolate settings and test-only tools within the candidate and prevent live writes/provider calls; prove the test interpreter uses the accepted production graph.
- After all mandatory gates, recovery checks and exact fixture cleanup pass, retag the accepted image ID as `atlas-server:latest`; retain the exact tested server container and datastore attachments. Verify the same container ID before/after; no rebuild, restart or recreation solely for tag promotion. Document Compose reuse/start/stop commands that do not recreate the server because its original image-reference metadata differs from latest. Safely remove only approved obsolete references after promotion; if old/new IDs match, remove only redundant tags.
- Preserve canonical PostgreSQL rows/schema/roles, Qdrant state/configuration, retained volumes, effective service/network configuration and shared resources except explicitly authorized changes. Capture baselines and required recovery assets; clean only ledger-owned fixtures. Mutable Docker accounting/ExecIDs/bridge observations follow the root policy, not byte-for-byte metadata equality; record literal discrepancies and never infer a cause. Keep Lightning and unrelated projects untouched. No incidental `down -v`, database reset, collection deletion, force removal or global/image/cache pruning.
- For a confirmed fresh install without a prior latest or volumes, record the absence and authorized initialization instead of inventing rollback/preservation evidence. Owner-reported deletion is not further destructive permission. Record historical exceptions without transferring them automatically.

### Evidence

- Stage 01: record actual Python tests/static checks and diff review; STOP for human review.
- Stage 02: record actual interpreter/dependency inventories, image/container IDs, required HTTP/PostgreSQL/Qdrant/browser/provider results, exact fixture cleanup, accepted promotion and intended final service state. Store private artifacts under `.evidence/` and preserve literal failed/unrun checks.
- `git diff --check` before completion; blocked checks remain unverified, not silently accepted.

---

## 12. STANDARD ENGINEERING WORKFLOW

### Before Implementation

1. Read root AGENTS, this file and the approved PLAN/AMENDMENT; read the RAG skill for retrieval, grounding or citations.
2. Inspect current branch/status/diff, targeted server source/tests, latest relevant CONTEXT and MANUAL.
3. Confirm API/error/DTO, scope, provider, schema and resource-lifecycle impacts.
4. Escalate `OPEN`/`LOCKED` conflicts rather than silently letting Codex decide them.

### During Implementation

- Implement one cohesive AMENDMENT; keep HTTP routers thin and ownership/trust logic in backend services.
- Preserve prepared runtime, clean session/stream closure, canonical deletion compensation and verified File/Folder Ask behavior, including the unified citation/index contract.
- Keep multi-file filter authorization separate from Qdrant storage/query plumbing; PLAN_02 implements only approved Project persistence/management contracts, not Project scope resolution or Ask.
- No unapproved migration, Docker action, destructive cleanup, branch operation, commit or push.

### Verification & Completion

- Stage 01: local deterministic regressions, static/package checks and `git diff --check`; update CONTEXT/MANUAL; STOP for review.
- Stage 02: fresh approval before packaged/real DB/Qdrant/HTTP/browser/provider checks; use the retained candidate deployment contract, inventory and clean exact fixtures, promote only after mandatory acceptance, and retain the tested container.
- Report exact executed commands, failures, remaining unverified gates and status (`PENDING`, `BUILDING`, `IMPLEMENTED`, `VERIFIED`).

---

## 13. MCP USAGE GUIDELINES

These MCPs are configured for Codex CLI but must be checked for availability in the active execution. Root [MCP policy](../AGENTS.md) governs consent, safety, minimal use and evidence recording.

| MCP               | Server Relevance                                                             | Use Only When                                                                             |
| ----------------- | ---------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| `context7`        | Version-specific FastAPI, Pydantic, SQLAlchemy, Docker or SDK documentation. | Current repo/dependency docs leave an implementation-critical API uncertainty.            |
| `playwright`      | Cross-boundary browser acceptance.                                           | An approved server/client integration check requires actual browser behavior.             |
| `chrome-devtools` | Targeted cookie/CORS/network diagnostics.                                    | A concrete browser/server integration defect cannot be verified through HTTP tests alone. |

- Prefer focused server unit, packaged regression and live HTTP tests over browser MCPs for backend-only work.
- Do not treat MCP output as permission to alter LOCKED architecture.
- Do not capture credentials, cookies, JWTs, OTPs, source content or secret settings in recordings, logs or evidence.
- Use only authorized test data; never reset external application/database state for convenience.
- Record significant observed results in Codex-owned CONTEXT and identify unavailable MCP checks.

---

## 14. COMMANDS & TOOLING

Run from `server/` using the exact approved project interpreter (Windows examples; use `.venv/bin/python` on Linux):

```powershell
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -m pip check
```

- Install pinned app/test requirements and the applicable resolved constraints only during approved setup/change scope. Use the actual installation commands in MANUAL; do not run an unconstrained generic install or global pip.
- Run the documented deterministic test selection with fake settings/offline flags. `python -m tests.run` is an opt-in real-model/extraction runner, not the default local verification command.
- Run Docker commands from repository root only after Stage 02 approval. For read-only status and ordinary reuse of an already accepted, existing service, use:

```bash
docker compose --env-file server/.env -f compose.yml ps
docker compose --env-file server/.env -f compose.yml start server
```

- `start` reuses an existing container; it does not build or create one. Verify datastore readiness first. For candidate build/create, explicit migrations, acceptance and promotion, use the approved Amendment and reproducible MANUAL commands. Do not use generic `up`/`--force-recreate` after promotion merely to change a tag reference.
- Use the project `.venv` interpreter for local debugging and static checks. Exact command paths, selected pins and constraints remain implementation evidence, not facts established by this planning document.

---

## 15. EXPLAIN-BACK REQUIREMENT

For non-trivial server work, report:

- files changed and each responsibility;
- affected backend/RAG stage;
- request/resource/data flow;
- architecture boundaries reused;
- error/failure behavior;
- lifecycle/cleanup behavior where relevant;
- focused/full test commands and exact results;
- Docker/runtime verification actually performed;
- security/logging considerations;
- remaining unverified backend scope.

For RAG work, explain how the change conforms to the detailed RAG skill rather than restating the entire skill.
