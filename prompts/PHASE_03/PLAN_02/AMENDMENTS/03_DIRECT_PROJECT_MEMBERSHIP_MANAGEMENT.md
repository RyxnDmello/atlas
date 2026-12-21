# PHASE_03 PLAN_02 — Amendment 03: Direct Project Membership Management

> **PRE-EXECUTION TASK CONTRACT — APPROVED MEMBERSHIP & DEPLOYMENT DECISIONS.** Implement only after explicit Stage 01 authorization. Stage 02 requires separate operation-specific approval, including disposable database setup, native HTTP fixtures, server-image build, normal server replacement and exact obsolete-server cleanup. Planning approval is not execution permission.

## 1. Amendment Control

| Field                 | Contract                                                                                                                                           |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| **PHASE**             | `PHASE_03 — Folder & Project RAG` (`BUILDING`)                                                                                                     |
| **PLAN**              | `PHASE_03_PLAN_02 — Projects Foundation & Membership` (`BUILDING`)                                                                                 |
| **Amendment**         | `03 — Direct Project Membership Management` (`VERIFIED`; A01–A26 reconciled with recorded dispositions)                                            |
| **Work Type**         | `SERVER-ONLY`                                                                                                                                      |
| **Expected Branch**   | `phase-03/plan-02`; confirm actual checkout; no branch operations                                                                                  |
| **Prerequisites**     | PLAN_01 `VERIFIED`; Amendment 01 persistence `VERIFIED`; Amendment 02 CRUD `VERIFIED` with an accepted default-bridge preservation exception       |
| **Stage 01**          | Six direct membership operations, PUT CORS extension, local acceptance, documentation and mandatory human-review STOP                              |
| **Stage 02**          | Complete: packaged, isolated native, normal deployment and final independent acceptance; see CONTEXT/MANUAL for evidence and approved dispositions |
| **Delivery Boundary** | Authenticated direct file/folder membership; 24 → 30 application operations; existing normal schema unchanged                                      |

### Source References (Repository-Relative Paths)

Execution history, approvals, corrective retry budgets, literal failures and final acceptance are recorded in [CONTEXT](../PHASE_03_PLAN_02_CONTEXT.md); reproducible procedures are in [MANUAL](../PHASE_03_PLAN_02_MANUAL.md). Historical execution authority is not reusable authorization.

- `prompts/PHASE_03/PHASE_03.md` — Project membership, lifecycle, PLAN responsibilities and PHASE acceptance.
- `prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02.md` — Sections 5–8, 10–15; especially membership, HTTP, locks, read bounds and acceptance contracts.
- `prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02_CONTEXT.md` — Amendment 01 verified persistence; Amendment 02 Stage 01/02 and 2026-12-07 accepted-exception closure.
- `prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02_MANUAL.md` — Sections 3, 7–11; use current deployment evidence, not historical predecessor expectations.
- `prompts/PHASE_03/PLAN_02/AMENDMENTS/01_CANONICAL_PROJECT_PERSISTENCE.md` and `02_AUTHENTICATED_PROJECT_CRUD.md` in the same directory — verified predecessors.
- `AGENTS.md`, `server/AGENTS.md`; `client/AGENTS.md` and `.agents/skills/rag/SKILL.md` for inherited compatibility/documentation boundaries.

### Verified Starting State

The predecessor provided the eight-table `0003_projects` schema, native same-owner membership constraints and five owner-scoped CRUD operations (24 operations at that boundary). Historical image/container identities, test results and retained-resource inventories are recorded in [CONTEXT](../PHASE_03_PLAN_02_CONTEXT.md).

- Amendment 02's 27 criteria are reconciled, not 27 literal passes. Preserve the original FAIL and the separately approved disposition.
- Remote source inspection confirms the Project router/pipeline, typed models, canonical DTOs, existing helpers and four-method CORS policy. Confirm actual local source and runtime separately.
- Owner-confirmed local governing documents do not need to be pushed to Git to be authoritative for this task. Historical resource IDs, counts and approvals are not fresh observations or transferable permissions.

## 2. Required Reading & Preflight

1. Read this **AMENDMENT first**; then current PHASE, PLAN, latest CONTEXT and MANUAL, and the relevant verified predecessor Amendment contracts. Read older history selectively.
2. Read root `AGENTS.md`, then `server/AGENTS.md`. Inspect client instructions and the RAG skill's applicable compatibility/documentation boundaries; this is not a RAG implementation workflow. Automatically applicable instructions remain binding.
3. Inspect actual branch, HEAD, staged/unstaged/untracked state, affected diffs and relevant history. Preserve every pre-existing edit; record protected source/doc/config hashes as appropriate. **STOP** on branch mismatch, unsafe overlap, missing prerequisite or material LOCKED conflict. No branch switch, stash, reset, clean, staging or other Git mutation.
4. Confirm local eight-table persistence metadata, exact existing migration head, five Project CRUD operations, total 24 operations, existing authentication/ownership helpers and absence of conflicting membership implementation. No live inspection in Stage 01. Reconcile unexpected drift with the owner, not ad hoc schema changes.
5. Inspect targeted implementation, tests and deployment inputs before editing. Confirm the actual paths/signatures and callers; do not scan unrelated modules.

| Path / Surface                                                                                                                       | Inspection Focus                                                                                                 |
| ------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------- |
| `server/app/pipeline/projects.py`, `server/app/routers/projects.py`                                                                  | Existing `owned(..., lock=True)`, `ProjectRoute`, request state, CRUD and route contracts                        |
| `server/app/pipeline/files.py`, `server/app/pipeline/folders.py`                                                                     | Existing File locked resolver, Folder unlocked resolver, privacy and lifecycle boundaries                        |
| `server/app/models/postgres/{project,project_file,project_folder,file,folder}.py`                                                    | Verified columns, composite keys/FKs, status and timestamps                                                      |
| `server/migrations/versions/`                                                                                                        | Existing `0003_projects` and unchanged history; no new revision                                                  |
| `server/app/schemas/projects/`, `server/app/schemas/files/response.py`, `server/app/schemas/folders/response.py`                     | Existing query/listing conventions and exact reusable canonical DTOs                                             |
| `server/app/errors/{api,project,file,folder,postgres}.py`, `server/app/routers/validation.py`, `server/app/pipeline/auth/current.py` | Shared auth, sanitized errors and route-validation precedence                                                    |
| `server/app/core/{cors,runtime,lifespan}.py`, `server/app/db/{postgres,qdrant}.py`, `server/app/main.py`                             | Narrow CORS change, session lifetime, production startup and application registration                            |
| `server/tests/test_26_api.py`, `test_33_projects.py`, `test_34_projects_crud.py` (under `server/tests/`)                             | Existing operation/schema/CRUD and privacy/regression tests                                                      |
| `server/tests/projects_crud_http.py`, `projects_live.py`, `postgres_live.py` (under `server/tests/`)                                 | Guarded fixture/database handling, native catalog and independent lock checkpoints; verify actual local contents |
| `server/tests/run.py`, `server/.env.test`, applicable deterministic tests                                                            | Safe offline runner selection and fake settings; avoid real-model upload probes                                  |
| Root `compose.yml`, server Dockerfile, `.dockerignore`, requirements and runtime configuration inputs                                | Inspect source only; prepare precise Stage 02 package and resource plan                                          |

6. Record intended source/test/doc change inventory. Reuse verified primitives without rewriting unrelated code. Confirm the seven approved D-AM03 decisions in Section 5; no remaining mandatory design decision is delegated.
7. If an essential local source contract differs from the approved one, **STOP before implementation** and report exact evidence, impact and required decision. No silent resolution through alternate schemas, dependencies, auth, lock order or error semantics.

**Evidence Hierarchy:** Actual current source and executed runtime evidence > authoritative technical documentation > approved PHASE/PLAN/Amendment > historical CONTEXT/MANUAL > discussion > labeled inference. No live service start, Docker inspection, database connection or mutation during Stage 01 without separate permission.

## 3. Objective & Observable End State

**Objective:** Enable authenticated users to list, attach and detach existing owned Drive files and folders within their Projects through six independent direct-reference APIs, while preserving canonical Drive resources, Project metadata and the verified persistence/CRUD foundation.

### Required End State

- All six membership routes are authenticated, owner-scoped and registered under the existing Project router; total exactly 30 application operations, including the unchanged 24 inherited operations.
- An owned Project exposes complete direct file and folder collections with live canonical DTOs and association timestamps. Empty collections succeed; missing/foreign Projects are indistinguishable.
- Eligible additions create one association (`201`) or leave an existing association unchanged (`204`). Processing and ready files are eligible; deleting files are rejected even on repeated PUT.
- Removals are idempotent (`204`) after Project authorization and never require canonical target existence or disclose foreign resource ownership.
- Overlapping references, nested/empty folders and one resource in multiple Projects work independently. No copies, descendant expansion or new retrieval behavior.
- Short owner-scoped transactions acquire Project locks before any required File lock. Mutation success follows commit; failures roll back and preserve existing data.
- PUT CORS preflight is supported through the narrow approved allow-list extension. Other CORS/auth/Drive/RAG/client contracts remain unchanged.
- After approved Stage 02, the new accepted image becomes `atlas-server:latest`; the normal server container is recreated and the previous server image is removed only after normal deployment acceptance. One latest server image/tag and one normal server container remain.
- The normal database stays at `0003_projects` with eight application tables. Existing PostgreSQL/Qdrant resources, schema, canonical rows, vectors and unrelated resources are preserved after exact fixture cleanup.
- Amendment 03 closes independently; PLAN_02 and PHASE_03 remain `BUILDING` for remaining acceptance workstreams.

