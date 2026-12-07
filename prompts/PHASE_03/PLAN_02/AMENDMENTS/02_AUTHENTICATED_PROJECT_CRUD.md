# PHASE_03 PLAN_02 — Amendment 02: Authenticated Project CRUD

> **VERIFIED — OWNER-APPROVED PRESERVATION EXCEPTION.** Stage 02 packaged/native CRUD acceptance, backup/recovery, Gates 1–3, normal migration/promotion and exact server consolidation passed. The owner authorized closure with the narrow default-bridge ID exception; the literal comparison remains FAILED and its cause unestablished. All A01–A27 are reconciled, with A25 accepted by exception. See the final CONTEXT/MANUAL closure entry; PLAN_02/PHASE_03 remain BUILDING.

## 1. Amendment Control

| Field                 | Contract                                                                                                                                          |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| **PHASE**             | `PHASE_03 — Folder & Project RAG` (`BUILDING`)                                                                                                    |
| **PLAN**              | `PHASE_03_PLAN_02 — Projects Foundation & Membership` (`BUILDING`)                                                                                |
| **Amendment**         | `02 — Authenticated Project CRUD` (`VERIFIED`)                                                                                                    |
| **Work Type**         | `SERVER-ONLY`                                                                                                                                     |
| **Expected Branch**   | `phase-03/plan-02`; confirm actual checkout, no branch operations                                                                                 |
| **Prerequisites**     | Amendment 01 `VERIFIED` for packaged/disposable-native persistence; PLAN_01 `VERIFIED`; approved local governing documents                        |
| **Stage 01**          | Completed; local acceptance and mandatory review STOP satisfied before separate Stage 02 approval                                                 |
| **Stage 02**          | Executed — native acceptance, normal migration/deployment and consolidation passed; VERIFIED with owner-approved bridge-ID preservation exception |
| **Delivery Boundary** | Authenticated Project metadata management; 19 → 24 application operations; normal deployment of verified persistence and CRUD                     |

### Source References (Repository-Relative Paths)

- `prompts/PHASE_03/PHASE_03.md`
- `prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02.md` — Sections 5, 6, 8, 10–15.
- `prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02_CONTEXT.md` — Amendment 01 final Stage 02 and 2026-12-05 documentation closure.
- `prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02_MANUAL.md` — Applicable local checks and executed Stage 02 reproduction.
- `prompts/PHASE_03/PLAN_02/AMENDMENTS/01_CANONICAL_PROJECT_PERSISTENCE.md` — Verified predecessor.
- `AGENTS.md`, `server/AGENTS.md`; `client/AGENTS.md` and `.agents/skills/rag/SKILL.md` for inherited regression/documentation boundaries.

### Verified Starting State

| Surface         | Recorded Boundary (Historical Evidence, Not A Fresh Run)                                                                                                   |
| --------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Source          | Eight registered application tables; `0003_projects` head; approved File composite uniqueness and typed association constraints                            |
| Amendment 01    | All 22 criteria passed; 367 applicable local and 367 packaged deterministic tests; real PostgreSQL disposable migration/integrity matrix passed            |
| Normal Database | `0002_drive`, five application tables; normal upgrade intentionally unperformed                                                                            |
| Normal Server   | Original image/container retained, stopped; 19 public operations                                                                                           |
| Candidate       | `atlas-server:projects-am01-stage02`, recorded image prefix `44fdee8cebd3`; verified but unpromoted                                                        |
| Preservation    | Complete normal PG/Qdrant state and original Docker resources preserved; one candidate image and ten additive cache records allowed in the predecessor run |

- Use actual current local documents and checkout; the owner confirmed locally updated documents need not be pushed for implementation.
- Remote inspection establishes existing API/pipeline conventions only. It does not establish current local source, Git status, runtime identities or data.
- Amendment 01's historical counts, resource IDs and approvals are not fresh Amendment 02 evidence or reusable permissions.

## 2. Required Reading & Preflight

1. Read this **AMENDMENT first**, then current PHASE, PLAN, latest CONTEXT/MANUAL and verified Amendment 01. Read the final PLAN_01 closure selectively for inherited regression contracts.
2. Read root `AGENTS.md`, then `server/AGENTS.md`; inspect client instructions and applicable RAG contracts for affected regression/documentation boundaries. Automatically applicable instructions remain binding.
3. Inspect actual branch, HEAD, staged/unstaged/untracked inventory, relevant diffs and history. Preserve all pre-existing work. **STOP** on branch mismatch, unsafe overlap, missing prerequisite or material LOCKED conflict; do not switch, reset, stash, clean, stage or commit.
4. Confirm the approved Project persistence models, registered metadata, exact migration head and absence of existing Project APIs or unexpected schema drift in local source. Do not require the normal DB to be at head during Stage 01; its promotion is intentionally deferred to approved Stage 02.
5. Inspect only relevant current source/test/deployment inputs. The paths below are established starting points or predecessor-recorded paths; confirm their local contents and callers.

| Path / Surface                                                                                       | Inspection Focus                                                                            |
| ---------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| `server/app/models/postgres/{project,project_file,project_folder,file,folder}.py`                    | Verified model contracts and ownership/cascade keys                                         |
| `server/migrations/versions/`                                                                        | Linear head, exact `0003_projects` revision and unchanged predecessors                      |
| `server/app/routers/{folders,files,validation}.py`                                                   | Existing route conventions; authentication before parsing via `FileRoute`/`ValidationRoute` |
| `server/app/pipeline/{folders,files}.py`                                                             | Owner-scoped queries, explicit commits, UTC metadata and mutation-lock semantics            |
| `server/app/pipeline/auth/{current,access}.py`                                                       | Shared verified-user authority and token failure behavior                                   |
| `server/app/schemas/folders/`                                                                        | Metadata request/response/list/query conventions                                            |
| `server/app/errors/{api,auth,folder,postgres,handlers}.py`                                           | Existing sanitized API error contracts and registration                                     |
| `server/app/{main.py,core/runtime.py,core/lifespan.py,core/cors.py,db/postgres.py,db/qdrant.py}`     | Wiring, session lifetime, existing startup dependencies and unchanged CORS                  |
| `server/tests/test_33_projects.py`, `server/tests/projects_live.py`, `server/tests/postgres_live.py` | Recorded persistence tests and safe native acceptance helpers; verify actual paths          |
| `server/tests/`, `server/tests/run.py`, `server/.env.test`                                           | Targeted existing CRUD/auth/regression fixtures and offline-safe selection                  |
| Root `compose.yml`, server build/config inputs                                                       | Inspect source only in Stage 01; derive exact runtime proposal for Stage 02                 |

