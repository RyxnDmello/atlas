# PHASE_03_PLAN_02 — Projects Foundation & Membership

Amendment 04 is `VERIFIED`; fresh Stage 02 functional acceptance, same-container promotion and corrected final audit passed. Exact runtime/package/source/model parity and the literal final harness failure are recorded in [CONTEXT](PHASE_03_PLAN_02_CONTEXT.md). Original criteria and historical Amendments 01–03 remain unchanged.

| Field                  | PLAN Contract                                                                                      |
| ---------------------- | -------------------------------------------------------------------------------------------------- |
| PHASE                  | [PHASE_03 — Folder & Project RAG](../PHASE_03.md)                                                  |
| PLAN                   | `PHASE_03_PLAN_02 — Projects Foundation & Membership`                                              |
| PLAN Status            | `VERIFIED` — Amendments 01–06 and all26 original PLAN criteria independently accepted              |
| Verified Prerequisites | PHASE_01 single-file RAG; PHASE_02 authenticated Drive; PHASE_03_PLAN_01 single-level Folder RAG   |
| Primary Outcome        | Authenticated Project CRUD and direct file/folder membership with verified relational integrity    |
| Canonical Authority    | PostgreSQL identity, ownership, Projects, direct memberships, Drive metadata and file lifecycle    |
| Retrieval Authority    | Preserve verified File/Folder RAG; no Project retrieval in this PLAN                               |
| Delivery Model         | Six cohesive capability workstreams; actual AMENDMENT IDs assigned chronologically when authorized |
| Execution Gate         | Approved focused AMENDMENT; Stage 01 local checks; separate approval for Stage 02/live checks      |

- **Role:** This PLAN defines the approved architectural destination, technical contracts, delivery boundaries and acceptance for PLAN_02. It is not an execution record or implementation authorization.
- **Instructions:** [Root AGENTS](../../../AGENTS.md) · [Server AGENTS](../../../server/AGENTS.md) · [Client AGENTS](../../../client/AGENTS.md) for client regressions · [RAG SKILL](../../../.agents/skills/rag/SKILL.md) for affected RAG regressions, not primary Project CRUD guidance.
- **Predecessor:** [PHASE_03_PLAN_01](../PLAN_01/PHASE_03_PLAN_01.md) is `VERIFIED`; PHASE_03 remains `BUILDING`.
- **Later PLANS:** PLAN_03 owns recursive live Project scope and Project Ask; PLAN_04 owns Projects UI and PHASE-wide acceptance. Both remain `PENDING`.
- **Architecture:** Discussions 01–05 and 07 approved; Discussion 06 scalability enhancements deferred. Amendment 01 approves the File composite uniqueness correction; source and installed predecessor evidence agree (Section 5).
- **Evidence:** Actual changes, checks, failures and reproduction belong to Codex-owned `PHASE_03_PLAN_02_CONTEXT.md` and `PHASE_03_PLAN_02_MANUAL.md`, created at their proper authorized lifecycle stages.

---

## 1. PLAN Objective & Completion Boundary

**Objective:** Establish an authenticated, canonical Project domain in PostgreSQL, allowing users to manage independent Projects and reference existing owned Drive files/folders without copying or relocating resources.

### Required End State

- **Project Persistence:** Independent, single-owner Projects with stable UUIDs, name, optional description and metadata timestamps.
- **Project CRUD:** Create, list, inspect, update and delete owned Projects through authenticated APIs.
- **Direct Membership:** Add, list and remove explicit file/folder UUID references through separate typed relations.
- **Relational Integrity:** Native uniqueness, same-owner composite foreign keys and database-managed association cleanup.
- **Live Metadata:** Resolve current canonical resource metadata, including file lifecycle status; never store metadata snapshots as membership truth.
- **Lifecycle:** Preserve existing Drive ingestion, deletion and compensation; remove direct references atomically when canonical rows are physically deleted.
- **Concurrency:** Idempotent membership mutations and predictable transaction ordering under competing requests.
- **Runtime Standardization:** One exact compatible Python patch locally and in Docker; latest applicable pinned dependency graph, clean local setup and reproducible retained-candidate deployment, with fresh applicable Amendments 01–03 evidence.
- **Acceptance:** Packaged backend, actual PostgreSQL, relevant real-store Drive lifecycle checks, actual HTTP and independent PLAN acceptance under separate approval gates.

### Completion Boundary

- PLAN_02 is **not complete** when only the schema exists, CRUD works in mocks, or membership endpoints have been registered.
- All 11 new operations, native relational constraints, lifecycle/concurrency contracts and applicable Section 14 criteria must pass at their stated evidence boundaries. The supporting runtime-standardization workstream must also be independently verified before lifecycle and integrated closure.
- PLAN_02 is `VERIFIED` after persistence, CRUD, direct membership, runtime standardization, lifecycle/concurrency and AM06 independent integrated acceptance. Exact evidence and qualifications belong to CONTEXT and separate sealed ledgers; code existence alone does not justify verification.
- Completion does **not** complete PHASE_03; PLAN_03 and PLAN_04 remain independent.

---

## 2. Verified Prerequisites & Authority

### Inherited Baseline

| Area        | Verified Behavior                                                              | PLAN_02 Treatment                                         |
| ----------- | ------------------------------------------------------------------------------ | --------------------------------------------------------- |
| Identity    | PostgreSQL users, JWT, refresh sessions and verified-user authorization        | Reuse existing authentication and privacy boundaries      |
| Drive       | Canonical file/folder UUIDs, ownership, hierarchy, metadata and lifecycle      | Reference existing resources; preserve all Drive behavior |
| Persistence | SQLAlchemy, PostgreSQL, explicit Alembic migrations through `0002_drive`       | Add Project relations; preserve canonical data/history    |
| File Ask    | Exact-file owner/ready gate; default k=5, allowed 1–20                         | Preserve endpoint, retrieval, fallback and SSE            |
| Folder Ask  | Immediate owned ready files; global k=12; maximum 100 eligible files           | Preserve scope, limits, fallback and SSE                  |
| RAG         | Docling, BGE-M3 1024-d dense, Qdrant cosine, Gemini, eight-field citations     | No new indexing, retrieval, provenance or provider work   |
| Browser     | React/Vite/TanStack Router, eight canonical SPA routes, authenticated HTTP/SSE | Preserve; Project UI belongs to PLAN_04                   |
| Evidence    | PLAN_01 integrated acceptance and exact preservation; 19 backend operations    | Historical baseline; verify affected regressions          |

- PLAN_01 integrated acceptance is recorded in [PLAN_01 CONTEXT](../PLAN_01/PHASE_03_PLAN_01_CONTEXT.md); prior counts are not fresh PLAN_02 evidence.
- Its 30 Amendment criteria and 21 PLAN criteria were reconciled at their stated evidence boundaries. See [CONTEXT](../PLAN_01/PHASE_03_PLAN_01_CONTEXT.md) and [MANUAL](../PLAN_01/PHASE_03_PLAN_01_MANUAL.md).
- Historical Amendment 04 default Docker bridge comparison remains literally `FAILED`, with a narrowly accepted exception. Amendment 05 independently passed exact preservation.
- The earlier PHASE_02 builder-cache exception also remains historical. Neither exception grants a future waiver.
- These are recorded prior results, not PLAN_02 execution. No previous live-provider allowance carries forward.
- Expected implementation branch: `phase-03/plan-02`. Inspect actual local branch, status, history, diff and remote alignment before authorized work; no implicit branch operation.

### Documentation Alignment Prerequisite

| Governing Source | PLAN_02 Alignment                                                          |
| ---------------- | -------------------------------------------------------------------------- |
| Root AGENTS      | Global governance, milestone status and Project/Drive ownership boundary   |
| Server AGENTS    | Persistence, direct membership, lifecycle, HTTP and verification           |
| Client AGENTS    | Verified File/Folder client; no Project integration in PLAN_02/03          |
| RAG SKILL        | Preserve verified retrieval and provenance; no Project CRUD contract       |
| PHASE_03         | Approved Project architecture, PLAN responsibilities and 19 PHASE criteria |

- The prepared Project reference copies have been reconciled for PLAN_02. Their preparation is not evidence of repository integration.
- Inspect applicable repository instructions and report any discrepancy before implementation. Do not silently override existing `LOCKED` contracts.
- The approved prospective runtime/dependency, evidence and retained-candidate rules are owned by root/server AGENTS. The owner reports manual deletion of Atlas containers, images and volumes after Amendment 03; inspect the actual current environment before any fresh provisioning. Historical verified deployments are not evidence of currently running services. No host or Docker mutation is authorized by this specification.
- Keep exact PLAN_02 schema, DTO, API, transaction and acceptance requirements in this PLAN; avoid duplicating them across AGENTS/SKILL.
- Documentation approval does not authorize application changes. Reconcile repository documentation only with the appropriate scope authorization.
- Amendment 01 verified the approved File correction, packaged source and disposable native migration/integrity matrix with exact preservation. Amendment 02 separately approved and executed normal migration to `0003_projects` and server promotion/consolidation after native acceptance and recovery rehearsal. Amendment 02 is VERIFIED with an owner-approved bridge-ID preservation exception; the literal comparison remains FAILED.

---

## 3. Scope & Explicit Exclusions

### In Scope

- Canonical `projects`, `project_files` and `project_folders` models, registration, constraints and approved indexes.
- One additive `0003_projects` migration, subject to prerequisite reconciliation and explicit execution approval.
- Five authenticated Project CRUD and six direct membership operations.
- Request/response DTOs, sanitized structured errors and a narrow `PUT` CORS allow-list extension.
- Owner-scoped canonical metadata reads using SQL joins; no per-resource query loop.
- Idempotent additions/removals, lifecycle admission checks and targeted mutation locks.
- Database-managed cleanup for Project deletion, normal canonical file deletion and failed-upload compensation.
- Native PostgreSQL integrity/concurrency evidence, packaged/API checks, relevant regressions and exact preservation.
- Approved supporting runtime standardization: exact Python parity, pinned app/test dependencies and transitive constraints, fresh local environment, narrowly justified compatibility corrections, fresh Atlas installation and retained-candidate acceptance. No new Project product behavior, model or retrieval policy.

### Explicit Exclusions