## 4. Authorized Scope & Explicit Exclusions

### Stage 01 Implementation Scope (Only After Explicit Authorization)

- Direct membership DTO composition and typed list envelopes; existing strict query validation.
- Six operations in the existing Project pipeline/router; owner checks, read joins, eligibility, conflict-aware inserts, idempotent deletes and approved mutation locks.
- New `FILE_DELETING` error registration and narrow `PUT` CORS extension.
- Focused deterministic tests, verification-only helpers as needed, applicable inherited regressions and eight-document reconciliation.
- Prefer extending established modules. Exact internal function names and focused decomposition are implementation conventions; no new service/repository framework.

### Stage 02 Approved Scope (2026-12-09; Native Concurrency Failure STOP)

The owner approved Stage 02 and subsequently superseded the occurrence-limited bridge exceptions with an AM03-only conditional exception throughout Stage 02: permit only default bridge ID/creation-time changes with all other protected network configuration, Atlas identity, data/resources/cache/unrelated state preserved. Record each observed occurrence and retain literal FAILED comparisons/cause unestablished; no default-bridge modification/repair. No repeated approval is required within that exact exception; STOP for any outside discrepancy, unreliable evidence or failed connectivity/application acceptance. Packaged/isolated checks proceeded; A17 ordered PUT/DELETE wait-observation timeout now stops dependent work. Exact isolated cleanup/full normal preservation/original stopped states passed. No backup/promotion/consolidation occurred. See appended CONTEXT/MANUAL for actual results; all unmet criteria remain unchecked.

- Build only a source-matched server candidate using retained verified dependency/model layers when compatible.
- Fresh isolated database initialized with the **existing** migration head; real PostgreSQL/native HTTP/CORS and targeted native locking acceptance.
- Protected fresh normal logical backup and preservation baseline; no normal migration or default recovery-rehearsal repetition.
- Promote accepted candidate, recreate normal server, verify deployed membership and inherited behavior, then remove exact approved obsolete Atlas server image/tag/container resources.
- Exact fixture cleanup, resource/state comparison, diagnostic bridge checkpoints and documented independent closure.

### Explicit Exclusions

| Capability                                                                                                           | Boundary                                                                         |
| -------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| New models, columns, indexes, migration revisions, normal database DDL                                               | Excluded; existing schema is verified and deployed                               |
| Shared auth changes or redesign of Project CRUD                                                                      | Excluded                                                                         |
| Drive deletion/finalization/compensation redesign                                                                    | Excluded; preserve existing lifecycle                                            |
| Complete deletion/retry/failed-upload and competing-operation race matrix                                            | Later lifecycle/concurrency workstream; targeted native membership evidence here |
| Recursive Project scope, ready-file union, Project Ask                                                               | PLAN_03                                                                          |
| Project frontend, route/hook/schema/store or browser workflow                                                        | PLAN_04                                                                          |
| Pagination, quotas, counts, sorting/filtering, caching, tuning                                                       | Deferred                                                                         |
| Bulk/combined membership routes, membership metadata snapshots, virtual root                                         | Not approved                                                                     |
| New dependencies/frameworks/workers/triggers, Qdrant membership storage or index changes                             | Not approved                                                                     |
| Folder deletion, file/folder movement, sharing or ACLs                                                               | Outside approved PHASE scope                                                     |
| Datastore replacement, normal restore/downgrade, broad cleanup/prune, provider spend, model downloads, Git mutations | Not authorized                                                                   |

Do not implement future workstream stubs or silently expand the verification scope into unrelated product work.

## 5. Inherited Contracts, Decisions & Invariants

### Approved Decision Ledger

| Decision                                            | State    | Binding Outcome                                                                                                                                                                         |
| --------------------------------------------------- | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| D-AM03.01 — Membership Reads                        | `LOCKED` | One coherent owner-scoped SQL statement per typed collection; explicit joins, no read locks or N+1                                                                                      |
| D-AM03.02 — Conflict-Aware Mutations                | `LOCKED` | Reuse existing ownership/lock helpers; PostgreSQL composite-PK `ON CONFLICT DO NOTHING` with `RETURNING` determines 201/204                                                             |
| D-AM03.03 — Concurrency Boundary                    | `LOCKED` | Targeted native duplicate/lock/ordering evidence here; full lifecycle, compensation and competing-operation matrix later                                                                |
| D-AM03.04 — Deployment & Consolidation              | `LOCKED` | Isolated acceptance first; then promote new latest and recreate normal server; remove previous image only after normal acceptance; no normal migration                                  |
| D-AM03.05 — Backup & Preservation                   | `LOCKED` | Fresh protected logical backup and complete baseline; no repeated migration-recovery rehearsal by default; additional bridge checkpoints; no automatic exception                        |
| D-AM03.06 — Bodyless Requests                       | `LOCKED` | No declared/consumed membership request body; unsolicited body cannot select authority or affect operation; reuse strict query validation                                               |
| D-AM03.07 — Shared ErrorCode Additive Compatibility | `LOCKED` | Preserve shared ErrorCode; permit exactly one additive `FILE_DELETING` enum value in each of `DiagnosticError`, `QdrantHealth` and `PostgresHealth`; no separate health error-code type |
| D-AM03.08 — FileUpload Binary Schema Alignment      | `LOCKED` | Adopt FastAPI0.166.0; require exactly `FileUpload.properties.file.format = "binary"` in addition to D-AM03.07; all remaining inherited schema and operation fields exact                |

D-AM03.07 was explicitly approved by the owner on 2026-12-08 (Option 1). It narrowly qualifies every inherited-schema preservation statement in this Amendment, including R01/R06/R07 and A02/A08: only the one enum addition in each of those three named schemas is allowed. All other schema definitions, existing enum values/order, operation contracts, response structures and runtime behavior remain exact. The original captured baseline stays unchanged; the regression test constructs only that explicit expected delta and compares complete schemas and all 24 inherited operation documents. Existing health execution paths must retain their existing codes and never emit `FILE_DELETING`. This decision neither waives other regression assertions nor authorizes Stage 02.

D-AM03.08 was explicitly approved by the owner on 2026-12-10. It additionally qualifies every inherited-schema preservation statement, including R01/R06/R07 and A02/A08: only the `format: binary` attribute on `FileUpload.properties.file` is added. The captured compatibility fixture remains unchanged. Expected comparisons must require both D-AM03.07 and D-AM03.08, never accept both upload representations or normalize other differences. All24 inherited operation documents and every other schema attribute remain exact. The accepted new dependency baseline is pinned; no downgrade or production application workaround is authorized merely to reproduce historical framework output. Stage01/full Stage02 acceptance remains required.

- Preserve D-AM02.01: unchanged shared `current()` returns `401 INVALID_ACCESS_TOKEN` for missing/unverified canonical users; authentication-flow `403 VERIFICATION_REQUIRED` remains unchanged. The previous Project-specific 403 wording is already `SUPERSEDED`.
- D-AM02.02–04 normal deployment/consolidation and datastore retention remain historical precedent. Apply the newly approved AM03-specific plan; the previous normal migration is complete and must not be repeated. No new destructive execution authority is inherited.
- PLAN_02 exact schema, API, timestamp, eligibility, idempotence, lock and privacy contracts remain `LOCKED`. Deferred scalability and later RAG/UI decisions remain outside scope. No known mandatory OPEN decision for this task; unexpected material conflicts require owner resolution.

### Persistence & Domain Invariants

| Boundary            | Required Contract                                                                                                                                                                        |
| ------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Canonical Authority | PostgreSQL owns Project/resource identity, owner, metadata and direct associations; server derives owner from authenticated identity                                                     |
| Typed Relations     | Existing `ProjectFile` and `ProjectFolder`; composite PKs `(project_id, file_id)` / `(project_id, folder_id)`; server-assigned UTC `created_at`; no surrogate IDs or snapshots           |
| Integrity           | Existing same-owner composite FKs, native association-only CASCADE, Project-to-User RESTRICT, reverse indexes; preserve all models/migrations                                            |
| Direct Intent       | Separate explicit file/folder links, including overlaps; multiple Projects may reference a single canonical resource                                                                     |
| Timestamp Isolation | Duplicate eligible PUT preserves association `created_at`; remove/re-add creates a new timestamp; membership mutations/source changes/cascades never alter Project metadata `updated_at` |
| Source Preservation | No membership operation deletes, moves, renames or changes source status; Project DELETE remains Project-only with native association cascades                                           |
| Read Boundary       | Live canonical metadata in all existing file states, no recursive expansion, no promised ordering, complete unpaginated lists                                                            |
| External Boundary   | No Project operation invokes ingestion, storage/Qdrant, embedding, retrieval or generation; ordinary HTTP/JSON and empty mutation responses only                                         |