6. Confirm the approved authentication reconciliation (Section 5). Align the active PLAN contract before implementing; preserve historical results. If current local authentication differs materially from the inspected remote behavior or an approved inherited contract, **STOP** rather than silently changing the shared helper.
7. Record intended source/test/doc change inventory and Stage 02 proposal. No Docker/live database inspection in Stage 01 under this task; any separately needed live preflight requires its own permission. Do not read or expose private credentials unnecessarily.

**Evidence Hierarchy:** Actual current source and executed runtime evidence > authoritative technical documentation > approved PHASE/PLAN/Amendment > historical CONTEXT/MANUAL > discussion > labeled inference. A discrepancy requires reconciliation, not invented local evidence.

## 3. Objective & Observable End State

**Objective:** Deliver five authenticated, owner-scoped Project CRUD operations using the verified canonical persistence foundation, and verify their deployment on one current Atlas server image/container without losing existing data or unrelated resources.

### Required End State

- A verified user can create independent Projects, including empty Projects and duplicate display names.
- List and detail return only owned Project metadata; empty collections are valid.
- PATCH accepts only supplied name/description, preserves identity/owner/references and follows the existing metadata timestamp policy.
- DELETE hard-deletes only the selected owned Project and its associations; existing Drive resources and other Projects remain intact.
- Missing and foreign Projects produce identical privacy-safe 404 responses; authentication precedes request validation.
- Exactly 24 application-defined operations exist, preserving all 19 inherited operations.
- After approved Stage 02: actual PostgreSQL/native HTTP acceptance passes, normal database is at `0003_projects`, and the normal server runs the accepted package when started.
- Final authorized consolidation retains exactly one current `atlas-server:latest` image/tag and one normal Atlas server container; historical Atlas server tags/images and temporary/obsolete server containers are removed safely.
- PostgreSQL/Qdrant images, containers and volumes remain unchanged; approved additive PG schema is the only persistent application-schema change. Existing canonical data and all Qdrant content remain preserved.
- Amendment 02 closure is independent; PLAN_02 and PHASE_03 remain `BUILDING`.

## 4. Authorized Scope & Explicit Exclusions

### Stage 01 Implementation Scope (Only After Explicit Authorization)

- Project request, response, listing and strict query DTOs.
- Project domain pipeline, owner-scoped reads and locked mutations.
- Project route authentication, five public CRUD operations, new `PROJECT_NOT_FOUND` error and router registration.
- Focused deterministic tests, relevant inherited regression checks, runtime verification tooling where necessary and eight-document reconciliation.
- Reconcile the approved Project authentication error correction; no shared authentication behavior change.

### Stage 02 Scope (Separately Approved and Executed)

- Source-matched server candidate build; real PostgreSQL and actual HTTP isolated CRUD acceptance.
- Approved normal-database backup/recovery preparation and explicit `0002_drive` → `0003_projects` migration.
- Normal server promotion/recreation from the accepted image and normal-deployment verification.
- Exact obsolete Atlas server image/tag/container removal only after the replacement passes acceptance.
- Exact fixture cleanup, preservation comparison, service-state disposition and documentation closure.

### Explicit Exclusions

| Capability                                                                             | Boundary                                                          |
| -------------------------------------------------------------------------------------- | ----------------------------------------------------------------- |
| New schema, extra indexes, migration revisions or changes to verified `0003_projects`  | Excluded; only execute the existing revision in approved Stage 02 |
| Six membership operations, `FILE_DELETING`, PUT CORS extension                         | Later membership workstream                                       |
| Membership mutation logic, eligibility checks and Project→File lock orchestration      | Later membership workstream                                       |
| Normal Drive deletion/compensation integration and membership race matrix              | Later lifecycle/concurrency workstream                            |
| Project Ask, recursive resolver, retrieval limits, vector/index changes                | PLAN_03                                                           |
| Project SPA routes, hooks, schemas, stores, browser workflows                          | PLAN_04                                                           |
| Pagination, counts, sorting/filtering contracts, quotas, caching                       | Deferred                                                          |
| Shared auth changes, new dependencies/frameworks, new service abstractions             | Not authorized                                                    |
| PostgreSQL/Qdrant replacement, volume deletion, datastore resets, broad Docker pruning | Not authorized                                                    |
| Paid provider calls, model downloads, unrelated resource/Git operations                | Not authorized                                                    |

Any newly necessary material change requires owner approval before implementation. No future workstream stubs.

## 5. Inherited Contracts, Decisions & Invariants

### Approved Decision Ledger

| Decision                         | State    | Binding Outcome                                                                                                                                              |
| -------------------------------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| D-AM02.01 — Authentication       | `LOCKED` | Reuse `current()` unchanged; valid token with missing/unverified user is rejected as `401 INVALID_ACCESS_TOKEN`; reconcile Project PLAN wording              |
| D-AM02.02 — Runtime Strategy     | `LOCKED` | Isolated packaged/real-PG/native HTTP acceptance first; only then normal migration and server promotion                                                      |
| D-AM02.03 — Server Consolidation | `LOCKED` | After accepted normal deployment, retain only current `atlas-server:latest` and its normal server container; remove exact approved obsolete server resources |
| D-AM02.04 — Datastore Retention  | `LOCKED` | Retain existing PostgreSQL and Qdrant images/containers/volumes; PG schema migration only; unexpected replacement needs new approval                         |

**SUPERSEDED:** PLAN_02 Section 8's Project unverified-account `403 VERIFICATION_REQUIRED` entry is replaced by the inherited protected-resource `401 INVALID_ACCESS_TOKEN` contract. Preserve the existing `403 VERIFICATION_REQUIRED` authentication-flow behavior elsewhere. Do not change shared `current()`, token issuance, login, registration or existing protected-resource authentication. Record this explicit owner decision in PLAN/CONTEXT before code changes.

### Persistence & Domain Invariants

| Boundary            | Required Contract                                                                                                                                                                                            |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Canonical Authority | PostgreSQL owns UUID, owner, metadata and association state; server owns authenticated identity                                                                                                              |
| Project Model       | Existing `id`, `owner_id`, `name`, nullable `description`, `created_at`, `updated_at`; no extra fields or name uniqueness                                                                                    |
| Identity            | Server-generated UUID, immutable owner and creation timestamp                                                                                                                                                |
| Metadata Timestamp  | Creation assigns equal UTC timestamps; valid PATCH follows existing Folder behavior and updates `updated_at`, including same-value submissions; association changes/source renames/cascades do not update it |
| Associations        | Existing composite PKs, same-owner FKs, cascade toward association rows only; no ORM deletion of canonical sources                                                                                           |
| Read Policy         | Owner-scoped SQL, no explicit read lock, no promised ordering, full unpaginated metadata collection                                                                                                          |
| Mutation Policy     | One short transaction per operation; PATCH/DELETE lock owned Project row; commit before success; rollback on failure                                                                                         |
| RAG Boundary        | No Project CRUD ingestion, embedding, Qdrant read/write, retrieval or generation calls; ordinary HTTP/JSON only                                                                                              |
| Inherited Baseline  | Preserve 19 operations, File/Folder Ask, auth, Drive lifecycle, eight SPA URLs and existing client source                                                                                                    |