| Capability                                                                | PLAN_02 Boundary                                            |
| ------------------------------------------------------------------------- | ----------------------------------------------------------- |
| Recursive folder expansion, effective ready-file set and Project Ask      | PLAN_03                                                     |
| Project overview, membership selector, Project chat and SPA routes/hooks  | PLAN_04                                                     |
| Pagination, cursor tokens, quotas, counts, advanced sorting/filtering     | Deferred until advanced MVP; no fixed collection limit here |
| Caching, performance benchmarking or speculative query optimization       | Deferred; retain essential relational indexes and joins     |
| Batch membership mutations, hierarchy snapshots or descendant persistence | Not required                                                |
| Project embedding/reindexing, new Qdrant collection/payload membership    | Excluded; PostgreSQL owns references                        |
| New retrieval tuning, hybrid/rerank, provider/prompt/citation changes     | Not authorized                                              |
| Folder deletion, file/folder movement, sharing, teams or ACLs             | Outside approved PHASE_03 scope                             |
| Persistent originals, preview/download, versioning, trash/restore         | Outside approved PHASE_03 scope                             |
| Entire-drive Ask, arbitrary file-ID scope, persistent conversation memory | Outside PLAN_02                                             |
| Redis, workers, custom triggers, event bus, new framework or microservice | Not authorized                                              |

---

## 4. Architecture & Ownership Boundaries

### Data Flow

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#1e1e2e', 'primaryColor': '#45475a', 'primaryTextColor': '#cdd6f4', 'primaryBorderColor': '#89b4fa', 'lineColor': '#a6adc8', 'secondaryColor': '#313244', 'tertiaryColor': '#181825', 'fontFamily': 'Inter, sans-serif'}}}%%
flowchart TD
    Caller["Authenticated API Caller"] --> API["Project CRUD / Membership API"]
    API --> Auth["Verified User + Validated Input"]
    Auth --> Domain["Owner-Scoped Project Domain"]
    Domain --> PG[("PostgreSQL Projects + Direct References")]
    PG --> Drive[("Canonical Users / Files / Folders")]
    PG --> Result["Project / Live Membership DTO"]
    Result --> Caller
    Domain -.->|missing or foreign| Deny["Privacy-Safe 404"]
    Domain -.->|deleting on attachment| Conflict["409 FILE_DELETING"]
    PG -.-> Future["PLAN_03 — Authorized Recursive Scope"]
    Future -.-> Retrieval["Verified RAG Foundation"]
    class Caller client;
    class API,Domain,Result planned;
    class Auth service;
    class PG,Drive storage;
    class Retrieval verified;
    class Future planned;
    class Conflict caution;
    class Deny denied;
    classDef client fill:#2b3046,stroke:#89b4fa,stroke-width:1px,color:#cdd6f4;
    classDef service fill:#2c3642,stroke:#94e2d5,stroke-width:1px,color:#cdd6f4;
    classDef storage fill:#332e46,stroke:#cba6f7,stroke-width:1px,color:#cdd6f4;
    classDef verified fill:#2e363c,stroke:#a6e3a1,stroke-width:1px,color:#cdd6f4;
    classDef planned fill:#30323f,stroke:#b4befe,stroke-width:1px,color:#cdd6f4;
    classDef caution fill:#38362e,stroke:#f9e2af,stroke-width:1px,color:#cdd6f4;
    classDef denied fill:#39303d,stroke:#f38ba8,stroke-width:1px,color:#cdd6f4;
```

_Legend: Project components are planned, not implemented. Dotted future scope/retrieval connections belong to PLAN_03; PLAN_02 never invokes retrieval._

### Responsibility Map

| Owner                   | Responsibilities                                                     | MUST NOT Own                               |
| ----------------------- | -------------------------------------------------------------------- | ------------------------------------------ |
| FastAPI Router          | Authentication, validation, HTTP status, DTO/error integration       | Independent business or ownership policy   |
| Server Project Domain   | Owner checks, CRUD, membership rules, transaction/lock orchestration | Drive deletion orchestration, retrieval    |
| PostgreSQL              | Canonical identity, metadata, membership, FK/unique integrity        | Similarity ranking or model output         |
| Existing Drive Pipeline | Ingestion, readiness, rename, deletion, exact derived cleanup        | Project-specific cleanup orchestration     |
| Qdrant / RAG Pipeline   | Preserve verified derived index and File/Folder Ask                  | Project membership truth or authorization  |
| React/Vite Client       | Preserve existing Drive and Ask; future Project consumption          | Server authorization or speculative routes |

- Follow existing `routers/`, `pipeline/`, `models/postgres/`, `schemas/` and `errors/` conventions.
- Register models, router and error codes through existing application wiring. Keep transport thin and domain operations explicit.
- Exact file decomposition is selected in the authorized AMENDMENT within these boundaries; do not introduce a new service framework.

### Architecture Invariants

- Project identity is independent of Drive location. A Project is **not** a folder or special Drive node.
- Store only direct reference intent; do not copy bytes, chunks, vectors, metadata snapshots or descendant associations.
- Same resource may belong to multiple Projects. File and folder references remain independently meaningful even when they overlap.
- Server owns identity and authorization; database enforces ownership consistency as a second line of defense.
- Membership changes do not alter the canonical file/folder, Project metadata timestamps or Qdrant state.
- Project/source deletion cascades only to association rows; never into unrelated parent resources.

---

## 5. Canonical Project Persistence & Relational Integrity

### Tables & Keys

**`projects`**

| Column        | PostgreSQL Type | Constraint / Meaning                      |
| ------------- | --------------- | ----------------------------------------- |
| `id`          | UUID            | Primary key; server-generated, immutable  |
| `owner_id`    | UUID            | NOT NULL; FK to `users.id`, immutable     |
| `name`        | TEXT            | NOT NULL; duplicate display names allowed |
| `description` | TEXT            | Nullable                                  |
| `created_at`  | TIMESTAMPTZ     | NOT NULL; server assigned                 |
| `updated_at`  | TIMESTAMPTZ     | NOT NULL; Project metadata changes only   |

- No parent, location, ingestion status, sharing or persistent conversation fields.
- Add `UNIQUE (id, owner_id)` for membership foreign-key targets. Project-to-User FK uses `ON DELETE RESTRICT`.
- Empty Projects are valid. No unique name constraint or fixed per-user quota.

**`project_files` / `project_folders`**

| Column       | `project_files`                        | `project_folders`                        |
| ------------ | -------------------------------------- | ---------------------------------------- |
| `project_id` | UUID, NOT NULL, PK component           | UUID, NOT NULL, PK component             |
| Resource ID  | `file_id` UUID, NOT NULL, PK component | `folder_id` UUID, NOT NULL, PK component |
| `owner_id`   | UUID, NOT NULL                         | UUID, NOT NULL                           |
| `created_at` | TIMESTAMPTZ, NOT NULL                  | TIMESTAMPTZ, NOT NULL                    |

- Primary keys: `(project_id, file_id)` and `(project_id, folder_id)` respectively.
- No independent membership UUID, nullable resource ID, polymorphic discriminator or membership `updated_at`.
- Server assigns attachment timestamps using existing timezone-aware timestamp conventions.
- Duplicate eligible attachment preserves its original `created_at`; removal followed by reattachment creates a new association timestamp.

| Foreign Key — Referencing Columns       | Referenced Columns       | ON DELETE  |
| --------------------------------------- | ------------------------ | ---------- |
| `projects(owner_id)`                    | `users(id)`              | `RESTRICT` |
| `project_files(project_id, owner_id)`   | `projects(id, owner_id)` | `CASCADE`  |
| `project_files(file_id, owner_id)`      | `files(id, owner_id)`    | `CASCADE`  |
| `project_folders(project_id, owner_id)` | `projects(id, owner_id)` | `CASCADE`  |
| `project_folders(folder_id, owner_id)`  | `folders(id, owner_id)`  | `CASCADE`  |

- Every membership must connect one existing Project to one existing resource owned by the same user.
- Owner consistency must hold at commit, even for direct database writes that bypass application authorization.
- Preserve all existing User/Drive foreign keys, including folder adjacency and file location restrictions.
- Folder-reference cascading defines referential integrity only; it does not authorize folder deletion.

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#1e1e2e', 'primaryColor': '#45475a', 'primaryTextColor': '#cdd6f4', 'primaryBorderColor': '#89b4fa', 'lineColor': '#a6adc8', 'secondaryColor': '#313244', 'tertiaryColor': '#181825', 'fontFamily': 'Inter, sans-serif'}}}%%
flowchart TD
    User["users — id"] -->|1:N / RESTRICT| Project["projects — id, owner_id"]
    User -->|1:N| Files["files — id, owner_id"]
    User -->|1:N| Folders["folders — id, owner_id"]
    Project -->|1:N / CASCADE| PF["project_files — project_id, file_id, owner_id"]
    Project -->|1:N / CASCADE| PD["project_folders — project_id, folder_id, owner_id"]
    Files -->|1:N / CASCADE| PF
    Folders -->|1:N / CASCADE| PD
    class User,Files,Folders verified;
    class Project,PF,PD planned;
    classDef client fill:#2b3046,stroke:#89b4fa,stroke-width:1px,color:#cdd6f4;
    classDef service fill:#2c3642,stroke:#94e2d5,stroke-width:1px,color:#cdd6f4;
    classDef storage fill:#332e46,stroke:#cba6f7,stroke-width:1px,color:#cdd6f4;
    classDef verified fill:#2e363c,stroke:#a6e3a1,stroke-width:1px,color:#cdd6f4;
    classDef planned fill:#30323f,stroke:#b4befe,stroke-width:1px,color:#cdd6f4;
    classDef caution fill:#38362e,stroke:#f9e2af,stroke-width:1px,color:#cdd6f4;
    classDef denied fill:#39303d,stroke:#f38ba8,stroke-width:1px,color:#cdd6f4;
```

_Logical FK relationships relevant to Projects; existing Drive adjacency/location FKs are omitted for readability. CASCADE direction is parent → association, never association → canonical resource._

### Migration & Constraint Prerequisite

| Item                    | Approved Destination                                                                                  |
| ----------------------- | ----------------------------------------------------------------------------------------------------- |
| Migration Chain         | `0001_identity` → `0002_drive` → `0003_projects` (source and historically verified normal deployment) |
| New Schema              | Three Project tables, File composite unique target and approved indexes                               |
| Application Table Count | Five before → eight after implementation; excludes Alembic version table                              |
| Migration History       | Preserve existing revisions unchanged                                                                 |
| Execution               | Explicit, separately approved; no automatic startup migration                                         |
| Rollback Verification   | Downgrade/re-upgrade in a separately approved disposable database only                                |
| Data Preservation       | All existing canonical rows and Qdrant state preserved                                                |