### Public API & Error Contracts

| Method | Endpoint                                     | Successful Status      | Response                    |
| ------ | -------------------------------------------- | ---------------------- | --------------------------- |
| GET    | `/projects/{project_id}/files`               | 200                    | `ProjectFileListResponse`   |
| PUT    | `/projects/{project_id}/files/{file_id}`     | 201 new / 204 existing | Empty body                  |
| DELETE | `/projects/{project_id}/files/{file_id}`     | 204                    | Empty body                  |
| GET    | `/projects/{project_id}/folders`             | 200                    | `ProjectFolderListResponse` |
| PUT    | `/projects/{project_id}/folders/{folder_id}` | 201 new / 204 existing | Empty body                  |
| DELETE | `/projects/{project_id}/folders/{folder_id}` | 204                    | Empty body                  |

| Condition                                                                | Code                         | HTTP |
| ------------------------------------------------------------------------ | ---------------------------- | ---- |
| Missing/invalid/expired credentials or missing/unverified canonical user | `INVALID_ACCESS_TOKEN`       | 401  |
| Invalid authenticated path/query                                         | `UNPROCESSABLE_ENTITY`       | 422  |
| Missing/foreign Project                                                  | `PROJECT_NOT_FOUND`          | 404  |
| Missing/foreign File on addition                                         | `FILE_NOT_FOUND`             | 404  |
| Missing/foreign Folder on addition                                       | `FOLDER_NOT_FOUND`           | 404  |
| Owned deleting File on addition (new or duplicate)                       | `FILE_DELETING`              | 409  |
| PostgreSQL operation failure                                             | `POSTGRES_OPERATION_FAILED`  | 500  |
| Existing PostgreSQL connection-failure boundary                          | `POSTGRES_CONNECTION_FAILED` | 503  |

- Reuse exact existing error messages and structured `{"error": "...", "code": "..."}` envelope. New error: `{"error": "File is being deleted", "code": "FILE_DELETING"}`. Preserve `FILE_NOT_READY` for its existing ready-only operations.
- Project authorization precedes target lookup on valid attachment requests. Removal never independently checks target existence, ownership or lifecycle.
- Preserve inherited 24 operations, schemas, auth-before-validation where established, File/Folder Ask scope/fallback/citations/SSE and existing client source. No speculative Project RAG or UI.

### Transaction & Locking Contract

| Operation            | Explicit Project Lock | Explicit Resource Lock                     |
| -------------------- | --------------------- | ------------------------------------------ |
| Membership GET       | None                  | None                                       |
| File PUT             | `FOR UPDATE`          | Owned File `FOR UPDATE`                    |
| Folder PUT           | `FOR UPDATE`          | None; owner lookup + native FK enforcement |
| File / Folder DELETE | `FOR UPDATE`          | None; no target lookup                     |

- One short PostgreSQL transaction per mutation; acquire Project first, then File where required. Retain existing SQLAlchemy session/isolation configuration.
- Check File eligibility after locking its canonical row and before conflict handling. Never hold SQL transactions across external operations.
- Commit before acknowledgment; roll back and sanitize operation failures. No change to existing Drive delete/compensation orchestration.

## 6. Implementation Requirements

### R01 — Confirm Prerequisites & Preserve Existing Contracts

- Complete Section 2 and establish the local 24-operation, eight-table baseline; capture inherited OpenAPI operation/component contracts before editing.
- Confirm existing Project persistence and CRUD functions, native ownership constraints, `ProjectRoute`, `ProjectQuery`, `projects.owned`, `files.owned` and `folders.owned` signatures. Reuse them as appropriate without changing their semantics.
- Record D-AM03.01–07 in active PLAN decision guidance without fabricating implementation evidence. Preserve earlier decisions and 26 PLAN / 19 PHASE criterion IDs.
- No model/migration/dependency/configuration change except the explicitly approved CORS method addition. Stop on a material prerequisite mismatch.

### R02 — Compose Exact Membership DTOs & Collection Envelopes

| DTO                         | Exact Fields                                     |
| --------------------------- | ------------------------------------------------ |
| `ProjectFileResponse`       | `created_at: datetime`, `file: FileResponse`     |
| `ProjectFolderResponse`     | `created_at: datetime`, `folder: FolderResponse` |
| `ProjectFileListResponse`   | `files: list[ProjectFileResponse]`               |
| `ProjectFolderListResponse` | `folders: list[ProjectFolderResponse]`           |

- Proposed established schema placement: `server/app/schemas/projects/membership.py`, extend `listing.py` and exports as applicable; preserve existing CRUD DTOs.
- Reuse `FileResponse` and `FolderResponse` unchanged. File exposes canonical id/name/description/original_name/extension/size_bytes/status/folder_id/created_at/updated_at; Folder exposes id/name/description/parent_id/created_at/updated_at.
- Outer `created_at` is the attachment timestamp; nested timestamps are the resource's canonical timestamps. No owner ID, association surrogate ID, counts, hierarchy expansion or additional fields.
- Empty collections are exactly `{"files": []}` or `{"folders": []}`. No request DTO or body parameters for membership routes; retain strict `ProjectQuery` and typed UUID path parameters.

### R03 — Implement Coherent Owner-Scoped Membership Reads

- Implement separate file/folder collections in the Project pipeline. Use one SQL statement per collection, rooted at the Project and filtered by Project UUID + authenticated owner.
- LEFT JOIN the corresponding typed association on Project identity + owner; LEFT JOIN the canonical resource on resource identity + owner. Select only required Project existence, association identity/timestamp and canonical resource data; construct existing DTOs while the session is open.
- Preserve the distinction between an absent owned Project (zero rows → `PROJECT_NOT_FOUND`) and an owned Project with zero links (empty collection). Do not place resource predicates in a way that collapses the outer join and loses empty-Project detection.
- If an association row is present but its expected canonical resource is missing or inconsistent, fail closed using the existing sanitized operation-failure boundary; do not silently drop corrupt links or expose foreign metadata. Native verified FKs normally prevent this case.
- Return only stored direct references, including `processing`, `ready` and retained `deleting` files. No Qdrant check, descendants, readiness filter, snapshot, cache, truncation or imposed ordering.
- No explicit read locks; bound the number of SQL statements independently of collection size. Distinguish the membership query itself from the inherited auth query. Test one-statement semantics and no per-item lazy loading for empty, single and multi-item collections, including collections exceeding 100.

### R04 — Implement Locked File Attachment & Actual Creation Outcome

| Target After Owned-Project Authorization | New PUT              | Repeated PUT         |
| ---------------------------------------- | -------------------- | -------------------- |
| Owned `processing` File                  | 201                  | 204                  |
| Owned `ready` File                       | 201                  | 204                  |
| Owned `deleting` File                    | 409 `FILE_DELETING`  | 409 `FILE_DELETING`  |
| Missing/foreign File                     | 404 `FILE_NOT_FOUND` | 404 `FILE_NOT_FOUND` |

- Open one existing PostgreSQL session/transaction. Reuse `projects.owned(session, project_id, owner_id, lock=True)`; then reuse `files.owned(session, file_id, owner_id)` for the locked canonical File lookup. Map absent File to existing `FileNotFoundError`.
- Check status before duplicate handling. Only owned `processing` and `ready` files are eligible; `deleting` is rejected before insertion even for an existing association. Do not use the ready-only Ask resolver.
- Insert `project_id`, `file_id`, authenticated `owner_id` and server UTC attachment time through SQLAlchemy's PostgreSQL dialect, using the existing composite PK conflict target and `DO NOTHING RETURNING file_id`. Determine insertion from the returned row, not from a pre-read, assumed status, update or swallowed integrity exception.
- Commit before returning the actual outcome to the router; 201 only for a committed insertion, 204 for a committed conflict no-op. Preserve existing timestamp on conflict; no source or Project metadata mutation.
- Roll back errors; use established error classes and sanitized SQLAlchemy failure translation. No retry loop that masks an integrity or transaction error.

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#1e1e2e', 'primaryColor': '#45475a', 'primaryTextColor': '#cdd6f4', 'primaryBorderColor': '#89b4fa', 'lineColor': '#a6adc8', 'secondaryColor': '#313244', 'tertiaryColor': '#181825', 'fontFamily': 'Inter, sans-serif'}}}%%
flowchart TD
    Auth["Authenticate + Validate"] --> Project["Resolve + Lock Owned Project"]
    Project --> File["Resolve + Lock Owned File"]
    File --> Status{"File Status?"}
    Status -->|processing / ready| Insert["INSERT ON CONFLICT DO NOTHING RETURNING"]
    Insert --> Commit["Commit Transaction"]
    Commit --> Outcome{"Row Inserted?"}
    Outcome -->|Yes| Created["201 — Empty Body"]
    Outcome -->|No| Duplicate["204 — Empty Body"]
    Project -.->|missing / foreign| Deny["Rollback + Project 404"]
    File -.->|missing / foreign| Missing["Rollback + File 404"]
    Status -->|deleting| Conflict["Rollback + 409 FILE_DELETING"]
    Insert -.-> Failure["Rollback + Sanitized Failure"]
    Commit -.-> Failure
    class Auth,Project,File,Commit service;
    class Insert storage;
    class Status,Outcome,Conflict caution;
    class Created,Duplicate verified;
    class Deny,Missing,Failure denied;
    classDef client fill:#2b3046,stroke:#89b4fa,stroke-width:1px,color:#cdd6f4;
    classDef service fill:#2c3642,stroke:#94e2d5,stroke-width:1px,color:#cdd6f4;
    classDef storage fill:#332e46,stroke:#cba6f7,stroke-width:1px,color:#cdd6f4;
    classDef verified fill:#2e363c,stroke:#a6e3a1,stroke-width:1px,color:#cdd6f4;
    classDef planned fill:#30323f,stroke:#b4befe,stroke-width:1px,color:#cdd6f4;
    classDef caution fill:#38362e,stroke:#f9e2af,stroke-width:1px,color:#cdd6f4;
    classDef denied fill:#39303d,stroke:#f38ba8,stroke-width:1px,color:#cdd6f4;