### Public API & Error Contracts

| Method | Path                     | Status | Successful Response   |
| ------ | ------------------------ | ------ | --------------------- |
| POST   | `/projects`              | 201    | `ProjectResponse`     |
| GET    | `/projects`              | 200    | `ProjectListResponse` |
| GET    | `/projects/{project_id}` | 200    | `ProjectResponse`     |
| PATCH  | `/projects/{project_id}` | 200    | `ProjectResponse`     |
| DELETE | `/projects/{project_id}` | 204    | Empty body            |

| Condition                                                                              | HTTP | Code / Message                                                       |
| -------------------------------------------------------------------------------------- | ---- | -------------------------------------------------------------------- |
| Missing, malformed, expired or invalid access token; missing/unverified canonical user | 401  | `INVALID_ACCESS_TOKEN` / `Invalid access token`                      |
| Missing or foreign Project (after valid authentication/input)                          | 404  | `PROJECT_NOT_FOUND` / `Project not found`                            |
| Invalid path/body/query (after authentication)                                         | 422  | `UNPROCESSABLE_ENTITY` / `Invalid request input`                     |
| PostgreSQL operation failure                                                           | 500  | Existing `POSTGRES_OPERATION_FAILED`                                 |
| PostgreSQL connection failure                                                          | 503  | Existing `POSTGRES_CONNECTION_FAILED` at its existing error boundary |

- Preserve structured `{"error": "...", "code": "..."}` responses and existing generic unexpected-error handling. Do not invent new connection/error mappings or expose driver diagnostics.
- `PROJECT_NOT_FOUND` is the only new application error; register its existing-style error class and central code/status mapping.
- Authenticate before validation via existing authenticated-route conventions. Do not expose invalid input details to unauthenticated callers.

## 6. Implementation Requirements

### R01 — Confirm Prerequisites & Reconcile Authentication

- Complete Section 2 preflight and record the actual local source/branch state.
- Consume Amendment 01 verified models/migration without reworking them.
- Reconcile D-AM02.01 in active PLAN text and affected instruction sections; leave historical evidence unchanged.
- No additional architecture decision is delegated. Report unexpected material conflict and STOP.

### R02 — Implement Project DTOs & Strict Validation

| DTO                   | Exact Contract                                                                                          |
| --------------------- | ------------------------------------------------------------------------------------------------------- |
| `ProjectCreate`       | Required trimmed nonempty `name`; optional nullable `description`, default null                         |
| `ProjectPatch`        | At least one supplied metadata field; non-null trimmed nonempty name when present; nullable description |
| `ProjectResponse`     | Exactly `id`, `name`, `description`, `created_at`, `updated_at`                                         |
| `ProjectListResponse` | `{ "projects": [ProjectResponse, ...] }`                                                                |
| `ProjectQuery`        | No supported query fields; reject extras using existing strict query-validation convention              |

- Follow existing Folder Pydantic conventions (`extra="forbid"`, `hide_input_in_errors=True`, response `from_attributes=True`, omitted-versus-null distinction).
- Trim descriptions; blank/whitespace/null normalize to null. Omitted PATCH description preserves existing value.
- Reject empty/whitespace/null names, empty PATCH, wrong field types and unknown fields including owner, UUID, timestamp, location or membership selectors. No new length maximum.
- Only create/patch define JSON metadata input. No mutation body contract for DELETE, no query scope selector on any endpoint; ignored/noncontract input must never become authoritative.
- Exclude owner, membership arrays/counts, paging metadata and RAG settings from responses.

### R03 — Implement Owner-Scoped Creation & Reads

- Use `postgres().session()` and existing synchronous SQLAlchemy models; follow existing explicit session/commit patterns.
- Create with server-derived owner, model UUID default and one timezone-aware UTC timestamp for creation/update. Flush for DTO construction and return only after commit succeeds.
- List only Projects of the current user; return a typed empty array envelope if none exist. Do not add order, limit, pagination or membership joins.
- Detail resolves `id` and `owner_id` together in SQL, not by fetching arbitrary data and filtering afterward. Missing and foreign are indistinguishable.
- Provide a narrow reusable owner resolver within the Project pipeline with explicit read/lock behavior; do not lock ordinary reads or introduce a generic repository layer.

### R04 — Implement Locked Metadata Update

- Resolve and acquire `FOR UPDATE` on the owned Project row in the same short transaction used for mutation.
- Apply only supplied name/description fields. Preserve ID, owner, created timestamp, membership rows and canonical sources.
- Set `updated_at` using the established UTC Folder patch policy for each valid PATCH; do not introduce value-diff semantics.
- Flush, construct the approved DTO, commit and then return. A failed flush/commit cannot acknowledge success; rely on existing session rollback/error sanitation.

### R05 — Implement Locked Project Deletion

- Resolve and lock the owned Project row; physically delete it and commit before returning 204 with an empty body.
- Rely on verified native FK cascades, not manual association cleanup loops or parent-directed ORM cascades.
- Preserve every canonical File/Folder, other Project and unrelated membership, including shared resource references.
- Missing, foreign and repeat DELETE return the same Project 404. No storage deletion, upload compensation or Qdrant calls.
- Stage 02 must prove native cascade through the actual endpoint using direct SQL-seeded, same-owner associations. Do not add membership APIs to create test data.

### R06 — Wire Thin Authenticated HTTP Routes & Error Registration

- Use a narrow `ProjectRoute` (or equivalent existing convention) extending `ValidationRoute` and invoking existing `current()` once before FastAPI parses path/query/JSON input. Pass only the authenticated user identity to the pipeline; never accept client owner identity.
- Reuse existing threadpool/synchronous handler conventions without blocking the async event loop.
- Register exactly five routes in the existing FastAPI application, with strict UUID path/query validation, DTOs and accurate response/status declarations. Use explicit empty `Response` for DELETE.
- Register `ProjectNotFoundError` in the existing error architecture and central map; preserve all inherited error codes, auth helpers and CORS configuration.
- Expected organization (convention, not new architectural layer): `schemas/projects/{__init__,requests,response,listing,query}.py`, `pipeline/projects.py`, `routers/projects.py`, `errors/project.py`, central error registration and `main.py`. Confirm actual local layout; no unused membership schemas or placeholders.

### R07 — Implement Focused Tests & Preserve Inherited Contracts