- **Blocking Schema Prerequisite:** PostgreSQL requires a suitable referenced uniqueness guarantee for each composite foreign key.
- Amendment 01 preflight confirms the valid, non-deferrable `uq_folders_id_owner_id` target in local source, predecessor history and installed PostgreSQL. All three lack the corresponding File target at `0002_drive`; see CONTEXT for catalog evidence.
- Before migration implementation, inspect actual local models, Alembic revision history and authorized installed-schema evidence. Verify both constraints and suitable unique indexes; a UUID primary key alone is not the required composite FK target.
- **Approved correction:** Add `uq_files_id_owner_id` over `(id, owner_id)` in File metadata and `0003_projects` before dependent memberships. Remove it on downgrade only after its dependent FKs. Preserve the File PK and all existing indexes/behavior; no duplicate supporting index or predecessor edit. Unexpected drift requires owner resolution, not conditional DDL.
- Read-only installed PostgreSQL inspection requires the applicable explicit live-access approval or user-provided authoritative evidence; no migration or database mutation is authorized by this PLAN.
- Verify fresh install and predecessor upgrade produce consistent ORM/DDL metadata. An existing runtime-only constraint is not proof that a fresh migration works.
- Use deterministic existing constraint/index naming conventions; any necessary additional material schema decision remains user-controlled.

---

## 6. Authenticated Project Management

### Request & Response Contracts

| DTO                   | Fields / Shape                                           |
| --------------------- | -------------------------------------------------------- |
| `ProjectCreate`       | Required `name`; optional nullable `description`         |
| `ProjectPatch`        | Supplied subset of `name`, `description`; nonempty patch |
| `ProjectResponse`     | `id`, `name`, `description`, `created_at`, `updated_at`  |
| `ProjectListResponse` | `{ "projects": [ProjectResponse, ...] }`                 |

```json
{
  "name": "Atlas Development",
  "description": "Architecture and engineering documentation"
}
```

```json
{
  "id": "aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa",
  "name": "Atlas Development",
  "description": "Architecture and engineering documentation",
  "created_at": "2026-12-02T10:00:00Z",
  "updated_at": "2026-12-02T10:00:00Z"
}
```

_Synthetic request/response examples; `ProjectResponse` is the approved destination, not observed output._

| Input                                             | Required Behavior       |
| ------------------------------------------------- | ----------------------- |
| Name with leading/trailing whitespace             | Trim                    |
| Empty, whitespace-only or null name               | Reject                  |
| Omitted create description                        | Store null              |
| Blank or null description                         | Normalize to null       |
| Omitted patch description                         | Preserve existing value |
| Empty patch object                                | Reject                  |
| Unknown field / supplied owner, UUID or timestamp | Reject                  |

- Match the existing Folder schema conventions: trimmed nonempty name, nullable description, strict extra-field rejection and sanitized validation failures.
- Do not add field-specific maximum lengths beyond the existing approved conventions.
- Distinguish omitted patch fields from explicit null; only description may be cleared.
- No owner, membership arrays, counts, pagination metadata or RAG settings in `ProjectResponse`.

### CRUD Behavior

| Operation                         | Required Behavior                                                    |
| --------------------------------- | -------------------------------------------------------------------- |
| Create                            | Server-generated UUID, authenticated owner, initial timestamps; 201  |
| List                              | Only owned Projects; empty list valid; 200                           |
| Inspect                           | Owned Project metadata only; 200                                     |
| Patch                             | Supplied metadata only; preserve identity, owner and references; 200 |
| Delete                            | Hard-delete owned Project and its associations only; 204             |
| Repeat Delete / Missing / Foreign | Same `PROJECT_NOT_FOUND` 404 after authentication                    |

- `updated_at` follows existing Folder metadata patch behavior; it is not an aggregate membership/activity timestamp.
- Adding/removing references, canonical source renaming or cascade cleanup does not modify Project metadata timestamps.
- Project deletion is independent of the Drive deletion pipeline. Preserve canonical resources and other Projects, even when they reference the same resource.
- Return mutation success only after the transaction commits. No client-supplied owner or metadata snapshot is authoritative.

---

## 7. Direct Membership & Canonical Metadata

### Typed Membership Contracts

| DTO                         | Exact Shape / Composition                           |
| --------------------------- | --------------------------------------------------- |
| `ProjectFileResponse`       | `created_at` (attachment), `file: FileResponse`     |
| `ProjectFolderResponse`     | `created_at` (attachment), `folder: FolderResponse` |
| `ProjectFileListResponse`   | `{ "files": [ProjectFileResponse, ...] }`           |
| `ProjectFolderListResponse` | `{ "folders": [ProjectFolderResponse, ...] }`       |

```json
{
  "created_at": "2026-12-02T12:00:00Z",
  "file": {
    "id": "11111111-1111-4111-8111-111111111111",
    "name": "Architecture",
    "description": null,
    "original_name": "architecture.pdf",
    "extension": "pdf",
    "size_bytes": 245760,
    "status": "ready",
    "folder_id": null,
    "created_at": "2026-12-01T09:00:00Z",
    "updated_at": "2026-12-01T09:01:00Z"
  }
}
```

```json
{
  "created_at": "2026-12-02T12:00:00Z",
  "folder": {
    "id": "22222222-2222-4222-8222-222222222222",
    "name": "Backend",
    "description": null,
    "parent_id": null,
    "created_at": "2026-12-01T09:00:00Z",
    "updated_at": "2026-12-01T09:00:00Z"
  }
}
```

_Synthetic membership items. The outer timestamp belongs to the association, not the referenced resource. Reuse existing canonical DTOs without altering their schemas._

### Membership Eligibility & Visibility

| Canonical Resource State   | New Attachment | Existing Membership Read | Future RAG Eligibility      |
| -------------------------- | -------------- | ------------------------ | --------------------------- |
| Owned `processing` File    | Allowed        | Current metadata visible | No                          |
| Owned `ready` File         | Allowed        | Current metadata visible | Yes, after authorization    |
| Owned `deleting` File      | Rejected       | Visible while row exists | No                          |
| Physically Deleted File    | Not found      | Absent                   | No                          |
| Existing Owned Folder      | Allowed        | Current metadata visible | Descendant resolution later |
| Missing / Foreign Resource | Not found      | No disclosure            | No                          |
| Logical Drive Root         | Excluded       | No stored root reference | No                          |

- Membership represents user intent; it is not readiness for retrieval.
- Any existing owned folder is eligible: empty, nested, top-level or already covered by another referenced folder.
- Do not check Qdrant or file-content availability when reading Project metadata. A retained `deleting` row remains visible; a physically deleted row and its direct references disappear.
- Rename preserves UUID identity and reference intent. Delete-and-reupload creates a new UUID; no automatic rebinding by name/path.
- Lists contain only stored direct associations, including overlapping file/folder references; never expand descendant folders into the response.

### Addition, Removal & Overlap

| Case                                      | Required Behavior                                          |
| ----------------------------------------- | ---------------------------------------------------------- |
| New Eligible Direct Reference             | Create exactly one association                             |
| Repeated Eligible Addition                | Success; preserve original association and timestamp       |
| Repeated Addition After `deleting`        | Reject; eligibility check precedes duplicate handling      |
| File Also Covered By Linked Folder        | Preserve explicit file and folder references independently |
| Same Resource In Different Projects       | Independent memberships                                    |
| Remove Existing Direct Reference          | Delete association only                                    |
| Remove Absent / Physically Deleted Target | Idempotent success after Project authorization             |
| Remove Last Reference                     | Project remains valid and empty                            |

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#1e1e2e', 'primaryColor': '#45475a', 'primaryTextColor': '#cdd6f4', 'primaryBorderColor': '#89b4fa', 'lineColor': '#a6adc8', 'secondaryColor': '#313244', 'tertiaryColor': '#181825', 'fontFamily': 'Inter, sans-serif'}}}%%
flowchart TD
    Project["Project — Atlas Development"] --> PF["Direct File Reference"]
    Project --> PD["Direct Folder Reference"]
    PF --> File["api.md"]
    PD --> Folder["Backend Folder"]
    Folder --> File
    Folder --> Other["database.md"]
    PF -.-> Union["PLAN_03 — Expand Folders + Combine UUIDs"]
    PD -.-> Union
    Union -.-> Ready["Owner / Ready Gate + Deduplication"]
    class Project,PF,PD,Union,Ready planned;
    class Folder,File,Other verified;
    classDef client fill:#2b3046,stroke:#89b4fa,stroke-width:1px,color:#cdd6f4;
    classDef service fill:#2c3642,stroke:#94e2d5,stroke-width:1px,color:#cdd6f4;
    classDef storage fill:#332e46,stroke:#cba6f7,stroke-width:1px,color:#cdd6f4;
    classDef verified fill:#2e363c,stroke:#a6e3a1,stroke-width:1px,color:#cdd6f4;
    classDef planned fill:#30323f,stroke:#b4befe,stroke-width:1px,color:#cdd6f4;
    classDef caution fill:#38362e,stroke:#f9e2af,stroke-width:1px,color:#cdd6f4;
    classDef denied fill:#39303d,stroke:#f38ba8,stroke-width:1px,color:#cdd6f4;