```

_Required flow, not observed implementation or acceptance. Folder PUT differs only in the resource resolution/eligibility path described below._

### R05 — Implement Folder Attachment & Idempotent Typed Removal

- Folder PUT: lock owned Project first; reuse existing unlocked owner-scoped Folder resolver and `FOLDER_NOT_FOUND` privacy behavior. Existing owned top-level, nested and empty folders are eligible even when another linked folder covers them. No logical Drive root reference; no explicit Folder lock or folder deletion feature.
- Use native `ON CONFLICT (project_id, folder_id) DO NOTHING RETURNING folder_id` with server-assigned association timestamp. Commit and return actual 201/204 outcome; do not update existing associations or metadata.
- File/Folder DELETE: lock owned Project first, then delete only the matching association by Project ID, target ID and authenticated owner. No independent target lookup or target lock, no readiness/status check and no canonical source deletion. Commit even when the association is absent; return 204 with empty body.

| Removal Case                                                    | Required Outcome                     |
| --------------------------------------------------------------- | ------------------------------------ |
| Existing direct association                                     | 204; only association removed        |
| Absent/repeated/deleted/foreign target UUID with no association | 204; no target existence disclosure  |
| Missing or foreign Project                                      | 404 `PROJECT_NOT_FOUND`              |
| Remove last link                                                | 204; Project remains valid and empty |

- Preserve independent references across types and Projects. Removing a File link does not remove its containing Folder link; removing a Folder link does not remove separately attached descendants. Reattachment creates a new association timestamp.
- Preserve source and Project timestamps, metadata, status and all unrelated rows. No Qdrant, Drive deletion or provider calls. Preserve existing SQLAlchemy rollback/error handling.

### R06 — Register Six Authenticated Routes, Error & PUT CORS

- Extend `server/app/routers/projects.py` using the existing `ProjectRoute`, authenticated request state and thin synchronous handlers. Authenticate once before path/query validation; use UUIDs and strict `ProjectQuery` on all six routes. Do not modify shared auth or introduce body-parsing/rejection middleware for memberships.
- No request body parameter or authority from unsolicited bodies; body content cannot alter path identity, owner, resource metadata or attachment timestamp. Strict query rejection remains binding. Mutation responses are explicit empty `Response` objects; GETs use exact DTO response models.
- Declare the six methods/paths and successful statuses in Section 5. PUT OpenAPI documents 201 and 204, both without content; DELETE documents empty 204. No new routes or response body for mutations. Preserve all 24 inherited operation/component documents; new components only for membership DTOs as needed.
- Extend existing `server/app/errors/api.py` File error code/status mapping and `server/app/errors/file.py` with `FileDeletingError` using exact `409 FILE_DELETING` / `File is being deleted`. Reuse all existing error classes/envelopes; do not modify `FILE_NOT_READY` semantics.
- In `server/app/core/cors.py`, change only the approved method allow-list to `['POST', 'GET', 'PATCH', 'PUT', 'DELETE']`. Preserve configured origins, allowed `Content-Type`/`Authorization` headers and credentials. No wildcard or new CORS middleware. CORS is not authorization.

### R07 — Establish Focused Deterministic & Native Verification Tooling

- Add focused membership tests following existing `server/tests/` naming and fixture conventions; update `test_26_api.py` exact inventory to 30 (system 2, auth 7, folders 5, files 5, Projects 11). Compare all pre-existing 24 operation documents and their referenced component schemas to the pre-change baseline, not a weakened expectation.
- Cover DTO composition, owner/privacy/validation, auth precedence, eligibility, duplicate/new/re-add status and timestamp, removal equivalence, empty/complete direct collections, overlapping/shared references, live source metadata, bounded query count, commit/rollback failures and CORS. Exercise the full matrix in Sections 5–6; verify exact unchanged rows on rejected operations.
- Assert PostgreSQL-compiled query/lock/insert/delete shapes: ownership predicates, Project→File lock ordering, no explicit read/Folder/removal-target locks, exact conflict targets and `RETURNING`. Test actual outcome propagation and sanitized errors, including injected database execute/commit failures. Do not infer native locking/constraint behavior from SQLite/mocks or change production SQL to fit a test dialect.
- Add/extend guarded verification-only tooling for Stage 02, using independent sessions and existing `projects_crud_http.py` checkpoint conventions. Require exact isolated DB identity, fresh fixture IDs/ledger and bounded deadlines. Tests/tooling must not run live stores or HTTP workers under ordinary deterministic discovery.
- Cover actual native duplicate adds (both types) and targeted observed lock/ordering checks as specified in Stage 02. Keep full add/remove/delete/compensation race matrix for the next workstream; do not fake comprehensive coverage through a subset.
- Verify no membership call invokes ingestion, Drive deletion, storage/Qdrant, embedding, retrieval or generation. Distinguish per-operation isolation from inherited production startup dependencies.
- Preserve inherited auth, Drive, Project CRUD, File/Folder Ask and SSE regressions, existing client and all verified schema/lifecycle contracts. No new dependencies or live provider tests.

### R08 — Prepare Deployment, Preservation & Documentation Reconciliation

- Prepare exact Stage 02 proposal with fresh resource names/allow-list, candidate base and package parity plan, isolated database/HTTP fixtures, native lock probes, protected backup, normal target verification, promotion and cleanup gates.
- Use current `atlas-server:latest` as proposed retained base only after exact identity, source/dependency/configuration compatibility checks. No automatic download/rebuild of dependency/model layers, no production build-input changes.
- Plan new server image and replacement container; remove previous latest image only after accepted normal deployment and exact dependency/reference inspection. Preserve PostgreSQL/Qdrant, normal schema, networks, cache and unrelated resources; no normal migration.
- Prepare bridge checkpoint measurements, exact before/after comparison and final state restoration; no transferred exception or network repair.
- Complete Section 10's eight-document Stage 01 audit; record actual local results and unrun runtime requirements in CONTEXT/MANUAL. STOP for review.

## 7. Stage 01 — Implementation & Local Acceptance

**Local only, after explicit implementation permission.** Implement R01–R08, then execute the following checks in order where applicable.

| Check                         | Required Action / Evidence                                                                                                                                                                                                          |
| ----------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Preflight                     | Actual branch/HEAD/diff/status and pre-existing edit inventory; verify local prerequisites and approved scope                                                                                                                       |
| Focused Tests                 | New membership tests plus existing API inventory, Project persistence/CRUD, auth/validation and applicable CORS tests; record actual names/counts/results                                                                           |
| Full Deterministic Regression | Existing MANUAL Section 3/8 loader: `test_01` plus every `test_06` onward, with fake `.env.test` loaded before imports; include all configuration classes and new tests                                                             |
| Offline Safety                | `HF_HUB_OFFLINE=1`, `TRANSFORMERS_OFFLINE=1`; inspect tests for side effects; real-model/extraction tests 02–05 and `tests.run` excluded, explicitly NOT RUN                                                                        |
| Typing / Syntax               | Existing cached Pyright with project interpreter and appropriate installed typeshed (MANUAL Section 8), target changed Python/test/helper files; `compileall` or AST checks over changed/new files; no tool/dependency installation |
| Contract Audit                | Exact 30 operations, unchanged 24 inherited operation/component contracts, six new routes/DTOs, unchanged model metadata/head and only approved CORS delta                                                                          |
| Patch / Security              | Review tracked and untracked contents; encoding/formatting, secret-exposure scan, protected source/config/user edits and `git -c core.safecrlf=false diff --check`; applicable client documentation formatting only                 |
| Documentation                 | Reconcile all eight documents, actual local commands and evidence, Axx ledger and exact Stage 02 proposal                                                                                                                           |

- Use the existing environment/interpreter and test fixture conventions; do not edit private `.env`, blank `.env.example`, `.env.test` or deployment/dependency inputs without separate need and approval. Historical 392 tests are baseline evidence, not the required exact new count.
- No Docker, live PostgreSQL/Qdrant, native network HTTP, database migration, provider call, model download, production deployment, resource deletion or Git write. Deterministic local ASGI/SQLite/mocks are not native PostgreSQL or actual HTTP acceptance.
- Record actual failures, corrections and unrun checks. A failing required local check is not a completed acceptance gate. If an essential check cannot run, explain the blocker; do not silently skip or weaken tests.
- Update active status to `BUILDING` at the authorized implementation/local checkpoint. Report code-complete/runtime-unverified boundary, not VERIFIED.

**STOP — awaiting human code review and separate Stage 02 GO.**

## 8. Stage 02 — Integrated/Runtime Acceptance (Requires Separate Approval)

**NOT AUTHORIZED by this Amendment.** Obtain explicit owner approval after Stage 01 review for exact runtime resources, operations, fixtures, backup, deployment, server-image/container deletion and restoration. No prior execution permission carries forward.

### Proposed Runtime Targets

| Resource                 | Proposed Action / Boundary                                                                                                                                                                    |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Docker Context / Compose | Re-identify actual context and project `atlas`; historical context `desktop-linux` is not current observation                                                                                 |
| Retained Server Base     | Verify actual `atlas-server:latest`, immutable ID, config and dependency/model compatibility; recorded AM02 prefix `962f21851046` only                                                        |
| Candidate                | Proposed temporary `atlas-server:projects-am03-stage02`; prove tag availability/ownership and approve exact identity before build                                                             |
| Isolated Database        | Fresh approved absent-before `atlas_projects_verify_<32 lowercase UUID hex>`; use existing migration to `0003_projects` on this database only                                                 |
| Temporary Server         | Fresh approved unique name and free loopback host port on existing Atlas network; production entrypoint/lifespan; explicit isolated PG target; no application/migration overlay               |
| Normal Database          | Actual configured Atlas DB, installed `0003_projects`, eight tables; read-only catalog verification, fresh backup, ledgered synthetic HTTP/SQL fixtures and exact cleanup only; no normal DDL |
| Normal Server            | Recreate only `atlas-server-1` from new accepted `atlas-server:latest`, preserving effective configuration and connection target                                                              |
| Old Server Image         | Retain current immutable image and rollback reference until normal acceptance; exact approved removal afterward                                                                               |
| PostgreSQL / Qdrant      | Retain images, containers and volumes; start/stop only as approved; no Qdrant writes or datastore replacement                                                                                 |
| Evidence                 | Fresh ignored private directory and exclusive fixture ledger(s), backups, source/package and runtime fingerprints; no reuse of historical names/log paths                                     |

### Execution Gates

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#1e1e2e', 'primaryColor': '#45475a', 'primaryTextColor': '#cdd6f4', 'primaryBorderColor': '#89b4fa', 'lineColor': '#a6adc8', 'secondaryColor': '#313244', 'tertiaryColor': '#181825', 'fontFamily': 'Inter, sans-serif'}}}%%
flowchart TD
    Base["Fresh Approval + Baseline"] --> Package["Build Candidate + Packaged Regressions"]
    Package --> Native["Isolated PG + Native HTTP + Locks + CORS"]
    Native --> G1{"Gate 1 — Isolated Acceptance"}
    G1 -->|PASS| Normal["Fresh Backup + Confirm Normal 0003 Unchanged"]
    Normal --> G2{"Gate 2 — Normal Target / Backup / Preservation"}
    G2 -->|PASS| Deploy["Promote Latest + Recreate Server Only"]
    Deploy --> Verify["Normal HTTP + Exact Fixture Cleanup"]
    Verify --> G3{"Gate 3 — Normal Deployment Acceptance"}
    G3 -->|PASS| Clean["Remove Exact Approved Obsolete Server Resources"]
    Clean --> Final["Restore States + Final Audit + Documentation"]
    G1 -->|FAIL / BLOCKED| Stop["STOP — Report; Preserve Recovery Options"]
    G2 -->|FAIL / BLOCKED| Stop
    G3 -->|FAIL / BLOCKED| Stop
    Final --> Result{"All Mandatory Gates Resolved?"}
    Result -->|Yes| Close["Amendment VERIFIED — Independent Closure"]
    Result -->|No| Stop
    class Base,Package,Native,Deploy,Verify,Final service;
    class Normal storage;
    class G1,G2,G3,Result caution;
    class Clean,Stop denied;
    class Close verified;
    classDef client fill:#2b3046,stroke:#89b4fa,stroke-width:1px,color:#cdd6f4;
    classDef service fill:#2c3642,stroke:#94e2d5,stroke-width:1px,color:#cdd6f4;
    classDef storage fill:#332e46,stroke:#cba6f7,stroke-width:1px,color:#cdd6f4;
    classDef verified fill:#2e363c,stroke:#a6e3a1,stroke-width:1px,color:#cdd6f4;
    classDef planned fill:#30323f,stroke:#b4befe,stroke-width:1px,color:#cdd6f4;
    classDef caution fill:#38362e,stroke:#f9e2af,stroke-width:1px,color:#cdd6f4;
    classDef denied fill:#39303d,stroke:#f38ba8,stroke-width:1px,color:#cdd6f4;
```