- Cover DTO normalization/validation, omitted/null PATCH, CRUD, duplicates/empty Projects, two-owner privacy, exact response keys, timestamps, repeated deletion and 24-operation inventory.
- Exercise all five routes with missing/invalid/expired tokens, missing and unverified users, invalid path/query/body where applicable; prove authentication precedes validation and rejected requests do not mutate state. Use a validly signed synthetic credential for the unverified-user case; never weaken actual token issuance.
- Test `FOR UPDATE` query construction for PATCH/DELETE, absence of explicit locks on reads, rollback and sanitized errors including commit failures. SQLite/mock tests do not prove native locking/cascades.
- Prove Project operations do not invoke ingestion, storage/vector operations, embedding, retrieval or generation after startup. Distinguish normal inherited lifespan initialization from per-operation behavior.
- Preserve the 19 inherited operations and existing client routes/transport. No new runtime dependencies or migration, auth, Drive/RAG or CORS source change.
- Prepare controlled real-PostgreSQL PATCH/DELETE serialization tests and isolated/normal HTTP fixture tooling as needed; no live execution in Stage 01. Use existing test helpers where suitable; keep verification-only tooling scoped and nonproduction.

### R08 — Prepare Runtime Promotion & Reconcile Documentation

- Prepare Section 8 exact resource/fixture/backup/recovery proposal before Stage 01 STOP. Do not perform any of it yet.
- Reuse the ignored `.env.test` workflow and safe deterministic regression selection. Preserve `.env.example`, private `.env`, dependency/build/Compose files and earlier test semantics.
- Reconcile all eight documents in Section 10 with actual implementation evidence. Record Amendment 01 historical verification and normal deployment distinction; no premature VERIFIED or new live result.

## 7. Stage 01 — Implementation & Local Acceptance

**Entry Condition:** Explicit owner authorization for Stage 01 on the expected local checkout. This prompt alone is not authorization.

1. Complete preflight, approved authentication reconciliation and source/test/doc inventory. STOP on unexpected conflicts or missing requirements.
2. Implement only R01–R08 within the approved scope. No migration edits or Docker/live operations.
3. Run focused Project DTO/pipeline/route/auth/transaction tests and relevant inherited suites. Use the existing `server/.venv` and fake ignored `.env.test` as documented in MANUAL; inspect scripts for side effects. If local fixture is missing, provision only according to the already documented fake-fixture procedure, without exposing real credentials or changing the production environment.
4. Run the established deterministic selection (test_01 and test_06 onward, including configuration classes and new Project tests). Set applicable offline model flags, use fake settings and avoid `tests.run` or real-model tests 02–05 in this stage. Record actual command, counts and exit statuses; no hard-coded expected test count of 367.
5. Execute relevant cached typing/static checks, Python syntax checks, OpenAPI inventory (24 operations), model/migration source preservation and `git diff --check`. Use existing configured/cached tooling only; do not install tooling or claim a typecheck from compilation. Inspect all changed and untracked files, encoding/whitespace, secret exposure and pre-existing edit preservation.
6. Record Axx evidence and PLAN contributions in CONTEXT, reproducible local procedures in MANUAL, and the eight-document ledger. Stage 02 entries remain NOT RUN. Prepare the operation-specific runtime proposal including actual required permissions, recovery strategy and exact planned cleanup.
7. **MANDATORY STOP — Stage 01 human code review.** Status `BUILDING`; report code-complete/runtime-unverified if applicable. No Stage 02 action until fresh explicit owner GO.

**Prohibited:** Docker access/start/stop/build, live SQL or Qdrant, migrations, provider calls, model downloads, destructive cleanup, deployment, Git mutations or later workstreams. A green local suite and prior approvals do not waive the STOP.

## 8. Stage 02 — Integrated/Runtime Acceptance (Requires Separate Approval)

> **EXECUTED WITH SEPARATE OWNER APPROVAL.** The owner approved the Stage 02 plan and explicitly instructed “Yes, implement Stage 02”. Gates 1–3, normal migration/promotion, exact server consolidation and stopped-state restoration passed. Final preservation found a default-bridge ID change; literal comparison remains FAILED and the owner subsequently accepted its narrow exception for VERIFIED closure. The following procedure remains the binding execution order for this recorded run; future runs require new approval.

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#1e1e2e', 'primaryColor': '#45475a', 'primaryTextColor': '#cdd6f4', 'primaryBorderColor': '#89b4fa', 'lineColor': '#a6adc8', 'secondaryColor': '#313244', 'tertiaryColor': '#181825', 'fontFamily': 'Inter, sans-serif'}}}%%
flowchart TD
    A[Approved Stage 02 + Baseline] --> B[Build Source-Matched Candidate]
    B --> C[Disposable PostgreSQL + Native HTTP]
    C --> D{Isolated Acceptance Passed?}
    D -->|No| Stop[STOP / Preserve / Report]
    D -->|Yes| E[Verified Backup + Normal 0003 Upgrade]
    E --> F[Promote latest + Recreate Server Only]
    F --> G{Normal Deployment Passed?}
    G -->|No| Stop
    G -->|Yes| H[Remove Exact Obsolete Server Resources]
    H --> I{Final Preservation + Inventory Passed?}
    I -->|No| Stop
    I -->|Yes| J[Reconcile Evidence + VERIFIED]
    class A,B,C,E,F service;
    class D,G,I caution;
    class H planned;
    class Stop denied;
    class J verified;
    classDef service fill:#2c3642,stroke:#94e2d5,stroke-width:1px,color:#cdd6f4;
    classDef verified fill:#2e363c,stroke:#a6e3a1,stroke-width:1px,color:#cdd6f4;
    classDef planned fill:#30323f,stroke:#b4befe,stroke-width:1px,color:#cdd6f4;
    classDef caution fill:#38362e,stroke:#f9e2af,stroke-width:1px,color:#cdd6f4;
    classDef denied fill:#39303d,stroke:#f38ba8,stroke-width:1px,color:#cdd6f4;