```

_Two stored associations, not two copies. PLAN_03 computes the effective deduplicated ready-file set at request start; PLAN_04 navigates the current canonical folder contents._

- Removing a direct file reference does not exclude that file from the future effective scope if a linked folder still contains it.
- Removal never deletes, moves, updates or marks the canonical source `deleting`.
- No special membership-not-found or duplicate-membership failure is required.

---

## 8. Public API, Validation & Error Contracts

### Route Inventory

| Method | Endpoint                                     | Successful Status | Response                    |
| ------ | -------------------------------------------- | ----------------- | --------------------------- |
| POST   | `/projects`                                  | 201               | `ProjectResponse`           |
| GET    | `/projects`                                  | 200               | `ProjectListResponse`       |
| GET    | `/projects/{project_id}`                     | 200               | `ProjectResponse`           |
| PATCH  | `/projects/{project_id}`                     | 200               | `ProjectResponse`           |
| DELETE | `/projects/{project_id}`                     | 204               | No Content                  |
| GET    | `/projects/{project_id}/files`               | 200               | `ProjectFileListResponse`   |
| PUT    | `/projects/{project_id}/files/{file_id}`     | 201 / 204         | Empty Body                  |
| DELETE | `/projects/{project_id}/files/{file_id}`     | 204               | No Content                  |
| GET    | `/projects/{project_id}/folders`             | 200               | `ProjectFolderListResponse` |
| PUT    | `/projects/{project_id}/folders/{folder_id}` | 201 / 204         | Empty Body                  |
| DELETE | `/projects/{project_id}/folders/{folder_id}` | 204               | No Content                  |

- **11 new application operations**: 5 CRUD + 3 file membership + 3 folder membership. Verified source and historical deployed total: 30, under Amendments 02/03 with their recorded dispositions. Re-establish the deployed inventory on the fresh standardized environment. Independent PLAN acceptance remains pending; see [CONTEXT](PHASE_03_PLAN_02_CONTEXT.md).
- No new Project Ask, combined membership-list endpoint, bulk mutation or membership resource-detail endpoint.
- Project detail returns metadata only; membership lists are independent collections.
- Existing File/Folder/Auth/System public contracts remain unchanged.

### Request Validation

- Every Project operation requires the existing authenticated verified user.
- Authenticate **before** disclosing path, query or body validation failures, using existing authenticated-route and `ValidationRoute` patterns.
- Use typed UUID path parameters and strict Project metadata requests as defined in Section 6.
- PUT/DELETE membership identity is fully specified by path parameters; no request body or client-supplied owner.
- Only Project creation and metadata patch accept JSON payloads. No new query selectors, pagination or sorting parameters; use existing strict query-validation conventions.
- Addition authorizes the Project first, then the target file/folder using the same authenticated owner; check file status before conflict handling.
- Removal authorizes the Project and deletes the matching owner-scoped association if present. Do not require an independently existing canonical resource.

### Success & Idempotency

| Operation                             | Success Contract                         |
| ------------------------------------- | ---------------------------------------- |
| New Membership PUT                    | `201 Created`, empty body                |
| Existing Eligible Membership PUT      | `204 No Content`, original row unchanged |
| Membership DELETE (Present Or Absent) | `204 No Content`                         |
| Project DELETE (Present)              | `204 No Content`                         |
| Project DELETE (Already Absent)       | `404 PROJECT_NOT_FOUND`                  |
| Empty Owned Collection                | `200 OK`, typed empty array envelope     |

- Use PUT because the caller already knows the complete identity of the desired relationship.
- Idempotency concerns persistent effect, not identical response codes. Concurrent eligible duplicate additions produce one `201` and one `204` when both succeed.
- Derive creation versus duplicate from the actual mutation outcome; never return a creation status for a conflict no-op.
- For removal, a nonexistent, deleted or foreign resource UUID with no association yields the same `204` after owned-Project authorization. Do not expose target existence.
- No content in 204 responses. Do not substitute an unrelated canonical resource DTO for a membership mutation response.

### Error & Transport Boundary

Amendment 02 D-AM02.01 supersedes the earlier Project-only unverified-account 403 entry: reuse protected-resource `current()` unchanged, including 401 for a valid token whose canonical user is missing or unverified. Login and other authentication-flow `403 VERIFICATION_REQUIRED` behavior remains unchanged.

| Condition                            | Application Code             | HTTP | State    |
| ------------------------------------ | ---------------------------- | ---- | -------- |
| Missing / Invalid Authentication     | `INVALID_ACCESS_TOKEN`       | 401  | Existing |
| Missing / Unverified Canonical User  | `INVALID_ACCESS_TOKEN`       | 401  | Existing |
| Missing / Foreign Project            | `PROJECT_NOT_FOUND`          | 404  | New      |
| Missing / Foreign File On Addition   | `FILE_NOT_FOUND`             | 404  | Existing |
| Missing / Foreign Folder On Addition | `FOLDER_NOT_FOUND`           | 404  | Existing |
| Owned Deleting File On Addition      | `FILE_DELETING`              | 409  | New      |
| Invalid Path / Body / Query          | `UNPROCESSABLE_ENTITY`       | 422  | Existing |
| PostgreSQL Operation Failure         | `POSTGRES_OPERATION_FAILED`  | 500  | Existing |
| PostgreSQL Connection Failure        | `POSTGRES_CONNECTION_FAILED` | 503  | Existing |

```json
{
  "error": "Project not found",
  "code": "PROJECT_NOT_FOUND"
}
```

```json
{
  "error": "File is being deleted",
  "code": "FILE_DELETING"
}
```

- Preserve established authentication failure categories and structured `{"error": "...", "code": "..."}` envelope. Missing/foreign identities remain privacy-equivalent.
- Add only the approved Project-not-found and deleting-file categories. `FILE_NOT_READY` remains the existing ready-only operation error, not the membership admission error.
- Preserve generic sanitized validation, database and unexpected-error handling. Do not expose submitted sensitive input, SQL, raw exception or constraint internals.
- Use ordinary HTTP/JSON for Project metadata and membership reads/writes; no SSE, generation fallback or provider dependency.
- Add `PUT` to the existing explicit CORS method allow-list in `server/app/core/cors.py`; retain POST/GET/PATCH/DELETE, configured origins, headers and credentials. Verify actual allowed-origin preflight and disallowed-origin behavior; CORS is not authorization.

---

## 9. Client Boundary, Navigation & Session Isolation

### Existing Routes & APIs

| Route / API                | PLAN_02 Treatment                                           |
| -------------------------- | ----------------------------------------------------------- |
| `/drive`                   | Preserve existing root browsing; no virtual root reference  |
| `/drive/:id`               | Preserve direct-child navigation and Folder Ask composer    |
| `/drive/:id/chat`          | Preserve verified Folder Chat                               |
| `/drive/file/:id/chat`     | Preserve sole canonical File Chat route                     |
| Old `/drive/file/:id`      | Remains unregistered; ordinary not-found, no redirect/alias |
| `GET /folders/{folder_id}` | Preserve canonical immediate contents                       |
| `GET /files/{file_id}`     | Preserve canonical file metadata in all lifecycle states    |
| Project Browser Routes     | Deferred to PLAN_04                                         |

### Future Project Navigation

```text
Project — Atlas Development
├── Backend/         [Direct Folder Reference]
│   ├── api.md       [Current Canonical Folder Content]
│   └── database.md  [Current Canonical Folder Content]
└── api.md           [Independent Direct File Reference]
```

| Future User Action                 | Existing / Planned API               |
| ---------------------------------- | ------------------------------------ |
| Open Project Metadata              | `GET /projects/{project_id}`         |
| Load Direct File References        | `GET /projects/{project_id}/files`   |
| Load Direct Folder References      | `GET /projects/{project_id}/folders` |
| Open Linked Folder / Nested Folder | Existing `GET /folders/{folder_id}`  |
| Inspect File                       | Existing `GET /files/{file_id}`      |

- Illustration only; Project navigation implementation belongs to PLAN_04.
- Current folder contents remain authoritative, even if a descendant is also directly linked to the Project.
- No Project-specific traversal API, copied folder tree or client-computed authorization scope is needed in PLAN_02.
- Future navigation reuses existing Drive read APIs; Project membership does not grant additional resource access.

### Client & State Ownership

- No new Project React routes, navigation entries, hooks, Zod DTOs, stores or UI scaffolding in PLAN_02/03.
- Preserve current TanStack Router, Axios ordinary HTTP, native fetch SSE, TanStack Query remote state and Zustand authentication.
- Preserve consume-once Folder Chat handoff, independent questions, no-replay behavior and visit/account-owned stream cancellation/retirement.
- No Project chat, persistent conversation history or model memory. Browser UI must not become an authorization boundary.
- Test relevant inherited client regressions as required; new Project browser acceptance belongs to PLAN_04.

---

## 10. Authorization, Concurrency & Lifecycle

### Transaction & Locking Policy — LOCKED

| Operation                        | Explicit Project Row Lock | Explicit Resource Row Lock                  |
| -------------------------------- | ------------------------- | ------------------------------------------- |
| List / Inspect / Membership Read | No                        | No                                          |
| Create Project                   | New row                   | None                                        |
| Patch / Delete Project           | Yes                       | None                                        |
| Add File Reference               | Yes                       | Yes — canonical file                        |
| Add Folder Reference             | Yes                       | No — owner lookup and native FK enforcement |
| Remove File / Folder Reference   | Yes                       | No                                          |

- Retain existing PostgreSQL isolation/session configuration and synchronous SQLAlchemy execution.
- Use one short transaction per mutation. Resolve ownership and acquire required locks in the same transaction.
- Lock acquisition order: **Project → Resource** where required. Reuse owner-scoped file `FOR UPDATE` semantics for lifecycle-sensitive admission.
- Project-row locking serializes Project mutations. Different Projects may proceed concurrently, subject to shared-resource/database contention.
- File lock ensures admission sees canonical state after a competing deletion/readiness transaction; FK existence/ownership checks alone do not enforce status.
- Check resource eligibility before duplicate handling. Use PostgreSQL `ON CONFLICT` on the approved membership composite PK, `DO NOTHING` for an existing eligible association.
- Roll back on failure and translate errors through existing sanitized contracts. Only acknowledge success after commit.
- No transaction spanning Qdrant cleanup, embedding, ingestion, Gemini or browser interaction. No distributed lock, custom trigger or background worker.

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#1e1e2e', 'primaryColor': '#45475a', 'primaryTextColor': '#cdd6f4', 'primaryBorderColor': '#89b4fa', 'lineColor': '#a6adc8', 'secondaryColor': '#313244', 'tertiaryColor': '#181825', 'fontFamily': 'Inter, sans-serif'}}}%%
flowchart TD
    Auth["Authenticate + Validate"] --> Begin["Begin Short PostgreSQL Transaction"]
    Begin --> Project["Resolve + Lock Owned Project"]
    Project --> File["Resolve + Lock Owned File"]
    File --> Status{"File Status?"}
    Status -->|processing / ready| Insert["INSERT ... ON CONFLICT DO NOTHING"]
    Insert --> Commit["Commit"]
    Commit --> Result["201 New / 204 Existing"]
    Project -.->|missing / foreign| Deny["Rollback + 404"]
    File -.->|missing / foreign| Deny
    Status -->|deleting| Conflict["Rollback + 409"]
    class Auth service;
    class Begin,Project,File,Status,Insert,Commit,Result planned;
    class Deny denied;
    class Conflict caution;
    classDef client fill:#2b3046,stroke:#89b4fa,stroke-width:1px,color:#cdd6f4;
    classDef service fill:#2c3642,stroke:#94e2d5,stroke-width:1px,color:#cdd6f4;
    classDef storage fill:#332e46,stroke:#cba6f7,stroke-width:1px,color:#cdd6f4;
    classDef verified fill:#2e363c,stroke:#a6e3a1,stroke-width:1px,color:#cdd6f4;
    classDef planned fill:#30323f,stroke:#b4befe,stroke-width:1px,color:#cdd6f4;
    classDef caution fill:#38362e,stroke:#f9e2af,stroke-width:1px,color:#cdd6f4;
    classDef denied fill:#39303d,stroke:#f38ba8,stroke-width:1px,color:#cdd6f4;
```

| Concurrent Case                        | Required Outcome                                               |
| -------------------------------------- | -------------------------------------------------------------- |
| Same Eligible Addition Twice           | Both succeed; exactly one association; original timestamp kept |
| Same Removal Twice                     | Both succeed after Project authorization; no association       |
| Add And Remove Within One Project      | Final state follows serialized transaction order               |
| Attach Before File `deleting` Commits  | Attachment may succeed; final canonical deletion cascades      |
| Attach After File `deleting` Commits   | Reject 409, including existing association                     |
| Attach After Canonical File Removal    | Reject privacy-safe file 404                                   |
| Attach Before Project Deletion         | Attachment may succeed; Project deletion removes it            |
| Attach After Project Deletion          | Reject privacy-safe Project 404                                |
| Rename Concurrent With Membership Read | Read current committed metadata; stable UUID reference         |
| Failed Upload Removes Canonical File   | All direct file memberships removed atomically                 |