_Proposed approval-gated flow. Gate 2 is a normal target/backup check, not a migration gate. Any failure prevents dependent work; approved safe cleanup/restoration remains separately bounded._

### S02-P1 — Fresh Baseline & Scoped Authorization

- **Owner-approved AM03-only preservation boundary:** Exclude independently initiated Lightning containers, exclusive images, networks, volumes and project-specific runtime state from Atlas acceptance using verified project labels/identities/references; no Lightning stop/start/restart/recreate/remove/modify. Shared or ambiguously owned resources remain protected; an image used by Atlas is protected even if Lightning also references it. Capture a fresh Atlas-specific baseline and retain original Mongo FAILED/STOP evidence plus explicit disposition in CONTEXT. This boundary does not transfer to future Amendments.

- After Stage 01 STOP, obtain fresh approval of exact context, build/base/candidate, retained service starts/stops, isolated DB name and initialization, temporary server/port, fixtures, backup, normal deployment and old-image/container removal. Resolve any identity/reference mismatch before mutation.
- Capture private full logical normal PostgreSQL schema/rows/ownership/privileges/globals/database inventory and complete Qdrant collections/config/indexes/aliases/payloads/vectors. Capture Docker image/tag/digest/layer/container/configuration/network/volume/cache inventories and original service states. Protect credentials and existing private evidence.
- Capture Docker baseline before Docker mutations; start only approved retained datastores as needed for logical baselines, then capture those before any fixture/data writes. Record source/package hashes and exact original normal container/image references; inspect storage capacity and current configuration.
- Verify normal DB actual identity and current `0003_projects` catalog; no normal migration. Verify compatible existing Qdrant collection (1024-dimensional cosine) and cached startup assets before launching a production server. If startup would create/change collection or download models, STOP. No RAG/provider work.
- Pre-ledger exact synthetic owner/resource/Project IDs, reserved namespaces and any returned server-generated IDs; prove target/fixture absence. Fresh exclusive ledger and actual DB verification are mandatory before writes. Keep normal and isolated fixture namespaces distinct.

### S02-P2 — Package Candidate & Execute Deterministic Regressions

- Build affected server only, using freshly inspected compatible current latest as retained base. Preserve previous image under an exact authorized temporary rollback reference if needed before moving `latest`. Do not use removed AM01/AM02 historical tags as current build bases.
- Follow the successful retained-layer approach in MANUAL Section 10 when compatible: temporary ignored Dockerfile using a verified local tag, immutable base ID checked before/after, reviewed application/Alembic/migration inputs, `--pull=false --network=none`. Preserve requirements, production command/environment/port and dependency/model layers. Do not edit production Dockerfile/Compose or download models/dependencies to force success; STOP on incompatibility.
- Verify complete packaged file inventory and hashes against reviewed source, no application/migration mounts. Record image ID, layer relationship and package configuration; verify candidate identity before each use.
- Run the full deterministic selection in the immutable candidate with fake settings, offline flags and network disabled; only read-only test/reference mounts, no private credentials or app overlay. Confirm exact 30 operations, inherited 24 contract parity and all applicable regressions. Actual counts must be recorded.

### S02-P3 — Isolated Native PostgreSQL, HTTP, CORS & Targeted Lock Acceptance

- Create only the approved absent-before disposable database; explicitly apply existing `python -m alembic upgrade 0003_projects` against that isolated target. Verify native eight-table catalog/constraints/indexes match existing metadata. No downgrade/re-upgrade repetition unless separately justified and approved; prior evidence remains historical.
- Start the immutable candidate through production entrypoint/lifespan on the existing approved network, with actual isolated DB override, offline settings and approved loopback HTTP binding. Verify real health, image/configuration and actual database connection target before synthetic writes. No production source overlay or startup modification.
- Seed two verified owners, missing/unverified-user auth cases, multiple Projects (including empty and same-owner shared references), root/nested files covering all three states, top-level/nested/empty folders and unrelated resources. Use native SQL only for controlled synthetic setup/state transitions not available through APIs; distinguish these from actual Drive ingestion/deletion/compensation execution.