```

### S02-P1 — Fresh Baseline & Scoped Authorization

- Revalidate reviewed source/branch, Git inventory, actual Docker context, Compose project, effective nonsecret configuration and all target identities. Verify actual installed normal revision/catalog before any mutation; recorded `0002_drive` is historical, not a fresh observation. STOP on unexpected revision/schema drift or unsafe resource changes.
- Capture private full normal PostgreSQL schema/data/ownership/privileges, global roles/database inventory, complete Qdrant collection/configuration/index/payload/vector/alias state and Docker container/image/tag/network/volume/cache inventories. Record source and dependency hashes.
- Identify old Atlas server image IDs, every tag and dependent container (including stopped containers), image sharing/other references, runtime mounts and original service states. Do not infer safe deletion from an `atlas-server` tag alone.
- Obtain approval for exact fixture identities/namespace, candidate/disposable resources, temporary network attachment and HTTP binding where needed, backup location and recovery plan, migration window, normal server recreation, image/tag deletion list, and final running/stopped states. Start only approved retained services.

### S02-P2 — Package Candidate & Execute Deterministic Regressions

- Reuse the retained verified AM01 candidate layers if actual identity, compatible build inputs and dependency equality are established. Follow the successful retained-layer packaging precedent; prefer offline build with no pull/network where feasible. The normal Compose build cache miss is historical evidence, not a requirement to retry unnecessary downloads.
- Build only the affected server image, using the reviewed source, Alembic inputs and existing dependency/runtime configuration. Do not edit production Dockerfile/Compose/dependencies or mount application/migration source as a substitute for package parity. If the retained base is unsuitable or downloads are necessary, STOP for revised approval.
- Verify complete packaged app/migration/config/dependency file inventory and hashes, immutable image ID, expected dependency/model layers, entrypoint and nonsecret configuration parity. Run applicable packaged deterministic tests with fake settings, no network and read-only test/reference mounts where required. Verify 24 operations, no membership/Ask additions and inherited contracts.

### S02-P3 — Isolated Native PostgreSQL & HTTP Acceptance

- Use an approved absent-before, uniquely named disposable database on the retained PostgreSQL service. Create only ledger-owned resources; apply the verified migration to `0003_projects` explicitly and inspect actual native catalog/ORM agreement. No normal migration yet. Reuse proven guarded tooling where applicable, without reusing old fixture IDs/ledgers.
- Run the immutable candidate using normal production application startup/entrypoint with explicit disposable DB configuration. Verify the actual connection target before fixture writes; use isolated temporary server identity and nonconflicting approved HTTP endpoint. No source overlay, fake HTTP transport or replacement lifespan for native HTTP acceptance.
- Existing lifespan loads cached BGE-M3 and validates Qdrant; verify compatible cached assets and an already-existing compatible collection before startup. No creation/modification of shared Qdrant collection, index, point or alias; no downloads or provider calls. If normal startup requires any such operation, STOP for approval. Use controlled offline model-loading conditions without changing production behavior.
- Exercise the five endpoints over real HTTP with real PostgreSQL and two synthetic owners. Use actual authentication logic, separately labeled synthetic credentials and direct native fixtures for associations. Verify missing/unverified user and malformed/expired credential handling, auth-before-validation, strict input and response contracts, duplicate names, empty lists, privacy, metadata timestamps, repeated DELETE and committed row outcomes.
- Seed two independent same-owner Projects sharing canonical File/Folder references, plus an unrelated second-owner Project. Prove PATCH preserves all association timestamps/rows; DELETE cascades only the selected Project's references. Compare canonical resource rows and other Projects before/after. No ingestion or Qdrant fixtures required for Project CRUD.
- Prove native mutation serialization with independent PostgreSQL sessions, explicit synchronization checkpoints and bounded deadlines: held Project lock blocks PATCH/DELETE, competing PATCH/DELETE outcomes follow observed transaction order, deleted Project yields 404. No arbitrary sleep-only race claims. Test rollback/commit failure safely through deterministic controlled failure evidence; label injected failures separately from real HTTP/database evidence. Full membership/Drive lifecycle races remain later work.
- Confirm no per-operation embedding, storage/vector, retrieval or generation calls (source/call-boundary tests plus relevant runtime evidence); distinguish expected startup initialization. Clean exact fixtures/disposable database and temporary server resources using fail-closed ownership checks, without FORCE; verify absence and compare normal datastore baseline before proceeding.
- **GATE 1:** All mandatory isolated package/native/HTTP/cleanup checks pass, no unexplained preservation mismatch. Otherwise STOP; no normal migration/promotion or historical server cleanup.

### S02-P4 — Backup & Explicit Normal Database Upgrade

- After Gate 1 and under target-specific migration permission, establish a maintenance window with no concurrent application writes. Verify normal database identity, expected predecessor revision, relevant constraints/indexes and exact current canonical state. Preserve the old normal server image/configuration and keep the old normal server stopped during migration; do not delete rollback resources yet.
- Prepare a private, verified restorable backup covering normal PostgreSQL schema/data/ownership/privileges and required recovery metadata. Demonstrate recoverability on a separately approved disposable target, without restoring over normal data. Protect backups/credentials, retain them until owner-approved disposition, and record the exact recovery procedure before normal DDL. Check available storage and locking implications of the File unique index build.
- Execute the existing `0003_projects` revision explicitly against the confirmed normal database using the accepted package, not startup migrations or ad hoc SQL. No revision changes, conditional DDL, data backfill, old migration edits or normal downgrade. Verify new revision, exact eight application tables, File composite unique target, Project keys/FKs/indexes and metadata parity.
- Compare before/after canonical rows, unchanged existing schema/constraints except approved File target, new empty Project tables before synthetic testing, global roles and database inventory. Migration and Alembic revision are intended deltas; nothing else may silently change.
- **GATE 2:** Normal migration and preservation pass. On failure, stop and report actual transaction/revision state; no automatic destructive restore, downgrade or promotion. Execute recovery only under specific owner authority. Do not delete old server resources.

### S02-P5 — Promote Accepted Server & Verify Normal Deployment

- Point `atlas-server:latest` at the exact accepted AM02 immutable image; preserve old image IDs/tags or an explicit temporary rollback reference until Gate 3. Ensure normal Compose server references the accepted package. Recreate only the normal Atlas server container using the existing Compose configuration, no implicit build/pull/dependency recreation. Remove the superseded normal container as required for replacement; retain its recovery configuration and old image until deployment acceptance.
- Preserve retained PostgreSQL/Qdrant containers, images, volumes and network identities; no recreation, upgrade or reset of either datastore. Start retained services only as authorized. Verify correct normal database target, Qdrant compatibility, model-cache reuse, existing port/health/config and source/image/container identity. No production app source mount.
- Exercise normal native HTTP against the new server using exact approved synthetic fixtures, including two-owner CRUD, auth-before-validation, privacy, DTO/status fidelity, metadata update and Project cascade preserving shared canonical sources. Verify all 24 operations and relevant inherited auth/Drive/File/Folder Ask contracts using applicable packaged/deterministic regressions and normal HTTP smoke. No live Gemini calls, new Project browser workflow or full later membership/lifecycle acceptance. Label actual native HTTP versus injected-provider/ASGI evidence.
- Clean only exact normal synthetic IDs with owner/target checks; confirm all fixture rows absent and new Project tables returned to their expected pre-fixture state. Compare all pre-existing canonical rows, Qdrant state and allowed normal schema/config changes. No canonical user-data deletion, broad SQL cleanup or mutation of unrelated resources.
- **GATE 3:** Normal source-matched deployment, HTTP, regressions, backup/recovery readiness and exact allowed-delta preservation pass. If any fail, retain old server images/rollback reference; report mismatch and obtain recovery/correction approval. Do not clean up historical images.

### S02-P6 — Exact Atlas Server Image & Container Consolidation

- Only after Gate 3, and within the approved deletion inventory, remove obsolete Atlas server containers (if any remain) and temporary test containers. Confirm none are still necessary or reference unrelated workloads. Do not force-remove running/unreviewed containers or delete attached volumes.
- Remove obsolete `atlas-server` tags and unreferenced obsolete Atlas server image IDs; inspect current references first. Historical screenshot tags `projects-am01-stage02`, `am04-candidate`, `am03-candidate`, `am04-cached-base` and temporary AM02/rollback tags are candidates, not a blind deletion list. Shared image IDs must be handled as one image with multiple tags. Do not remove the accepted `latest` image, its required layers, builder cache or any image/tag needed by unrelated resources.
- No global image/system/volume/builder prune, force removal, Compose-wide teardown or unrelated Docker cleanup. If shared references, unavailable layer/cache preservation or unexpected resources prevent the exact final inventory, STOP and obtain a new owner disposition; do not widen deletion authority to force success.
- Verify final normal `atlas-server:latest` references the accepted immutable image and exactly one normal Atlas server container uses it. Exactly one distinct Atlas server image and one Atlas server tag remain in the approved application inventory; no obsolete/temporary server container remains. Shared filesystem layers/cache may legitimately remain; do not equate apparent image sizes with reclaimed disk space.
- Cleanup permanently removes the historical immediate image rollback options; the verified database backup/recovery artifacts and current accepted deployment evidence remain protected. Record removed tags, image IDs, container IDs and actual outcomes.

### S02-P7 — Final Preservation, Runtime State & Evidence Closure

| Resource                              | Expected Final Disposition                                                                                                                                        |
| ------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Normal PostgreSQL                     | `0003_projects`; exact approved additive DDL and revision delta; pre-existing canonical rows, ownership and privileges preserved                                  |
| Disposable Database / Fixtures        | Exact ledgered resources absent; no normal user-data deletion                                                                                                     |
| PostgreSQL Image / Container / Volume | Original identities/configuration retained                                                                                                                        |
| Qdrant Image / Container / Volume     | Original identities/configuration retained                                                                                                                        |
| Qdrant Data                           | All collections, indexes, aliases, vectors and payloads unchanged                                                                                                 |
| Atlas Server                          | One accepted image/tag `atlas-server:latest`; one replacement normal container; exact approved old resources removed                                              |
| Docker Networks / Builder Cache       | Preserve original networks and cache records; approved additive build cache allowed; no prune                                                                     |
| Unrelated Resources                   | Exact preservation, including any unrelated MongoDB/container/image/data                                                                                          |
| Service States                        | Restore approved final states (original running/stopped states unless explicitly changed by owner); if stopped, retain verified replacement for next normal start |
| Backup / Evidence                     | Retain private recovery artifacts, exact before/after comparisons and command/results ledger                                                                      |

- Compare against the fresh Stage 02 baseline, accounting only for explicit allowed deltas. Record literal differences, failures, approved exceptions and restoration outcomes. Prior PLAN preservation exceptions do not carry forward.
- Recheck package/container identity and final inventory after cleanup; verify no unauthorized resource or state changes. Do not infer runtime success from tag names, logs alone or source tests.
- Complete all acceptance criteria, applicable PLAN crosswalk and eight-document reconciliation. Mark Amendment 02 VERIFIED only when required evidence and approval gates pass. Normal deployment and consolidation are part of this Amendment's approved closure boundary, not optional follow-up work.

## 9. Acceptance Criteria & Evidence Matrix

Criteria began unchecked; A01–A10 retain Stage 01 evidence and applicable S2 checks below now match the Stage 02 ledger in CONTEXT. All A01–A27 are checked against executed evidence and the separately owner-approved preservation exception. A18/A23 are accepted with that resource qualification; A25 remains a literal FAIL accepted by exception, and A27 permits this documented disposition. A checked criterion means acceptance is reconciled, not that the failed comparison became PASS. S1 = local; S2 = separately authorized runtime; S1+S2 requires both evidence boundaries. Use `PASS`, `FAIL`, `BLOCKED`, `NOT RUN` or explicitly justified `NOT APPLICABLE` only where the contract permits. Record exact commands, exit codes, counts, evidence and limitations; never infer real PostgreSQL behavior from mocks.

### Implementation & Local Acceptance

- [x] **A01 (S1) — Preflight & Authority:** Actual expected branch/HEAD/status, verified persistence prerequisite, approved auth reconciliation and safe change inventory established. **PASS evidence:** recorded source/instruction checks, preserved existing edits and no Git mutation.
- [x] **A02 (S1) — Request & Response DTOs:** Trimmed nonempty name, nullable normalized description, omitted/null distinction, nonempty PATCH, strict unknown-field/type/query rejection and exact metadata-only DTOs. **PASS evidence:** focused positive/negative schema/route tests.
- [x] **A03 (S1) — Authentication Before Validation:** All five routes reuse unchanged shared auth; missing/invalid/expired token and missing/unverified user return approved 401 before invalid path/body/query disclosure, no mutation. **PASS evidence:** authenticated-route tests and unchanged auth source.
- [x] **A04 (S1) — Creation & Reads:** Server identity/timestamps, duplicate names/empty Projects, owner-filtered complete lists, exact detail and empty envelope. **PASS evidence:** deterministic domain/HTTP contract tests and SQL query inspection.
- [x] **A05 (S1) — Metadata & Deletion:** Supplied-field update, description clearing, same-value timestamp policy, immutable identity/owner/created_at, hard delete and repeat 404; no manual cascade or Drive deletion call. **PASS evidence:** deterministic pipeline/route tests; native cascade proof remains S2.
- [x] **A06 (S1) — Privacy & Errors:** Missing/foreign detail/PATCH/DELETE return identical 404 envelope; invalid authorized input returns sanitized 422; SQL failures roll back and cannot return success; existing DB error boundaries preserved. **PASS evidence:** two-owner tests, failure injection, response/row assertions.
- [x] **A07 (S1) — Transaction Policy:** Owner-scoped mutation queries use explicit Project row lock in same transaction, ordinary reads do not; commit-before-success and rollback demonstrated. **PASS evidence:** PostgreSQL query compilation/transaction tests; native blocking separately tested in S2.
- [x] **A08 (S1) — Route & Scope Integrity:** Exactly 24 application operations with 19 inherited unchanged; no membership/RAG/CORS/client/model/migration/dependency change; CRUD never calls external storage/provider paths. **PASS evidence:** OpenAPI inventory, targeted call-boundary tests and source diff review.
- [x] **A09 (S1) — Local Quality & Regressions:** Applicable focused and complete deterministic selection, configuration tests, relevant typing/syntax and diff/encoding/secret checks pass. **PASS evidence:** actual commands/results and exclusions; no model download or live dependency.
- [x] **A10 (S1) — Review STOP:** Local implementation/evidence complete, Stage 02 exact proposal and approvals required reported, no unauthorized runtime/Git work. **PASS evidence:** actual human-review handoff and unrun S2 ledger.

### Isolated Runtime Acceptance

- [x] **A11 (S2) — Scoped Approval & Fresh Baseline:** Exact operation/resource permissions precede all live work; actual target identities, private data/resource inventories, absence-before fixture ledger and recovery plan established. **PASS evidence:** user approval and baseline artifacts.
- [x] **A12 (S2) — Packaged Server Parity:** Reviewed server code and migration/config/dependency inputs exactly match immutable candidate; retained model/dependency layers compatible; applicable packaged regression suite passes and 24-operation inventory verified. **PASS evidence:** actual build logs, hashes/image identity and packaged test results, no app-source overlay.
- [x] **A13 (S2) — Disposable Native Head & Startup:** Approved disposable target upgraded to `0003_projects`, exact native catalog/ORM agreement, real production startup and native HTTP against correct target, no shared Qdrant mutations/downloads/provider calls. **PASS evidence:** migration/catalog/connection/startup and actual HTTP observations.
- [x] **A14 (S2) — Native CRUD & Ownership:** All five endpoints on real PostgreSQL satisfy exact statuses/DTOs, duplicate names, empty list, server identity and two-owner privacy; persisted rows match responses. **PASS evidence:** actual HTTP + committed SQL assertions.
- [x] **A15 (S2) — Native Validation & Authentication:** Actual HTTP proves approved 401 before validation, verified-user 422, missing/foreign 404 equivalence and no unauthorized mutation. **PASS evidence:** real credential/HTTP and before/after row checks.
- [x] **A16 (S2) — Native PATCH & Cascade:** SQL-seeded same-owner typed memberships persist through PATCH unchanged; selected Project DELETE removes only its references; shared canonical sources, unrelated Projects and memberships preserved; repeat delete 404. **PASS evidence:** actual HTTP and exact native committed rows/timestamps.
- [x] **A17 (S2) — Native Project Locking:** Independent PG sessions with controlled checkpoints show PATCH/DELETE wait for owned Project row lock and final result follows observed transaction order, no lost/corrupt state. **PASS evidence:** bounded synchronization/transaction logs and resulting rows; no sleep-only proof.
- [x] **A18 (S2) — Isolated Cleanup & Gate 1:** Exact disposable resources removed/absent; normal PG/Qdrant data unchanged, no unintended resource change; all isolated acceptance passed before normal promotion. **PASS evidence:** independent absence/preservation checks and recorded gate disposition.

### Normal Deployment & Consolidation

- [x] **A19 (S2) — Backup & Recovery Readiness:** Approved maintenance/backup/recovery plan established before DDL; recoverability verified on approved disposable target, protected backup retained, normal DB identity/predecessor confirmed. **PASS evidence:** backup/recovery rehearsal and baseline records, no normal restore/downgrade.
- [x] **A20 (S2) — Normal Additive Upgrade:** Explicit approved normal `0002_drive` → `0003_projects` using accepted package; exact eight-table catalog and approved constraints; existing canonical rows, globals and unrelated schema preserved. **PASS evidence:** actual migration exit/result, native catalog/row comparison and Gate 2 PASS.
- [x] **A21 (S2) — Normal Server Promotion:** `latest` points to accepted AM02 immutable image; recreated normal server uses that image/config/target, no datastore recreation or app-source mounts; old image rollback references retained until Gate 3. **PASS evidence:** immutable image/container/Compose identities and health/startup observations.
- [x] **A22 (S2) — Normal HTTP Acceptance:** Actual normal HTTP proves five CRUD operations, privacy/auth/validation, metadata and cascade outcomes with synthetic owners; 24 operations and applicable inherited regressions pass, exact normal fixture cleanup. **PASS evidence:** native HTTP, committed rows and labeled regression results; no live Gemini or future Project features.
- [x] **A23 (S2) — Accepted Deployment Before Cleanup:** Normal migration/package/HTTP and exact allowed-delta preservation pass; backup/recovery retained and old images remain available until Gate 3. **PASS evidence:** recorded successful gate and chronological resource inventory before removal.
- [x] **A24 (S2) — Exact Server Consolidation:** Only approved obsolete Atlas server resources removed, final one `atlas-server:latest` image/tag and one normal container referencing accepted image, no obsolete/temp server containers, no force/prune/unrelated deletion. **PASS evidence:** exact removed IDs/tags and final inspected inventory.
- [x] **A25 (S2) — Final Data & Resource Preservation:** Exact canonical PG rows, Qdrant content/config, retained datastore identities/volumes, networks, original cache records and unrelated resources preserved; approved schema/server changes only; fixtures absent and service states restored to approved disposition. **PASS evidence:** fresh full before/after comparisons, cleanup and final state audit.
- [x] **A26 (S1+S2) — Documentation Reconciliation:** Eight-document ledger accurately aligns approved auth correction, code maturity, actual deployment and resource changes, historical failures and criteria. **PASS evidence:** Stage 01 and final refreshed file-by-file ledger, preserved PLAN/PHASE IDs and reviewer dispositions.
- [x] **A27 (S2) — Independent Closure:** All mandatory A01–A26 gates passed or specifically approved documented exceptions where permitted; Amendment 02 VERIFIED, PLAN_02/PHASE_03 BUILDING, no unauthorized Git or next workstream. **PASS evidence:** final acceptance ledger and independent status reconciliation; unrun mandatory deployment/cleanup cannot count as verified.

**Final preservation disposition:** The owner authorized the documented default-bridge ID exception after confirming it did not block implementation or functional tests. A25 remains FAIL as measured; A18/A23 retain this qualification and A27 closes under its explicit exception rule. This disposition applies only to this Amendment/run, not future preservation checks. See CONTEXT “Accepted bridge-ID exception and VERIFIED closure”.

### PLAN Acceptance Contribution

| PLAN Criterion | Amendment 02 Evidence Ownership                                                                                                          |
| -------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| AC-01          | Normal deployment adds fresh upgrade/preservation evidence to Amendment 01's disposable evidence                                         |
| AC-02–05       | Inherit verified Amendment 01 native schema/integrity/reversal evidence; recheck deployed catalog, no new normal downgrade               |
| AC-06–10       | Primary CRUD ownership: creation, reads, metadata, deletion and privacy                                                                  |
| AC-18          | Metadata-only timestamp behavior and preservation of SQL-seeded references; membership mutation/source lifecycle portions remain pending |
| AC-23          | Five of eleven Project operations; approved auth correction; membership/PUT CORS portion pending                                         |
| AC-24–26       | Applicable regression, scope, normal deployment and preservation evidence; full PLAN acceptance remains later                            |

Do not promote later membership/lifecycle/concurrency or complete PLAN criteria solely from these results. Preserve all 26 PLAN and 19 PHASE criterion IDs.

## 10. Documentation Reconciliation

Mandatory VERIFIED gate; inspect all eight documents, update affected active contracts/status and record exact justified no-op evidence for unaffected areas. Preserve all prior chronology, failed observations, approved exceptions and superseded contracts.

| Document                                               | Required Audit / Update                                                                                                                                                                     |
| ------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `AGENTS.md`                                            | Active milestone, Project CRUD maturity, operation inventory, normal deployment boundary and scoped server cleanup decision                                                                 |
| `server/AGENTS.md`                                     | Project router/schema/pipeline/error/auth contracts, locked mutation policy, 24 operations, installed schema and accepted deployment when observed                                          |
| `client/AGENTS.md`                                     | Confirm existing client routes/auth/transport unchanged, Project UI deferred; update current milestone if applicable                                                                        |
| `.agents/skills/rag/SKILL.md`                          | Confirm no change to retrieval, provenance, scope, citations/SSE or provider contract; record precise no-op if unaffected                                                                   |
| `prompts/PHASE_03/PHASE_03.md`                         | Project CRUD workstream maturity, persistence/deployment distinction, PLAN/PHASE remain BUILDING, all 19 criteria unchanged                                                                 |
| `prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02.md`         | Approved D-AM02.01–04, error correction, workstream state, 24/30 inventory distinction, normal migration/promotion and authorized preservation delta only when executed; retain 26 criteria |
| `prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02_CONTEXT.md` | Append actual authorization, changes, commands/results, failures, source/package/runtime identity, gates, fixture/backup/preservation/cleanup evidence and statuses                         |
| `prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02_MANUAL.md`  | Reproduce exercised local, isolated native and normal deployment/cleanup procedures with safety, exact observed outcomes and remaining limitations                                          |

- Ledger: `(path, inspected section, applicability, changed section/diff OR exact justified no-op, evidence, reviewer disposition)`. Review all eight at both stages. Do not force irrelevant edits or rewrite historical evidence.
- Stage 01: reconcile approved decisions and locally established implementation only; record normal deployment/cleanup as NOT RUN.
- Stage 02: reconcile actual normal installed revision, exact accepted image/container and removed resources only after execution; record approved deltas, backup and final service states. Do not copy historical image IDs as current ones.
- Upon evidence-backed VERIFIED closure, update Amendment control/status and check only criteria proved passed, matching final CONTEXT ledger; retain criterion wording/IDs. Record any exception literally. Do not repeat Amendment 01's closure-checkbox omission.

## 11. Approval, STOP/GO & Completion Rules

1. Planning decisions authorize the specification only. Stage 01 requires explicit implementation permission; Stage 02 requires fresh operation-specific GO after human code review.
2. Stage 01 checkpoint remains BUILDING; explain code-complete/runtime-unverified state and STOP. No normal migration, build, service operation, live fixture or cleanup before separate approval.
3. Stage 02 obeys Gates 1–3 and exact cleanup ordering. Approved server recreation and obsolete Atlas server image removal narrowly supersede preservation of those specific server resources only. No general permission to delete other images/containers, volumes, networks or cache.
4. A migration failure, unexpected installed revision, missing backup/recovery readiness, resource drift, unsafe shared image reference, Qdrant incompatibility or failed mandatory check blocks further dependent work. STOP/report; no automatic normal restore/downgrade, force removal, new architecture/dependency or wider cleanup. Seek owner approval for any needed changed action.
5. Keep `FAIL`, `BLOCKED`, `NOT RUN` and actual exceptions distinct. A specific approved exception where permitted does not turn a failed comparison into PASS. Normal deployment/consolidation are mandatory in the approved scope; do not silently revert to isolated-only closure.
6. Amendment 02 may become VERIFIED only after required acceptance and document alignment. PLAN_02/PHASE_03 remain BUILDING; membership, lifecycle and integrated closure still pending.
7. No unauthorized commit, stage, push, branch change, PR, merge or next Amendment implementation.

## 12. Required Explain-Back

### Stage 01 — Report & Mandatory STOP

| Field          | Required Evidence                                                                                                                                                |
| -------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Checkout       | Actual branch/HEAD, staged/unstaged/untracked inventory and preserved user edits                                                                                 |
| Implementation | Changed/new files, five routes and DTO/error shapes, owner resolution, mutation locking, commit/rollback, timestamp and cascade behavior                         |
| Decisions      | Applied D-AM02.01–04, superseded 403 Project contract, preserved auth and persistence; any unexpected blocker                                                    |
| Verification   | Actual local commands, exit statuses, counts, failures/corrections, negative/security tests, typing/static/diff results and unrun items                          |
| Acceptance     | A01–A27 ledger with evidence and affected PLAN contributions; no fresh native claims                                                                             |
| Documentation  | Eight-document changes or exact justified no-ops; chronological CONTEXT/MANUAL evidence                                                                          |
| Review Gate    | Exact candidate, disposable DB, fixtures, normal backup/migration, server promotion, old-resource cleanup and restoration proposal; approval categories required |

End with **STOP — awaiting human code review and separate Stage 02 GO**.

### Stage 02 — Only After Separate Explicit Approval

Additionally report:

- Actual approval reference, fresh resource identities/baselines, source/package parity, candidate build method and regression results; preserve failures and corrections.
- Isolated native PG/HTTP results, owner/privacy/validation/CRUD/cascade/locking proof, fixture absence and Gate 1 disposition.
- Backup/recoverability evidence, exact normal migration command/target, actual catalog/row comparison and Gate 2 disposition.
- Normal replacement server identity, `latest` image parity, actual native HTTP/health/regression evidence, exact fixture cleanup and Gate 3 disposition before deletion.
- Exact obsolete tags/images/container IDs removed, final image/tag/container inventory, original datastore identities/volumes, full allowed-delta PG/Qdrant/Docker preservation and final service states. Report any remaining historical image due to shared references as a blocker, not a successful consolidation.
- Final A01–A27 and affected PLAN evidence ledger, eight-document reconciliation, remaining risks and independent Amendment/PLAN/PHASE maturity. No automatic Git operation or later workstream.