### Security, Lifecycle & Isolation

- Every request independently resolves authenticated identity; never accept a client-supplied `owner_id` or trust Qdrant/model output for ownership.
- Authorize Project before exposing membership; authorize target on addition. Scope all reads/writes by canonical owner and IDs.
- Treat invalid cross-owner/dangling membership as an integrity failure; never bypass constraints, expose foreign metadata or silently accept a corrupt association.

| Drive Lifecycle Path                | Required Project Effect                                                             |
| ----------------------------------- | ----------------------------------------------------------------------------------- |
| File Created As `processing`        | Eligible for new attachment; visible but not eligible for Ask                       |
| Successful Ingestion Finalization   | Existing association persists; metadata shows `ready`                               |
| Drive Marks File `deleting`         | Existing references remain; reject new and repeated attachments                     |
| Qdrant Cleanup Fails                | Preserve existing recovery row and memberships; Drive owns retry                    |
| Normal Final Canonical Row Deletion | PostgreSQL cascades to all direct memberships atomically                            |
| Failed Upload Compensation          | Cascade when compensation physically removes canonical row                          |
| Incomplete Upload Compensation      | Retained recovery row retains existing references; no Project cleanup orchestration |

- Preserve `pipeline/files.py` normal deletion and `pipeline/upload.py` compensation contracts. The former commits `deleting`, performs exact Qdrant cleanup, then deletes the row; the latter retains recovery metadata until existing cleanup requirements permit removal.
- Database cascades must work for both ORM deletion and explicit SQL DELETE in compensation; no Project-owned vector cleanup or manual membership loop.
- Removing a Project or reference never calls the Drive deletion pipeline.
- Preserve request-start File/Folder Ask authorization: new requests exclude non-ready/deleted files; already-authorized in-flight requests may continue. No new pre-generation revalidation, polling, cancellation guarantee or lock held across streaming.
- Existing Qdrant-cleanup race: empty retrieval may yield canonical insufficient-context fallback; genuine failures remain errors. PLAN_03 inherits this trust model; it is not implemented here.

---

## 11. Query Boundaries & Resource Budgets

### Relational Access Policy

| Table             | Key / Index Columns       | Purpose                                   |
| ----------------- | ------------------------- | ----------------------------------------- |
| `files`           | `(id, owner_id)`          | Approved unique membership FK target      |
| `projects`        | `(id)`                    | Primary key                               |
| `projects`        | `(id, owner_id)`          | Unique composite FK target                |
| `project_files`   | `(project_id, file_id)`   | Composite PK; Project-scoped lookup       |
| `project_files`   | `(file_id, owner_id)`     | Reverse lookup and source cascade cleanup |
| `project_folders` | `(project_id, folder_id)` | Composite PK; Project-scoped lookup       |
| `project_folders` | `(folder_id, owner_id)`   | Reverse lookup and source cascade cleanup |

- Preserve approved indexes and existing canonical indexes. The approved File unique constraint supplies its own supporting index; do not duplicate it.
- Use owner-scoped SQL joins for membership lists and current metadata, not application-side authorization filtering or per-resource lazy loads.
- Membership read query count must remain bounded independently of collection size; avoid N+1 and distinguish an empty owned Project from a missing/foreign one.
- Use a coherent owner-checked read, without explicit read locks. No stale copied membership metadata, descendant recursion or RAG scope resolution.
- Return complete direct collections in typed envelopes. No silently truncated lists, page-size controls, cursor tokens or promised ordering contract beyond approved semantics.

### Deferred Scalability Evaluation

| Feature                           | PLAN_02 Policy                  |
| --------------------------------- | ------------------------------- |
| Project / Membership Quotas       | No fixed count quota introduced |
| Pagination / Cursors              | Deferred                        |
| Dedicated Pagination Indexes      | Deferred                        |
| Total Counts / Summary APIs       | Deferred                        |
| Advanced Sorting / Filtering      | Deferred                        |
| Backend Caching / Materialization | Deferred                        |
| Performance Benchmarks / Tuning   | Deferred                        |

- Align collection behavior with the existing unpaginated Drive MVP. Response size and query cost can grow with collection size; document this limitation.
- Evaluate Drive and Projects scalability holistically after the advanced MVP is operational, using measured workloads and separate approval.
- Fundamental ownership filtering, constraints, joins and reverse indexes are **not** deferred optimizations.

### Resource-Limit Semantics

- Preserve File Ask default k=5 and validated 1–20 range; Folder Ask global k=12 and maximum 100 eligible files, with 101 rejecting before embedding using HTTP 409 `FOLDER_SCOPE_LIMIT_EXCEEDED`.
- Preserve exact model input preflight, default 12,000 input tokens and existing 413 `GENERATION_INPUT_LIMIT_EXCEEDED` contract; no silent truncation.
- Folder Ask's numeric limits are not Project storage or API collection limits.
- Project Ask traversal bounds, effective eligible-file ceiling, global top-k, context budget, fallback and evaluation remain open for PLAN_03. Do not automatically inherit Folder Ask numbers.
- No new retrieval experiments, provider spending, Qdrant index/configuration changes or capacity claims for PLAN_02.

---

## 12. Delivery Workstreams & Dependencies

These are **six capability workstreams, not preassigned future AMENDMENT numbers or artifacts**. Actual focused AMENDMENT prompts are authored chronologically with user approval.

| Workstream                                       | Cohesive Deliverable                                                                                 | Exit Evidence                                                                                |
| ------------------------------------------------ | ---------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| Canonical Project Persistence                    | Models, composite keys/FKs, cascades, indexes, registration and migration                            | Local schema checks; approved real PostgreSQL upgrades/constraints                           |
| Authenticated Project CRUD                       | Five operations, DTOs, privacy, metadata rules and hard deletion                                     | Focused auth/CRUD tests; packaged and actual HTTP/database evidence                          |
| Direct Membership Management                     | Six operations, live metadata, eligibility, idempotency, locks and CORS                              | Membership tests; native PostgreSQL and HTTP acceptance                                      |
| Runtime Standardization & Deployment Reliability | Exact Python parity, pinned dependency graphs, clean local/fresh Docker setup and retained candidate | Fresh applicable Amendments 01–03 and affected runtime regressions; same-container promotion |
| Lifecycle & Concurrency Acceptance               | Existing deletion/compensation integration; controlled concurrent races                              | Real-store lifecycle evidence; independent PostgreSQL sessions                               |
| Integrated Acceptance & Closure                  | Full API/database workflow, regressions, exact preservation, documentation                           | All 26 PLAN criteria reconciled with actual evidence                                         |

- Persistence, CRUD and direct membership retain Amendments 01–03 verification and scoped dispositions. Runtime standardization (AM04), lifecycle/concurrency (AM05) and independent integrated closure (AM06) are `VERIFIED`; PLAN_02 is `VERIFIED`. See [CONTEXT](PHASE_03_PLAN_02_CONTEXT.md).
- Lifecycle/concurrency workstream is primarily verification; any corrections must target observed defects under approved scope.

### Dependency Rules

- Apply the approved File composite uniqueness correction using the reconciled Amendment 01 preflight; recheck target evidence before authorized migration execution.
- Establish and verify the canonical Project persistence foundation before exposing dependent CRUD.
- Verify Project ownership/CRUD before adding dependent direct membership operations.
- Complete membership semantics and narrow CORS extension before integrated lifecycle/HTTP acceptance.
- Complete and independently verify runtime standardization before the subsequent lifecycle/concurrency and integrated acceptance workstreams. Fresh Amendment 01–03 regression evidence does not replace the additional competing lifecycle cases or independent PLAN closure.
- Independently reconcile full PLAN acceptance after the capability workstreams; earlier verified Amendments do not automatically verify PLAN_02.
- No recursive Project resolver, Project Ask or client integration ahead of later PLANs.

### Runtime Standardization — Supporting Workstream (VERIFIED)

The detailed requirements belong to the approved Amendment 04. Stages 01 and 02 acceptance passed; actual runtime selections and native results belong to CONTEXT. The following retain the required contracts and boundaries.

| Area              | Required destination                                                                                                                                                                                                                          |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Python            | Latest jointly compatible stable CPython, identical exact major/minor/patch on Windows and Linux Docker; `server/.python-version` and exact Docker base patch with immutable digest recorded                                                  |
| Dependencies      | Latest applicable stable compatible graph; exact pins in `server/requirements.txt`, `server/tests/requirements.txt` and explicit Docker-installed inputs; controlled transitive constraints and justified platform-specific differences       |
| Local setup       | Preserve historical private evidence/backups outside `.venv`; delete Atlas `.venv`, remove obsolete standalone Python installations where safe, create a clean `.venv`, freshly install pinned dependencies and bind IDE/static tooling to it |
| Evidence          | Persistent ignored `server/.evidence/`, excluded from Docker context; checksum-verified relocation and documented historical path mapping before deleting the old environment                                                                 |
| RAG compatibility | Evaluate supported modern RapidOCR integration with ONNX Runtime; retain Docling/HybridChunker, BGE-M3 model/CPU policy, vector space, retrieval, provider and citation contracts                                                             |
| Deployment        | Implement root AGENTS §11 retained-candidate policy with explicit configurable Compose image reference and unchanged canonical server service                                                                                                 |

- Analyse official Python/package/image metadata, actual platform/ABI support, dependency compatibility, release changes and trusted distribution indexes. Attempt the newest stable jointly compatible target; the selected exact runtime and package pins are recorded in CONTEXT. Return material incompatibility or a required lower Python target for owner decision; no silent downgrade, dependency resolver bypass or incompatible wheel substitution.
- Preserve evidence/checksums and recovery assets before deleting `.venv`. Inventory other Python consumers, PATH/launcher entries and IDE configuration; retain only the selected standalone interpreter where safe. Never remove embedded/system-managed runtimes or disrupt unrelated projects. Deleting `.venv` removes its installed packages; no global package purge or reuse of installed site-packages. Host changes require explicit Stage 01 authorization.
- Use pip-based management with separate production/test inputs and reproducible transitive constraints. Include the approved CPU Torch/Torchvision pair and required extras; no unapproved GPU/model/provider change. Shared applicable package versions must agree across environments; platform-specific distributions may differ with justification. Do not mutate the candidate's production dependency graph for packaged testing.
- Limit compatibility fixes to established dependency/runtime defects; preserve all API/DDL/security/behavior contracts, including D-AM03.07 and D-AM03.08. No broad baseline regeneration or additional OpenAPI differences without owner approval. No schema revision beyond `0003_projects`, new feature or speculative infrastructure.

### Implementation Permission