| Native HTTP / SQL Matrix | Required Observation                                                                                                                                                                                                                                                            |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Six Routes               | All methods/statuses, exact nested DTOs, empty 201/204 bodies, empty arrays and complete direct collections (including >100 memberships)                                                                                                                                        |
| Auth / Validation        | All six reject missing/invalid/expired and validly signed missing/unverified-user tokens before malformed path/query; authorized invalid input sanitized 422; unsolicited bodies have no authority                                                                              |
| Privacy / Ordering       | Missing/foreign Project identical 404; Project checked before target; missing/foreign File/Folder PUT identical respective 404; foreign/absent/deleted target removal indistinguishable 204 after Project auth                                                                  |
| Eligibility              | Owned root/nested processing/ready File PUT allowed; deleting rejected 409, including duplicate; existing owned empty/top-level/nested/overlapping Folder attachments allowed; virtual root excluded                                                                            |
| Idempotence              | New 201, duplicate 204, same row/original timestamp, re-add new timestamp; repeated removal 204; exact committed state                                                                                                                                                          |
| Independent References   | Same resource in multiple Projects and overlapping direct file/folder links independent; removing one or last link preserves canonical sources and empty Project                                                                                                                |
| Live Metadata            | Actual existing metadata rename/description updates reflected in membership GET; controlled committed File status transitions reflected including deleting; deleted synthetic canonical source reference absent via native cascade; no recursive expansion or Qdrant dependence |
| Preservation / Timestamp | All source fields and Project metadata unchanged by membership mutations; no unrelated mutation; Project DELETE cascade still association-only                                                                                                                                  |
| CORS                     | Actual HTTP PUT preflight with configured allowed origin and approved headers/credentials; disallowed-origin preflight rejected/no allow-origin grant; preserve old methods and settings; actual PUT still requires auth                                                        |
| Inherited Smoke          | Applicable auth, Project CRUD, Drive root/nested reads/metadata, File/Folder Ask readiness/ownership/validation and exact deterministic fallback/citations/done; no new Gemini call; no Qdrant writes                                                                           |

- Run focused native concurrency probes with separate PostgreSQL sessions and real HTTP workers, bounded waits and explicit ordering checkpoints. Reuse the observed-lock approach from `tests/projects_crud_http.py`; verify `pg_stat_activity` / `pg_blocking_pids` against actual blocker/worker, not sleeps alone.

| Targeted Probe                     | Required Evidence                                                                                                                                                                                                                         |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Concurrent Duplicate File PUT      | Competing eligible requests complete as one 201 and one 204; exactly one committed row and original attachment timestamp preserved                                                                                                        |
| Concurrent Duplicate Folder PUT    | Same independent native outcome for Folder relation                                                                                                                                                                                       |
| Project Lock / Add-Remove Ordering | Hold an owned Project row in an independent session; observe blocked membership mutation and controlled release; demonstrate one controlled competing add/remove ordering and resulting committed state; prove removal takes Project lock |
| File Lock                          | Hold canonical owned File row independently; observe eligible File PUT waiting on the File row after its Project lock, then controlled release and committed result; no full deletion race claimed                                        |

- Use separate ledgered cases for each probe; capture actual session/transaction order, responses, row/timestamp snapshots and deadlines. Timeout/deadlock/unobserved required lock wait is not PASS. Dispose connections and settle workers before cleanup. Full duplicate-removal, all competing add/remove permutations, attachment-versus-parent deletion and actual lifecycle/retry/compensation remain next workstream.
- Clean exact fixtures in finally paths, compare isolated rows to baseline, stop/remove only run-owned temporary server, dispose connections and drop only the successfully created isolated DB without FORCE; independently verify absence. Retain failure logs/ledgers. Compare complete normal PG/globals/DB inventory/Qdrant and protected resources after cleanup.
- **Gate 1:** Require package parity/regressions, native membership/CORS/lock evidence, isolated cleanup and preservation before normal backup/promotion. STOP on failure; do not promote a partially accepted candidate.

### S02-P4 — Protect Normal Data & Confirm Unchanged Installed Schema

- Re-identify exact configured normal target and accepted candidate. Confirm normal `0003_projects`, eight tables, verified constraints/indexes and current normal catalog/rows/globals against fresh baseline; no normal Alembic upgrade, downgrade, repair or DDL.
- Capture fresh protected full logical normal database backup (existing `pg_dump -Fc` workflow) and global-role metadata privately before normal fixture writes. Verify command success, archive readability and checksum; preserve original pre-migration backup and its recovery evidence separately. No credentials/backup contents in tracked evidence.
- No new recovery database or repeated migration-recovery rehearsal by default: no normal DDL is planned. Do not label the fresh backup restore-tested from historical rehearsal. If new recovery verification or restoration becomes necessary, STOP and seek separate approval; never restore/downgrade the normal DB or replay globals automatically.
- Prevent unrelated concurrent writes from invalidating acceptance/preservation: coordinate approved maintenance window/service states and verify safe normal target activity. Retain old image and rollback reference until successful normal acceptance.
- **Gate 2:** Confirm exact normal target/schema, fresh protected backup, preserved baseline and readiness for server-only promotion. STOP on drift or backup failure; no migration is authorized.

### S02-P5 — Promote Accepted Server & Verify Normal Deployment

- With explicit approval and Gates 1–2 PASS, tag accepted immutable candidate as `atlas-server:latest`; retain previous image via its approved rollback tag/reference. Recreate only normal server using existing Compose configuration, with no build/pull/dependency recreation. Inspect actual inputs first; established predecessor command (run only within approved scope):

```powershell
docker compose --env-file server/.env -f compose.yml up -d --no-build --pull never --no-deps --force-recreate server
```

- Confirm replacement normal container uses exact accepted image, intended effective environment/port/command/entrypoint/no-app-mount policy, existing Atlas network and retained datastore identities. Verify actual normal DB connection and native startup/health before fixtures.
- Repeat the applicable functional native membership HTTP matrix, including both types, status/DTOs, privacy, validation, eligibility, idempotence, live metadata, timestamps, actual PUT preflight and inherited CRUD/Drive/Ask smoke. Confirm all 30 deployed operations. Use fresh ledgered synthetic IDs/owners only; normal test data is temporary and must be exactly removed.
- Targeted concurrent lock probes remain isolated-only evidence; no requirement to repeat race tests on normal data. Do not claim normal concurrency or full lifecycle acceptance from this matrix.
- After exact normal fixture cleanup, verify complete schema/rows/ownership/privileges/globals/DB inventory and Qdrant state equal fresh baseline, accepted package parity, backup checksum and old-image retention. Record actual results and counts. No allowed normal schema/data delta.
- **Gate 3:** Require accepted normal deployment, actual HTTP/CORS, exact cleanup and data/resource preservation before obsolete image removal. If failed, retain old image, STOP/report and request any necessary recovery approval. No unapproved fallback or repair.

### S02-P6 — Replace & Consolidate Atlas Server Resources

- Only after Gate 3 PASS, remove the exact approved prior server image (the previous `latest` immutable ID) and its obsolete Atlas-only tags/digests. Old normal container is removed by the approved server-only recreation; if still present, remove only the exact approved obsolete container. Remove run-owned temporary server resources and candidate/rollback tags only after confirming new latest parity.
- Freshly inspect actual tags, IDs, digests and all container references; confirm no unrelated/shared workload references. Same-image Atlas digest aliases may be accounted for as in AM02; no unrelated alias deletion. If references prevent safe removal, retain/report and STOP rather than force.
- Require one current Atlas server image/tag `atlas-server:latest` and one normal server container referencing that exact new image; prove previous image ID and obsolete containers/tags absent. If the candidate unexpectedly matches the previous image ID, investigate/STOP; never delete the accepted image by assuming an ID differs.
- Preserve existing PostgreSQL/Qdrant images/containers/volumes, other Docker resources, networks and original builder-cache records. Only approved server replacement/removal and additive candidate build records are allowed. No system/image/volume/builder prune, forced removal, broad Compose teardown or datastore recreation.
- Previous image-level immediate rollback is intentionally removed only after normal acceptance. Record exact removed identities and retained protected database backup. Do not claim historical image layers are separately retained when only shared layers/cache remain.

### S02-P7 — Final Preservation, Diagnostic Checkpoints & Closure

- Apply the S02-P1 Lightning exclusion to every checkpoint; do not require independently initiated Lightning state/identity equality or restore its state. Preserve all Atlas resources/canonical data/datastores/volumes/networks and protected builder-cache records, subject only to previously approved exceptions and explicitly authorized Atlas changes. Preserve shared Docker configuration/resources, never global prune/destructive cleanup. Validate exact authorized Atlas endpoint/counter changes; unexpected Atlas attachments or unexplained shared-resource changes require STOP. Exclusion is not authority to mutate Lightning/shared resources or to convert historical FAILED comparisons to PASS.