- PLAN approval is planning approval, not permission to code, execute migrations, access live stores, run Docker, spend on providers or mutate Git.
- Each AMENDMENT defines one verifiable scope and acceptance boundary; explicit implementation authorization is required.
- Stage 01 ends at a mandatory human review **STOP**. Stage 02 requires fresh approval for the specified operations and fixtures.
- Do not pre-create AMENDMENTS, CONTEXT or MANUAL during planning.

---

## 13. Verification Strategy & Evidence

### Stage 01 — Local & Deterministic

- Inspect branch/status/diff, applicable AGENTS, this PLAN, targeted source/tests and current CONTEXT when it exists. Read RAG SKILL only for affected RAG work.
- Run focused model/migration, metadata validation, ownership, error, CRUD, association, eligibility and idempotency tests as applicable.
- Exercise deterministic transaction/failure paths and existing Drive/Ask regressions. Use mocks or SQLite only at their valid evidence boundaries; they do not establish PostgreSQL FK, cascade or lock guarantees.
- Check mutation outcomes, canonical response DTO reuse, registration, absence of unauthorized dependencies and scope discipline.
- Run established relevant Python/static/build and applicable client checks, plus `git diff --check`. For Amendment 04, record the clean local installation, selected interpreter, exact declared/resolved dependency graph, `pip check`, compatibility regressions and actual interpreter/tooling parity with the reviewed Docker declaration. Verify actual Docker runtime separately in Stage 02. No Docker, live datastore/migration or provider execution without fresh authorization.
- Record exact commands/results, failures, unrun checks and changed paths in Codex-owned CONTEXT/MANUAL; explain-back and **STOP** for review.

### Stage 02 — Separately Authorized Runtime Acceptance

- Requires fresh explicit approval for packaged FastAPI/Docker, real PostgreSQL/Qdrant, migrations, actual HTTP, browser/provider or other persistent/side-effectful work. No blanket authorization from earlier PLANs.
- Verify fresh and predecessor schema upgrades, actual catalog constraints/indexes, invalid direct DB writes, native cascades, existing row preservation and disposable downgrade/re-upgrade.
- Use isolated two-owner synthetic fixtures: multiple Projects, root and nested files/folders, empty folders/Projects, all three file states, overlaps and unrelated resources.
- Exercise all 11 operations over actual HTTP; verify auth-before-validation, canonical DTOs, missing/foreign privacy, status codes, idempotence and `PUT` preflight. Compare inherited 19 operation contracts.
- Verify normal deletion/retry and failed-upload compensation with real PostgreSQL and relevant real Qdrant state; use deterministic controlled failure injection where necessary and identify it as such.
- Exercise concurrent operations using independent PostgreSQL sessions, controlled synchronization and bounded waits; record actual transaction ordering and outcomes, not arbitrary timing assumptions.
- Run relevant packaged backend, Drive, File/Folder Ask and applicable existing client regressions. Preserve File/Folder readiness, scope, citation, fallback and native SSE contracts. Deterministic generation evidence is sufficient for PLAN_02; no new Project browser workflow or live Gemini call required.
- Verify Project CRUD/membership does not invoke ingestion, embedding, Qdrant retrieval/cleanup or generation. Existing Drive lifecycle operations may use their verified external-store path.
- Capture authoritative before/after state: existing PostgreSQL rows/schema, Qdrant collections/points and relevant Docker resources. Track exact synthetic IDs, clean only authorized fixtures and account for approved additive schema/image/container changes.
- Verify exact preservation of protected unrelated data/resources and authorized deployment state under root AGENTS §11; retain the prior accepted image until promotion and reuse available build cache. Record mutable Docker observations and missing cache IDs; do not treat incidental accounting/ExecIDs/bridge changes alone as application failures when protected invariants hold. Never intentionally prune, reset storage, delete shared resources or reuse an old preservation waiver.
- Starting with Amendment 04, execute final packaged and native acceptance on the actual retained candidate container and normal PostgreSQL/Qdrant services. The root AGENTS retained-candidate standard supersedes the historical temporary-server and post-acceptance replacement topology; it does not waive any functional check. Disposable databases for approved migration/recovery/native SQL tests remain allowed within the same PostgreSQL container.
- Record failures literally, with precise cause if established, scope and evidence. Required failed/blocked checks prevent `VERIFIED` unless a narrowly reviewed explicit disposition is recorded under existing governance; never relabel a failed comparison as passed.

### Amendment 04 Fresh Runtime Re-acceptance — VERIFIED

The owner-reported removal of Atlas containers, images and volumes makes this a planned fresh installation, subject to actual inventory. Do not restore deleted data or assume old identities survive. Confirm target ownership and absence, preserve remaining evidence and unrelated resources; if an old accepted image or data unexpectedly remains, protect it and resolve the discrepancy before destructive action. Fresh provisioning and existing migrations require separate Stage 02 approval.

| Gate                  | Required execution and evidence                                                                                                                                                                                                                                                                                                                    |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Preflight/build       | Review approved Stage 01 source and pinned graph; inventory actual resources and recovery inputs; build `atlas-server:phase-03-plan-02-am-04` with available cache; preserve previous latest if present; record confirmed absence otherwise                                                                                                        |
| Fresh infrastructure  | Recreate only confirmed absent Atlas PostgreSQL/Qdrant services, network and persistent volumes; explicitly run unchanged `0001_identity` → `0002_drive` → `0003_projects` in the fresh normal database; no startup migration; verify eight application tables, expected catalog, 1024-dimensional cosine collection and fresh baseline            |
| Candidate             | Start canonical Compose `server` (`atlas-server-1`) with Amendment-tagged immutable image, normal entrypoint/configuration and actual datastore targets; record image/container IDs, connectivity, health, exact source/migration/dependency-input parity, actual Python version and installed graph (`pip check`)                                 |
| Packaged regressions  | Full applicable deterministic suite, using isolated test-only tooling/settings within the retained candidate; no production source overlay, production dependency mutation or unintended live writes/provider calls                                                                                                                                |
| Native regressions    | Fresh applicable Amendments 01–03 acceptance and affected inherited behavior, as specified below; actual HTTP against the retained candidate, independent native PostgreSQL sessions, real Qdrant evidence and exact fixture identities                                                                                                            |
| Recovery/preservation | Capture required protected baselines/backups before normal fixture writes and subsequent checks as applicable; validate recovery artifacts, exact cleanup, unchanged protected state and healthy intended service configuration                                                                                                                    |
| Promotion             | Only after all applicable acceptance passes, retag the exact candidate image ID as `atlas-server:latest`; verify unchanged accepted container ID and datastore attachments; no rebuild/recreation solely for promotion; remove exact approved obsolete references and candidate tag, retaining shared/in-use images; verify final healthy services |

**Re-verification matrix (fresh evidence, not historical test counts):**

| Scope                                | Minimum required acceptance                                                                                                                                                                                                                                                             |
| ------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Amendment 01                         | Fresh and predecessor upgrades, preserved predecessor rows, disposable downgrade/re-upgrade, exact ORM/catalog, native ownership/uniqueness/FK rejection and correct cascade direction                                                                                                  |
| Amendment 02                         | All five CRUD routes, authenticated owner/privacy/validation, timestamp/metadata/deletion semantics, native PATCH/DELETE lock behavior, rollback and inherited checks                                                                                                                   |
| Amendment 03                         | All six membership routes, typed live metadata, lifecycle eligibility, idempotence, overlap, timestamp isolation, removal/Project deletion, auth-before-validation, exact CORS, approved schema deltas, all six native concurrency probes                                               |
| Runtime-sensitive inherited behavior | Bounded real document extraction/OCR and BGE-M3 load/embedding with 1024-dimensional output, real Qdrant compatibility; applicable auth/Drive/upload, File/Folder Ask, fallback, citations and SSE checks; deterministic generation distinctly labelled, no live Gemini call by default |

- Amendment 03 native probes: concurrent duplicate File PUT, concurrent duplicate Folder PUT, Project-blocked File PUT, Project-blocked Folder DELETE, File-blocked File PUT, ordered Folder PUT/DELETE. Preserve exact observation identity, direct/indirect lock-chain evidence, controlled release and committed final outcomes; retain applicable previously verified bounds and recorder corrections. No fabricated success or weakened assertion.
- Use only the actual canonical server container and actual PostgreSQL/Qdrant services for final acceptance. No temporary acceptance containers. Separately authorized disposable databases inside the retained PostgreSQL service are allowed for migration reversal, predecessor/recovery and native SQL checks; never downgrade the normal database or redirect final HTTP acceptance to a substitute server.
- Use fresh ledgered synthetic users, files, folders, Projects and vector fixtures. Keep the normal candidate target fixed; compare the fresh baseline after exact cleanup. Preserve earlier failures, explicitly distinguish authorized initialization from preservation and label every unrun check. Record applicable recovery and actual service state.
- All mandatory checks must pass before image promotion; retain safe rollback/recovery options where present. Same image ID under multiple tags is not a second image; remove redundant references only after exact reference inspection. Keep the accepted server container running/healthy with PostgreSQL and Qdrant, unless otherwise approved. Avoid automatic Compose recreation caused solely by original image-reference metadata; document tested reuse/start/stop procedures. No global cleanup or unrelated project modification.
- Amendment 04 requires fresh evidence of interpreter parity, dependency pin/graph consistency, package parity (including requirements text), all applicable native/packaged checks and promotion. Historical Amendments 01–03 remain `VERIFIED` with their recorded dispositions; do not silently waive or reopen them. Record fresh regression failures separately. Full Drive lifecycle/compensation race acceptance and independent PLAN closure remain later workstreams.

### Evidence & Status Rules

| Status        | Meaning For This PLAN                                                |
| ------------- | -------------------------------------------------------------------- |
| `PENDING`     | Specification prepared; no implementation claim                      |
| `BUILDING`    | Authorized implementation underway; required scope incomplete        |
| `IMPLEMENTED` | Required code exists; applicable complete acceptance outstanding     |
| `VERIFIED`    | All required PLAN criteria reconciled under proper approval/evidence |

- Separate local, mocked, packaged, real PostgreSQL, real Qdrant, ASGI, actual HTTP and any browser/provider evidence; do not conflate them.
- Historical PLAN_01 results are not PLAN_02 tests. Static source review is not runtime verification.
- Record per-AMENDMENT and per-PLAN status separately; do not promote PHASE_03 through PLAN_02 completion.
- CONTEXT records chronology, decisions, actual commands, failures, approvals and acceptance outcomes. MANUAL records reproducible setup, commands, expected observations and safety boundaries.

---

## 14. PLAN Acceptance Criteria

**All applicable criteria require actual execution evidence.** These 26 approved criteria define the PLAN destination; none are represented as passed by this specification.

### Persistence & Project Management