| Checkpoint                                | Required Observation                                               |
| ----------------------------------------- | ------------------------------------------------------------------ |
| Before any Docker mutation                | Default `bridge` ID/configuration and Atlas/other network baseline |
| After retained service startup            | Record bridge/network comparison                                   |
| After candidate build                     | Record bridge/network comparison                                   |
| After isolated container/database cleanup | Record bridge/network comparison and normal datastore equality     |
| After normal server recreation            | Record bridge/network comparison                                   |
| After obsolete image removal              | Record bridge/network comparison                                   |
| After service-state restoration           | Final full resource/network comparison                             |

- Capture actual IDs and comparable configuration at each checkpoint to localize any observed change; timing correlation is not proof of cause. Use read-only observation, no bridge repair/recreation or topology change.
- Under the owner-approved AM03 Stage 02-only conditional exception, changes exclusively to default bridge ID/creation time remain literal FAILED comparisons with exact observed before/after values and cause unestablished recorded in CONTEXT; continue without repeated approval only when every other protected network configuration/resource/data field is verified unchanged. Keep every intermediate checkpoint and do not modify/repair/recreate the bridge. STOP for any outside discrepancy, unreliable preservation evidence or failed connectivity/application acceptance. Approved safe fixture cleanup/restoration remains bounded by existing authority. No earlier PLAN_01/AM02 exception or automatic future-Amendment transfer applies.
- Repeat full normal PostgreSQL schema/rows/privileges/globals/database inventory and complete Qdrant comparison after all synthetic writes/cleanup. All existing data/schema/configuration must match; record only narrowly justified nonsemantic serialization normalization, never exclude unexplained changes.
- Restore original approved running/stopped states for replacement server and retained datastores (unless owner explicitly approves a different final state). Verify final identities, image/tag/container inventory, networks/volumes, original cache records, unrelated resources, backup/source hashes and exact absence of all temporary fixtures/resources.
- Record full actual commands, statuses, logs, native results, package/normal deployment identity, chronological gate snapshots, cleanup and exceptions. Compare fresh results, not stale historical counts or IDs. Complete Section 9 and eight-document reconciliation; independent Amendment status only after all mandatory gates resolve.

## 9. Acceptance Criteria & Evidence Matrix

All criteria are **unchecked and unassessed** at authoring. Check only upon evidence-backed completed acceptance disposition. `S1` = Stage 01; `S2` = separately authorized Stage 02. Use actual commands, exit codes, counts, observed state and evidence paths; keep sensitive evidence private.

### Implementation & Local Acceptance

- [x] **A01 (S1) — Entry & Scope:** Actual expected checkout and preserved pre-existing edits; verified local 24-operation/eight-table prerequisite, approved decisions and exact change inventory established; no live/Git mutation.
- [x] **A02 (S1) — Membership DTOs:** Exact composed canonical DTOs/list envelopes, unchanged existing schemas and bodyless/strict query contract proved by focused tests and OpenAPI inspection.
- [x] **A03 (S1) — Coherent Reads:** One owner-scoped statement per collection; empty/foreign/missing distinction, all lifecycle states, direct-only complete lists including >100, current metadata and no per-item loads; negative/integrity handling tested.
- [x] **A04 (S1) — File Attachment:** Processing/ready new/duplicate behavior, deleting new/duplicate rejection before insertion, Project-first owner checks, exact error and committed-outcome mapping covered by deterministic tests and compiled SQL.
- [x] **A05 (S1) — Folder Attachment & Removal:** Owned folder eligibility and conflict behavior, no explicit Folder lock, idempotent exact scoped removal without target lookup, empty Project and independent reference preservation tested for both types.
- [x] **A06 (S1) — Transaction & Timestamp Invariants:** Required Project→File lock sequence, exact composite conflict targets and `RETURNING`, no explicit read/target-removal locks, commit-before-success and rollback/sanitized failure tests; no metadata timestamp or source mutation.
- [x] **A07 (S1) — Auth, Privacy & CORS:** All six auth-before-validation, missing/foreign equivalence, no body authority, strict path/query, existing errors and new exact FILE_DELETING mapping; only approved CORS method delta with positive/negative local checks.
- [x] **A08 (S1) — API & Scope:** Exactly 30 application operations and unchanged 24 inherited operation/component contracts; six new routes documented including bodyless 201/204; unchanged models/migrations/auth/Drive/RAG/client/dependencies and no external call from membership operations.
- [x] **A09 (S1) — Regression & Static Checks:** Applicable focused/full deterministic selection passes with configuration classes; typing/syntax, patch/security/format checks and preserved user edits; actual results and unrun real-model/runtime checks recorded.
- [x] **A10 (S1) — Human Review STOP:** Actual local acceptance ledger and eight-document checkpoint, exact Stage 02 proposal including new server replacement/cleanup and approvals; stop without runtime actions.

### Isolated Runtime Acceptance

- [x] **A11 (S2) — Fresh Authority & Baselines:** Explicit exact approval, current source/target/resource identities, protected full PG/Qdrant/Docker baseline, bridge checkpoint and exclusive ledger/absence proof before applicable writes.
- [x] **A12 (S2) — Immutable Package:** Server-only compatible candidate, exact source/package inventory/hash/config parity and retained dependency/model layers, no app overlay/download; packaged deterministic regression and exact 30-operation contract tests pass.
- [x] **A13 (S2) — Native Isolated Target:** Existing migration applied only to approved isolated DB; exact eight-table native catalog, actual production startup/health/connection identity and native loopback HTTP verified; compatible existing Qdrant unmodified.
- [x] **A14 (S2) — Native Membership Reads & Eligibility:** Real HTTP exact direct DTOs/envelopes, empty/complete >100 collections, current metadata including deleting, processing/ready attachment, deleting duplicate 409, owned empty/nested folders and no virtual root; committed row evidence.
- [x] **A15 (S2) — Native Idempotence & Reference Isolation:** Both relation types return actual empty 201/204 outcomes, duplicate timestamp/row preserved, re-add new timestamp, repeated/absent removal succeeds, shared/overlap/last-link isolation and canonical source/Project timestamps preserved.
- [x] **A16 (S2) — Native Security & Transport:** All six actual HTTP auth-before-validation, privacy-equivalent 404s, Project-first attachment, absent/foreign removal non-disclosure, strict validation, no body authority, new error and no unauthorized row changes; actual allowed/disallowed-origin PUT preflight and inherited CORS contract.
- [x] **A17 (S2) — Targeted Native Concurrency:** Both typed concurrent duplicate PUT cases one 201/one 204 and one row; observed independent Project/File blocking with controlled release, one targeted competing add/remove ordering and actual final rows/timestamps; bounded checkpoints, no sleep-only proof. Full later matrix not claimed.
- [x] **A18 (S2) — Inherited Native Safety & Gate 1:** Applicable inherited CRUD/Drive/Auth/Ask smoke and native association-only cascade checks; exact isolated fixture cleanup, run-owned container/DB absence, normal datastore/resource preservation and Gate 1 evidence before promotion; no provider calls or Qdrant writes.

### Normal Deployment & Consolidation

- [x] **A19 (S2) — Normal Target, Backup & Gate 2:** Actual normal `0003_projects`/eight-table schema verified unchanged, fresh protected logical backup/global metadata and checksum/archive readability, prior recovery artifact retained; no normal DDL or unapproved restore; Gate 2 before promotion.
- [x] **A20 (S2) — Accepted Server Replacement:** Accepted new image becomes `atlas-server:latest`, replacement normal container uses exact image/config/normal connection target; previous image retained until acceptance; datastore resources retained.
- [x] **A21 (S2) — Normal Membership HTTP:** Actual normal deployed 30-operation inventory, applicable full functional six-route membership matrix, auth/DTO/privacy/eligibility/idempotence/live metadata/timestamps and PUT preflight pass using exact ledgered fixtures; native health and inherited smoke pass.
- [x] **A22 (S2) — Exact Normal Cleanup & Gate 3:** Exact normal synthetic fixture absence and full unchanged PG schema/rows/globals/inventory/Qdrant comparison; accepted package/deployment parity, protected backup and previous image still present; chronological Gate 3 PASS before obsolete-server deletion.
- [x] **A23 (S2) — Server Consolidation:** Exact approved old server image ID/tags and obsolete container removed without force/prune; temporary candidate/rollback references removed safely, one new latest server image/tag and one replacement normal server container retained; exact reference and absence evidence.
- [x] **A24 (S2) — Final Preservation & Restoration:** All required full before/after comparisons, intermediate bridge checkpoints, retained datastore/volume/network/cache/unrelated identities, normal schema/data, protected backups and approved final service states; only explicitly authorized server deltas and additive build records; no silently accepted mismatch.

### Documentation & Independent Closure

- [x] **A25 (S1+S2) — Documentation Reconciliation:** All eight reviewed documents have scoped active updates or exact evidence-backed no-op dispositions; chronological CONTEXT and reproducible MANUAL, 26 PLAN/19 PHASE IDs preserved, literal failed results and reviewer dispositions recorded.
- [x] **A26 (S2) — Independent Amendment Acceptance:** All required gates reconciled with actual evidence and any explicitly owner-approved narrow exception where policy permits; no unexplained FAIL/BLOCKED/NOT RUN; final status/checkboxes agree with ledger and later lifecycle/PLAN/PHASE work remains pending.

### PLAN Acceptance Contribution

| PLAN Criterion | Amendment 03 Evidence Boundary                                                                                                                                              |
| -------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| AC-11–14       | Direct active-file/folder admission, deleting rejection and actual idempotent insertion outcomes                                                                            |
| AC-15–18       | Independent explicit references, idempotent removal, live direct metadata and Project timestamp isolation; later lifecycle/cascade coverage still required where applicable |
| AC-19–20       | Persistence preservation and controlled native SQL-only observations, not full Drive deletion/retry or upload-compensation acceptance                                       |
| AC-21–22       | Required lock architecture and targeted native duplicate/ordering/lock evidence; comprehensive competing-operation and parent-deletion matrix remains later work            |
| AC-23          | Remaining six public operations and actual PUT CORS; preserve verified five CRUD and 19 inherited operations                                                                |
| AC-24–26       | Applicable local/package/native regressions, scope discipline, normal deployment and exact preservation evidence; independent full PLAN acceptance still pending            |

- Record `PASS`, `FAIL`, `BLOCKED`, `NOT RUN`; use `NOT APPLICABLE` only for explicitly irrelevant conditional checks with rationale (e.g. normal migration/recovery rehearsal is outside this scope). Do not infer runtime acceptance from local tests or earlier counts.
- A specifically approved narrow exception, where permitted by governance, retains the measured FAIL and exact scope of owner disposition. No automatic bridge waiver. All mandatory gates require actual evidence and authorized disposition before VERIFIED.

## 10. Documentation Reconciliation

Mandatory VERIFIED gate. Review all eight at both stages; update applicable active contracts/status only, preserve prior chronological results, accepted exceptions and superseded decisions. Do not force irrelevant edits.

| Document                                               | Required Audit / Update                                                                                                                                                                      |
| ------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `AGENTS.md`                                            | Active milestone, direct membership maturity, 24 → 30 inventory, scoped normal deployment/server replacement and remaining workstreams                                                       |
| `server/AGENTS.md`                                     | Membership route/DTO/error/eligibility/read/lock/idempotence and CORS contracts; deployed inventory/image/schema only when observed                                                          |
| `client/AGENTS.md`                                     | Confirm existing client routes/auth/transport unchanged and Project UI deferred; update milestone only if applicable                                                                         |
| `.agents/skills/rag/SKILL.md`                          | Confirm unchanged retrieval, scope, provenance, citations/SSE, provider and limits; precise no-op if unaffected; no new Project Ask contract                                                 |
| `prompts/PHASE_03/PHASE_03.md`                         | Direct membership maturity, lifecycle and PLAN_03/04 boundaries; PHASE BUILDING and all 19 criteria retained                                                                                 |
| `prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02.md`         | D-AM03.01–08, active membership/CORS and 30-operation maturity, approved normal deployment/cleanup only when executed; 26 criteria retained; remaining lifecycle/independent closure pending |
| `prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02_CONTEXT.md` | Append actual authorization, changes, commands/counts/failures, native evidence, gates, backup/preservation/cleanup, exception dispositions and statuses                                     |
| `prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02_MANUAL.md`  | Reproduce exercised local, isolated native/lock/CORS and normal deployment/cleanup procedures with guards, observed outcomes and limitations; label unrun proposals                          |

- Ledger: `(path, inspected section, applicability, changed section/diff OR exact justified no-op, evidence, reviewer disposition)`. No-op must be evidence-backed and reviewed, not presumed.
- Stage 01: record approved decisions and locally established source maturity only. Stage 02: record actual image/container/normal schema, exact old resource removals, bridge checkpoints and final disposition only after execution. Historical AM02 bridge exception remains literal FAIL with accepted qualification.
- Preserve earlier evidence bytes where possible; append corrections, don't overwrite failed runs. Reconcile all relative references and exact ordered 26 PLAN/19 PHASE criteria. No private credentials, data or raw backups in tracked files.
- At VERIFIED closure update Amendment status and check criteria that have completed evidence-backed disposition, including any specifically accepted exception with literal FAIL retained in ledger. Do not change criterion IDs or wording; do not precheck or omit closure checkboxes.

## 11. Approval, STOP/GO & Completion Rules

1. Planning approval authorizes this specification only. Stage 01 requires explicit implementation permission; Stage 02 requires fresh scope-specific GO after human code review. No future action is automatically authorized.
2. Stage 01 remains BUILDING at the local checkpoint; report actual code-complete/runtime-unverified state and STOP. No Docker, live fixtures, migrations, deployment, cleanup or Git writes before separate authorization.
3. Stage 02 must obey Gates 1–3. Approved normal server replacement and exact prior server image removal are the only planned non-additive Docker resource deltas. No normal database DDL, datastore replacement, global prune, force removal or network repair.
4. Unexpected source/schema/target drift, missing backup, incompatible startup/packaging, unsafe references, failed mandatory check or preservation discrepancy blocks dependent work. STOP/report exact evidence and seek owner resolution before changed action. Preserve recovery options until accepted replacement; do not invent recovery permission.
5. Default bridge ID/creation-time differences remain literal failures; the current explicit AM03-only conditional exception in S02-P7 governs continuation exclusively within those two fields. All other protected configuration/data/resources and application acceptance remain mandatory; STOP for outside discrepancies or unreliable evidence. No previous or future Amendment exception transfers, hidden waiver, blanket skip or conversion of FAILED to PASS.
6. Amendment 03 may become `VERIFIED` only after required acceptance, preservation disposition and documentation alignment. If source is complete but required runtime gates remain outstanding, `IMPLEMENTED` at most after the local BUILDING checkpoint. PLAN_02 and PHASE_03 remain `BUILDING`; full lifecycle/concurrency and independent PLAN acceptance remain pending even with all 30 operations deployed.
7. No unapproved stage/commit/push, branch change, PR, merge, next Amendment or later PLAN implementation.

## 12. Required Explain-Back

### Stage 01 — Report & Mandatory STOP

| Field          | Required Evidence                                                                                                                                                                                                          |
| -------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Checkout       | Actual branch/HEAD, index/staged/unstaged/untracked inventory, protected prior edits                                                                                                                                       |
| Implementation | Changed/new paths, six routes, exact composed DTOs, bodyless behavior, owner-scoped read shape, lock order, insert outcome, removals and error/CORS delta                                                                  |
| Decisions      | Applied D-AM03.01–07, unchanged auth/persistence/CRUD/lifecycle, explicit exclusions and any conflict/blocker                                                                                                              |
| Verification   | Exact local commands, exit codes, test names/counts, failures/corrections, security/negative/transaction/query-count tests, typing/syntax/diff and unrun checks                                                            |
| Acceptance     | A01–A26 ledger at current stage, evidence boundaries and PLAN criterion contributions; no native evidence invented                                                                                                         |
| Documentation  | Eight-document rows with changes/no-ops, actual CONTEXT/MANUAL updates and reviewer dispositions                                                                                                                           |
| Review Gate    | Exact candidate/base/image/container targets, isolated DB/name/port/ledger/fixtures, targeted native lock/CORS checks, backup, normal deployment and old-image cleanup, bridge checkpoints and required separate approvals |

End with **STOP — awaiting human code review and separate Stage 02 GO**.

Stage 01 and subsequent acceptance evidence are recorded in [CONTEXT](../PHASE_03_PLAN_02_CONTEXT.md). The original OpenAPI fixture is historical evidence; D-AM03.07 and D-AM03.08 define the only approved inherited-schema differences.

### Stage 02 — Only After Separate Explicit Approval

Additionally report:

- Actual scoped approval reference, fresh source/runtime identities, private baseline references, immutable package parity/layers and packaged test counts; actual failures and corrections.
- Native isolated catalog/HTTP/DTO/security/eligibility/idempotence/live metadata/CORS results; independent session ordering, blocker observations and actual committed rows/timestamps for targeted concurrency. Distinguish controlled SQL from actual Drive lifecycle; report unrun full race/compensation checks.
- Exact fixture/temporary server/DB absence and complete normal preservation, Gate 1 disposition; protected fresh backup and unchanged normal installed schema, Gate 2 disposition. No normal DDL or fresh restore-rehearsal claim.
- New latest image ID, replacement normal container ID/config/connection, actual normal HTTP/health/30 operations and cleanup; Gate 3 evidence before deletion. Report old image retained until this gate.
- Exact obsolete server image/tag/container identities removed and final inventory; retained PG/Qdrant/volumes/network/cache/unrelated resources, all bridge checkpoint observations, full normal PG/Qdrant equality, backup integrity and final service states. Report literal failures and explicit owner exceptions separately.
- Final A01–A26 and PLAN contribution ledger, all eight documentation dispositions, outstanding limitations and independent Amendment/PLAN/PHASE status. No automatic next task or Git action.