- **AC-01 — Additive Migration:** Upgrade the existing Drive schema without losing canonical data; verify fresh upgrade and predecessor-state preservation.
- **AC-02 — Exact Project Schema:** All three Project tables match approved columns, keys, types, nullability and indexes.
- **AC-03 — Native Ownership Integrity:** Actual PostgreSQL rejects cross-owner and dangling memberships; test both typed relations independently, including missing Project/resource targets.
- **AC-04 — Native Uniqueness:** Composite PKs prevent duplicate direct associations, independent of API idempotency.
- **AC-05 — Reversible Migration Test:** Disposable downgrade and re-upgrade succeed without modifying the normal persistent database.
- **AC-06 — Project Creation:** Authenticated users create Projects, including duplicate display names and empty Projects.
- **AC-07 — Project Reads:** Users list and retrieve only their own Projects; empty collection is valid.
- **AC-08 — Metadata Updates:** Preserve identity, owner and membership; apply approved validation, description clearing and metadata timestamp semantics.
- **AC-09 — Project Deletion:** Delete only the selected Project and its memberships; preserve canonical resources and unrelated Projects/memberships.
- **AC-10 — Project Privacy:** Missing and foreign Projects produce indistinguishable privacy-safe failures.

### Membership, Lifecycle & Concurrency

- **AC-11 — Active File Attachment:** Owned root/nested `processing` and `ready` files can be attached.
- **AC-12 — Deleting File Rejection:** Reject attachment of owned `deleting` files with `FILE_DELETING`, including repeated attachment.
- **AC-13 — Folder Attachment:** Existing owned folders, including empty/top-level/nested folders, can be attached; exclude virtual root.
- **AC-14 — Idempotent Addition:** New attachment returns 201; repeated eligible attachment returns 204, preserves timestamp and creates no duplicate row.
- **AC-15 — Independent References:** Multiple Projects may reference one resource; overlapping explicit file/folder references remain distinct.
- **AC-16 — Idempotent Removal:** Repeated/absent removal succeeds after Project authorization; canonical resources remain untouched; last removal leaves an empty Project.
- **AC-17 — Live Metadata:** Lists return only direct references with current canonical names/descriptions/status; all existing lifecycle states visible while row exists; deleted references absent. No recursive expansion or N+1 access.
- **AC-18 — Metadata Timestamp Isolation:** Membership mutations, source renames and cascades do not change Project metadata-only `updated_at`.
- **AC-19 — Drive Deletion Integration:** Existing lifecycle preserves references while canonical metadata exists and removes them automatically on final canonical deletion; preserve retry/recovery and unrelated data.
- **AC-20 — Upload Compensation:** Physical canonical file removal cleans direct memberships; incomplete cleanup preserves recovery state and associated metadata.
- **AC-21 — Concurrent Membership Mutations:** Controlled real PostgreSQL evidence for duplicate additions/removals and competing add/remove ordering; no duplicate or corrupt associations.
- **AC-22 — Concurrent Parent Deletion:** Attachment versus Project/file deletion obeys approved lock order, file eligibility and cascade behavior; no dangling or cross-owner state.

### API, Regressions & Verification

- **AC-23 — Public API Contract:** All 11 new operations satisfy authentication-before-validation, ownership, missing/foreign resource privacy, request/response DTOs, HTTP statuses, sanitized errors and CORS preflight. Foreign targets cannot be attached; absent-reference removal does not disclose target ownership/existence.
- **AC-24 — Inherited Regression Safety:** Existing authentication, Drive, File Ask, Folder Ask, unified citations and SSE contracts pass relevant regression verification; existing client preserved.
- **AC-25 — Scope Discipline:** Project operations introduce no indexing, embedding, generation, recursive retrieval or external-store dependency; excluded/deferred features remain absent.
- **AC-26 — Runtime & Preservation:** Required local, packaged, database and HTTP acceptance pass; exact synthetic cleanup and unrelated-resource preservation verified; CONTEXT/MANUAL reconciled with actual evidence and approvals.

### PHASE_03 Acceptance Crosswalk

| PHASE_03 Criterion                                 | PLAN_02 Evidence Owner                                 |
| -------------------------------------------------- | ------------------------------------------------------ |
| AC-01 File Continuity (Regression Portion)         | PLAN_02 AC-24; verified PLAN_01 baseline retained      |
| AC-03 Folder Eligibility (Regression Portion)      | PLAN_02 AC-24; verified PLAN_01 baseline retained      |
| AC-05 Folder API & Fallback (Regression Portion)   | PLAN_02 AC-24; verified PLAN_01 baseline retained      |
| AC-06 Project Lifecycle                            | PLAN_02 AC-06–10, AC-18, AC-23; browser workflow later |
| AC-07 Project Membership                           | PLAN_02 AC-02–04, AC-11–18, AC-23                      |
| AC-14 Lifecycle & Concurrency (Reference Portion)  | PLAN_02 AC-19–22; Project Ask races later              |
| AC-16 Cross-Owner Privacy (Project Domain Portion) | PLAN_02 AC-03, AC-07, AC-10, AC-16, AC-23              |
| AC-17 Deployment & Regressions (PLAN_02 Portion)   | PLAN_02 AC-01, AC-23, AC-24, AC-26                     |
| AC-18 Preservation & Evidence (PLAN_02 Portion)    | PLAN_02 AC-01, AC-05, AC-26                            |
| AC-19 Scope Discipline (PLAN_02 Portion)           | PLAN_02 AC-25, AC-26                                   |

- All 19 PHASE criteria remain unchanged; crosswalk allocates evidence, not passes.
- PHASE AC-08/09 and Project portions of AC-11–15 depend on PLAN_03; AC-10 and integrated browser/PHASE acceptance belong to PLAN_04.
- Verified File/Folder route, streaming and citation evidence remains attributed to PLAN_01; required affected regressions belong to AC-24.
- Runtime-standardization evidence supports AC-01/05 (fresh/predecessor/reversal), AC-02–18/21/23 (re-verified applicable Amendment 01–03 scope), AC-24/25 (inherited compatibility and scope) and AC-26 (runtime, package, preservation and deployment). It does not complete AC-19/20/22 or the remaining integrated concurrency/lifecycle requirements by itself. All 26 criteria remain unchanged; Amendment 04 has its own focused acceptance ledger.
- PLAN_02 verification is independent of final PHASE closure.

---

## 15. Risks, Decision Ledger & Completion Gate

### Risks & Mitigations

| Risk                                         | Control                                                                                                      |
| -------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Missing File Composite FK Target             | Approved File constraint; reconciled source/catalog preflight                                                |
| Cross-Owner Or Dangling Membership           | Authenticated owner checks + native composite FKs                                                            |
| Duplicate References Under Retry             | Composite PK + conflict-aware insert; actual status outcome                                                  |
| Attach Races Canonical Deletion              | Short Project→File lock order; status check before insertion                                                 |
| Project Deletion Removes Drive Data          | Cascade direction only toward associations; exact preservation tests                                         |
| Failed Upload Leaves Dangling Reference      | Native cascade on physical compensation DELETE                                                               |
| Stale Membership Metadata                    | Canonical SQL joins; no metadata snapshots/cache                                                             |
| Inconsistent List Or N+1                     | Owner-scoped coherent reads and joined DTOs                                                                  |
| Unbounded Collection Growth                  | Document MVP limitation; defer holistic pagination/capacity design                                           |
| Browser Cannot Send PUT                      | Narrow explicit CORS extension; actual preflight verification                                                |
| Scope Creep Into Project RAG/UI              | PLAN_03/04 boundaries; no new retrieval/client dependency                                                    |
| Incomplete Acceptance Or Cleanup Damage      | Stage gates, exact fixtures, bounded concurrency and truthful ledger                                         |
| Python / Dependency Drift                    | Exact runtime patch, pinned compatible dependency graphs, fresh platform checks and immutable package parity |
| Runtime Upgrade Breaks OCR / Embedding / API | Narrow compatibility fixes, preserve approved contracts, real affected runtime regressions                   |
| Evidence Loss During Local Cleanup           | Checksum-verified relocation/recovery before deleting `.venv`                                                |
| Accepted Deployment Replaced After Testing   | Retained candidate identity, rollback image until acceptance and promotion without recreation                |

### Decision Ledger

- **AM06 D-AM06.01–14 are LOCKED:** verification-first closure, independently audited historical reuse, mandatory fresh integrated/native/migration/RAG checks, backend-only/client-preservation boundary, dynamic approved Path A/B, verification-only repair autonomy, separate all-26 reconciliation and final sealing. Exact decisions and approval boundaries: [Amendment 06](AMENDMENTS/06_INTEGRATED_PLAN_ACCEPTANCE_AND_CLOSURE.md). AM06 and PLAN_02 are `VERIFIED`: all A01–A29 and independent AC-01–26 PASS after final02.7 deployment/restoration/docs/audit/post-writer seal verification. Same Path A immutable deployment retained; original stopped states restored. PHASE_03 `BUILDING`; PLAN_03/04 `PENDING`. STOP for owner review; no Git or next-PLAN authority follows.

| Decision Area                               | State                                                      | PLAN_02 Boundary                                                                               |
| ------------------------------------------- | ---------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| Project Domain Model (Discussion 01)        | `LOCKED`                                                   | Independent UUID, one owner, metadata, empty/duplicate-name allowed                            |
| Metadata-Only `updated_at`                  | `LOCKED`                                                   | Membership/source changes do not update Project metadata timestamp                             |
| Typed Relations (D02.01–D02.08)             | `LOCKED`                                                   | Separate tables, composite PK, owner, created_at, no descendant copies                         |
| Membership Rules (D03.01–D03.11)            | `LOCKED`                                                   | Idempotence, active-file attachment, live metadata, owned folders                              |
| Integrity & Transactions (D04.01–D04.17)    | `LOCKED`                                                   | Composite FKs, CASCADE/RESTRICT, locks, conflict handling, reverse indexes                     |
| File Composite Uniqueness Prerequisite      | `LOCKED`                                                   | Add `uq_files_id_owner_id` in File/new revision; predecessor evidence reconciled               |
| Public API (D05.01–D05.24)                  | `LOCKED`                                                   | 11 operations; separate typed lists; 201/204 PUT; validated JSON/errors                        |
| Scalability Enhancements (Discussion 06)    | Deferred                                                   | No pagination, quotas, counts, caching or tuning in this PLAN                                  |
| Implementation & Acceptance (D07.01–D07.19) | `LOCKED`                                                   | Six workstreams (AM04 approved insertion), additive migration, 26 criteria, two-stage approval |
| Narrow PUT CORS Extension                   | `LOCKED`                                                   | Preserve existing configured origins, headers and credentials                                  |
| Existing Drive / File / Folder Ask          | `LOCKED`                                                   | Preserve lifecycle, retrieval, fallback, citations and SSE                                     |
| Recursive Scope / Project Ask               | Later PLAN                                                 | PLAN_03; exact Project retrieval/limit policy remains open                                     |
| Project Browser Experience                  | Later PLAN                                                 | PLAN_04; no speculative integration                                                            |
| New Infrastructure / Dependencies           | Not Approved except scoped AM04 compatibility/provisioning | Preserve established stack; no speculative replacement or new service                          |

### Amendment 02 Approved Decisions

- D-AM02.01 (`LOCKED`): unchanged `current()`; missing/unverified canonical user gives 401 INVALID_ACCESS_TOKEN; supersedes only prior Project 403 wording.
- D-AM02.02 (`LOCKED`): isolated package/native HTTP acceptance before normal backup/migration/promotion.
- D-AM02.03 (`LOCKED`): Gate 3 accepted deployment before removal of exact approved obsolete Atlas server resources; retain one latest image/tag and normal container.
- D-AM02.04 (`LOCKED`): retain PostgreSQL/Qdrant images, containers and volumes; additive existing PG revision only.
- The owner separately authorized Amendment 02 Stage 02 after its plan. Gates 1–3, migration, deployment and consolidation executed; the owner accepted the default-bridge ID preservation exception and authorized VERIFIED closure. Future work still requires its own approval.

### Amendment 03 Approved Decisions and Verified Boundary

- D-AM03.01–06 (`LOCKED`): coherent single-statement owner-scoped reads; conflict-aware composite-key inserts with `RETURNING`; targeted native concurrency only; isolated acceptance before normal server replacement/consolidation; fresh protected backup and exact preservation; bodyless membership requests with strict query validation.
- D-AM03.07 (`LOCKED`, owner-approved Option 1, 2026-12-08): preserve shared ErrorCode and permit exactly one additive `FILE_DELETING` enum value in each of DiagnosticError, QdrantHealth and PostgresHealth. All other schema definitions, enum values/order, operation contracts, response structures and runtime behavior remain exact; no separate health error-code type. Together with D-AM03.08 below, this is the complete set of approved inherited-schema deltas. Compare the captured contracts with only these explicit differences; existing health paths must never emit FILE_DELETING. No acceptance assertion or Stage 02 gate is waived.
- Amendment 03 is `VERIFIED`; all six direct membership operations were deployed, for 30 application operations. Its accepted eight-table catalog and `0003_projects` migration remain the required baseline; fresh deployment evidence is pending.
- D-AM03.08 (`LOCKED`): require `format: binary` at `FileUpload.properties.file`; retain D-AM03.07. No other inherited operation or schema differences are approved.
- The existing-image acceptance retains the owner-approved embedded requirements-text exception, two historical missing-cache-ID exception, AM03 default-bridge exception, Lightning exclusion and simplified runtime-metadata policy. These dispositions do not authorize future resource changes. Exact definitions, authority and literal failures remain in [CONTEXT](PHASE_03_PLAN_02_CONTEXT.md); reproduction belongs in [MANUAL](PHASE_03_PLAN_02_MANUAL.md).
- Historical AM03 acceptance did not close independent PLAN lifecycle/integrated acceptance. AM05/AM06 now complete those gates; recursive Project RAG and UI remain PLAN_03/04 work.

### Amendment 04 Approved Decisions — VERIFIED

The owner approved the following policy decisions, including the one-time local cleanup additions. `LOCKED` describes approved policy, not successful execution; exact release selection and compatible graph are recorded in CONTEXT from completed local Stage 01. Actual Docker/native functional acceptance passed; corrected final audit passed.

| Decision  | State    | Contract                                                                                                                                                                               |
| --------- | -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| D-AM04.01 | `LOCKED` | Latest jointly compatible stable CPython, exact major/minor/patch parity locally and in Docker; selected release recorded in CONTEXT; actual Docker parity passed; evidence in CONTEXT |
| D-AM04.02 | `LOCKED` | Latest applicable stable compatible exact pins for all declared app/test dependencies and explicit Docker package inputs                                                               |
| D-AM04.03 | `LOCKED` | Retain pip/requirements; reproducible resolved transitive constraints with justified platform differences                                                                              |
| D-AM04.04 | `LOCKED` | Evaluate supported newer RapidOCR integration with ONNX Runtime; preserve existing OCR/model/RAG contracts; no unapproved architecture change                                          |
| D-AM04.05 | `LOCKED` | Valid hyphenated Amendment image tag `atlas-server:phase-<NN>-plan-<NN>-am-<NN>`                                                                                                       |
| D-AM04.06 | `LOCKED` | Final packaged/native acceptance on actual retained canonical server and normal datastores; no temporary acceptance containers; promotion preserves container identity                 |
| D-AM04.07 | `LOCKED` | Retain prior latest/rollback image until all mandatory acceptance passes; consolidate exact approved references after promotion; record absence on confirmed fresh install             |
| D-AM04.08 | `LOCKED` | Root AGENTS material-preservation policy; strict protected data/configuration/evidence, incidental mutable observations recorded, no intentional cache pruning or unrelated changes    |
| D-AM04.09 | `LOCKED` | One-time fresh Atlas initialization after confirmed owner-reported deletion; existing migration chain only; separate execution approval                                                |
| D-AM04.10 | `LOCKED` | Fresh applicable Amendment 01–03 native/packaged and affected inherited runtime regression evidence; later lifecycle/integrated scope remains independent                              |
| D-AM04.11 | `LOCKED` | Reconcile governing docs and reusable Amendment prompting standard prospectively; preserve historical evidence and Codex ownership of CONTEXT/MANUAL                                   |
| D-AM04.12 | `LOCKED` | Delete and recreate the Atlas `.venv` after evidence preservation and explicit host-cleanup authorization                                                                              |
| D-AM04.13 | `LOCKED` | Retain only selected standalone local Python where safe; protect unrelated/system-managed runtimes and return conflicts for owner disposition                                          |
| D-AM04.14 | `LOCKED` | Persistent private ignored `server/.evidence/` outside `.venv`; checksum-verified historical artifact relocation and recovery validation                                               |
| D-AM04.15 | `LOCKED` | Fresh pinned dependency installation, no previously installed site-packages reused                                                                                                     |

- **Prospective supersession:** D-AM02.02 and the temporary-server/normal-replacement portion of D-AM03.01–06 are superseded for future Stage 02 deployment topology by D-AM04.05–07. Exact obsolete-reference cleanup and prior image retention still apply. The former exact volatile-metadata comparison requirement is superseded prospectively by D-AM04.08, not the functional, data or recovery invariants. D-AM02.04's historical retained-datastore requirement is unaffected for its own execution; D-AM04.09 specifically authorizes planning for fresh initialization in this Amendment, subject to Stage 02 approval. Retain all historical decisions, failures and dispositions verbatim; no retrospective waiver or automatic permission for destructive operations.
- Preserve D-AM03.07 and D-AM03.08 exactly. The earlier embedded-requirements-text exception is historical only; fresh production package/dependency-input parity is mandatory. No new API/schema delta, provider/model change or dependency outside approved compatibility scope is inferred.
- Exact Python version, package versions, resolved platform constraints and supported OCR integration remain implementation selections to establish with current evidence. If the proposed newest runtime is incompatible, return the supported alternatives for owner decision. The policy is not a claim of installability, and this PLAN is not authorization to execute Stage 01 or Stage 02.

### Amendment 05 Approved Decisions — VERIFIED

- [Amendment 05](AMENDMENTS/05_DRIVE_LIFECYCLE_AND_PROJECT_CONCURRENCY_ACCEPTANCE.md) is VERIFIED after complete Path A acceptance. Required lifecycle/failure/retry and R04 concurrency raw records are sufficient and validated before fixture cleanup; all A01–A29 pass with exact protected-state, deployment, evidence and documentation closure. Historical failures/cycles and the narrow DNS disposition remain unchanged; independent PLAN closure is separate. See CONTEXT.
- D-AM05.01: prefer reuse of unchanged accepted image/container after fresh actual parity; drift requires STOP, not automatic rebuild.
- D-AM05.02: real-store faults are process-local in the isolated packaged application; no persistent production hooks or global outages.
- D-AM05.03: require native contention, exact worker/lock identity, both relevant orders and bounded waits.
- D-AM05.04: original two and additional three cycles remain consumed historical records. The owner subsequently lifted the numerical verification-only repair limit solely for remaining AM05, with comprehensive evidence audit, smallest tooling corrections, preserved failures, deterministic verification and unchanged acceptance assertions. Material application/architecture/security/preservation failures and inability to make meaningful progress retain mandatory STOP; no authority transfers to future work.
- D-AM05.05: Stage 01 permits demonstrated in-contract defect corrections; no application logic correction was required. Owner separately authorized restoration of exact accepted AM04 source/input bytes.
- D-AM05.06: a Stage 02 application defect requires STOP, return to Stage 01 and fresh Stage 02 approval; no live patching/overlays.
- Completed local and Stage 02 Path A acceptance, native lifecycle/concurrency results, exact cleanup and protected-state verification are recorded in [CONTEXT](PHASE_03_PLAN_02_CONTEXT.md) and [MANUAL](PHASE_03_PLAN_02_MANUAL.md). Amendment 05 is VERIFIED at its historical boundary; AM06 now completes independent PLAN_02 closure. PHASE_03 remains BUILDING.

### Completion & Handoff

- PLAN_02 is `VERIFIED`: Amendments 01–06 independently accepted, all26 original criteria reconciled, original stopped service states restored, final audit and post-writer seal independently verified. Historical failures/dispositions remain unchanged. See [CONTEXT](PHASE_03_PLAN_02_CONTEXT.md).
- The approved File schema correction was deployed by existing `0003_projects`; fresh initialization of that existing chain requires separate Stage 02 approval. Unexpected schema reconciliation or additional migration execution still requires explicit approval.
- Each authorized AMENDMENT follows Stage 01 implementation/local checks and mandatory human review **STOP**; Stage 02 requires separate approval.
- Mark PLAN_02 `VERIFIED` only after the runtime-standardization milestone is independently verified and all 26 criteria are independently reconciled with actual evidence and approved preservation dispositions. Incomplete gates leave it `IMPLEMENTED` at most after coding is complete.
- Codex owns chronological CONTEXT and reproducible MANUAL. Review root/client/server AGENTS, RAG SKILL, PHASE and PLAN at closure; update only where necessary, document evidence-backed no-change dispositions and preserve historical failures.
- PLAN_03 inherits verified Project ownership, typed direct references, live canonical metadata and deletion integrity; recursive expansion and authorized ready-file deduplication remain its work.
- PLAN_04 consumes the verified Project domain and Project Ask for browser workflow and independent PHASE-wide acceptance. PHASE_03 remains `BUILDING` at PLAN_02 closure while later required work is outstanding.
- No unapproved branch creation/switching, commits, pushes, PR or merge. Follow approved PLAN PR/merge-commit and master synchronization workflow only after independent verification and explicit authorization.

---
