# PHASE_03 PLAN_02 — Amendment 01: Canonical Project Persistence & Relational Integrity

> **TASK CONTRACT — APPROVED SCHEMA DECISION.** This Amendment defines the first PLAN_02 workstream, including the owner-approved File composite uniqueness fix. Amendment 01 is `VERIFIED` after separately approved Stage 02 packaged/disposable-native acceptance; see PLAN_02 CONTEXT/MANUAL. Normal database upgrade/server promotion and later workstreams remain outside that completed scope.

## 1. Amendment Control

| Field                 | Contract                                                                                                                                                    |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **PHASE**             | `PHASE_03 — Folder & Project RAG` (`BUILDING`)                                                                                                              |
| **PLAN**              | `PHASE_03_PLAN_02 — Projects Foundation & Membership` (`BUILDING`)                                                                                          |
| **Amendment**         | `01 — Canonical Project Persistence & Relational Integrity` (`VERIFIED`)                                                                                    |
| **Work Type**         | `SERVER-ONLY` — Persistence                                                                                                                                 |
| **Expected Branch**   | `phase-03/plan-02` — Confirm actual checkout; no branch operations                                                                                          |
| **Prerequisites**     | PHASE_01, PHASE_02 and PHASE_03_PLAN_01 `VERIFIED`; PLAN_02 and updated instructions confirmed locally by the owner; approved File composite uniqueness fix |
| **Entry Gate**        | Read-only preflight; confirm source/migration/schema agreement and explicit Stage 01 approval                                                               |
| **Stage 01**          | Model/migration implementation, local checks, documentation and mandatory human-review STOP                                                                 |
| **Stage 02**          | Completed under separate approval: packaged/disposable native acceptance and exact preservation; normal deployment excluded                                 |
| **Delivery Boundary** | Canonical PostgreSQL foundation only; no public Project operations                                                                                          |

**Source References (Repository-Relative Paths):**

- `prompts/PHASE_03/PHASE_03.md`
- `prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02.md` — Sections 5, 11–15 are primary for this Amendment.
- `prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02_CONTEXT.md` and `PHASE_03_PLAN_02_MANUAL.md` in the same directory, if already created; otherwise initialize only during authorized implementation.
- `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01_CONTEXT.md` and `PHASE_03_PLAN_01_MANUAL.md` in the same directory — Latest closure evidence.
- `AGENTS.md`, `server/AGENTS.md`; `client/AGENTS.md` and `.agents/skills/rag/SKILL.md` for affected contracts and documentation audit.

**Verified Starting Boundary:** Five canonical application tables, migration chain through `0002_drive`, 19 application HTTP operations and verified File/Folder Ask. These are inherited recorded results, not fresh PLAN_02 acceptance. Preserve the historical accepted Docker preservation exceptions without carrying them forward as new approvals.

**Local Document Authority:** The owner confirms the PLAN_02 specification and all updated instruction/PHASE/SKILL documents are in place locally and have not yet been pushed. Their absence from the remote is not a blocker. Read the actual local copies and preserve these pre-existing changes. The author inspected remote source only; no local checkout or installed schema has been independently inspected.

**Approved Decision:** The owner explicitly resolved the File composite uniqueness decision and approved the proposed fix: add `UNIQUE (id, owner_id)` as `uq_files_id_owner_id` in the File model and `0003_projects` when the qualifying guarantee is absent and source/migration/schema agree. Section 2 defines the evidence gate; no further architecture approval is required for this exact correction.

## 2. Required Reading & Preflight

1. Read this **AMENDMENT first**, followed by current PHASE_03, PLAN_02, latest PLAN_02 CONTEXT/MANUAL if present, and the final PLAN_01 closure entries. Use the owner-confirmed local documents even if not yet tracked or pushed; report actual missing required local inputs, not remote absence. Do not invent predecessor execution records.
2. Read root `AGENTS.md` and `server/AGENTS.md`. Inspect client and RAG instructions for applicable inherited contracts and the eight-document audit; this is not client or RAG implementation work. Automatically loaded instructions and inherited LOCKED contracts remain binding.
3. Inspect actual Git branch, HEAD, staged/unstaged/untracked files, affected diffs and available branch alignment. **STOP** on an unexpected branch, unsafe overlap, missing approved PLAN or material instruction conflict. Preserve all pre-existing edits. No Git mutation.
4. Inspect the targeted persistence source, Alembic chain, metadata registration and relevant test/verification helpers. Confirm actual filenames and signatures rather than recreating historical paths.

| Established Remote Path                            | Inspection Focus                                                                           |
| -------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| `server/app/models/postgres/base.py`               | Shared `Base`, deterministic constraint names                                              |
| `server/app/models/postgres/__init__.py`           | Canonical model registration and exports                                                   |
| `server/app/models/postgres/{user,file,folder}.py` | Identity, composite FK targets, UUIDs and timestamps                                       |
| `server/migrations/versions/0002_drive.py`         | Predecessor DDL, file status enum, indexes and constraints                                 |
| `server/migrations/env.py`                         | Registered metadata, explicit offline/online migration behavior                            |
| `server/tests/postgres_live.py`                    | Existing real-schema and disposable migration verification conventions                     |
| `server/tests/run.py`                              | Regression discovery and real-model upload probes; inspect offline safety before execution |
| `server/app/main.py`                               | Existing route wiring; preserve 19 operations                                              |

- Discover current model/migration tests selectively. Historical `tests/test_20_drive.py` and `tests/drive_live.py` paths were not found by the author on the inspected remote branch; do not assume they still exist.
- Inspect existing canonical deletion and upload compensation only to understand how physical SQL deletion interacts with FK cascades. Do not implement new lifecycle orchestration.

### Approved Composite-Key Fix & Preflight

Remote source inspected during Amendment preparation:

| Target                  | Observed Model / Migration Evidence                                                                                                                               |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `folders(id, owner_id)` | `uq_folders_id_owner_id` present in `folder.py` and `0002_drive.py`                                                                                               |
| `files(id, owner_id)`   | No corresponding unique constraint or suitable unique index declared in `file.py` or `0002_drive.py`; `id` PK and nonunique `(owner_id, folder_id)` index present |
| Installed PostgreSQL    | Not inspected; actual installed constraints/indexes and revision remain unknown                                                                                   |

- The owner has resolved the architectural decision: **add the named File composite unique constraint if absent**, using the existing Folder convention. This is authorized scope for Stage 01 once implementation is explicitly approved; execution of the migration is not authorized.
- Inspect actual local File/Folder model declarations and the complete Alembic revision history. Confirm the predecessor is `0002_drive` and that the required Folder composite target remains present.
- Reconcile installed-schema evidence at the preflight boundary specified by PLAN_02. Inspect both composite targets, including the column set, uniqueness, validity, non-partial applicability and suitability as non-deferrable FK targets, and the installed Alembic revision. A UUID primary key alone does not qualify as the two-column target.
- Use owner-provided authoritative catalog/revision evidence or obtain specific permission for read-only live schema inspection. Do not connect to live PostgreSQL or operate Docker under ordinary Stage 01 authority. If the required evidence is unavailable, request this narrow inspection approval before editing; it grants no writes or Stage 02 acceptance.

| Confirmed State                                                                                                                   | Required Action                                                                                                                                                               |
| --------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| File guarantee absent consistently in local models, predecessor migrations and installed predecessor schema                       | Apply the approved `uq_files_id_owner_id` addition in the File model and `0003_projects`, before creating membership FKs. No additional architecture approval is needed.      |
| Equivalent qualifying File guarantee already exists consistently in source, reproducible predecessor history and installed schema | Reuse it; do not create a duplicate or remove it on downgrade. Record exact evidence and existing object ownership.                                                           |
| Material mismatch between source, migration history and installed schema, incompatible Folder target, or unexpected revision      | STOP and report the discrepancy for owner resolution. Do not invent a reconciliation, weaken ownership constraints, edit an old migration or mask drift with conditional DDL. |

- Record the approved decision and observed preflight results in CONTEXT. Reconcile the PLAN's earlier OPEN decision wording and affected active instructions within the authorized documentation scope before implementing the affected schema. Preserve historical findings and pre-existing user edits.
- No partial implementation ahead of the evidence gate; do not ask for the already-granted architecture approval again when the expected absent-and-consistent case is confirmed.

**Evidence Authority:** Actual source and executed runtime observations > authoritative technical documentation > approved PHASE/PLAN/AMENDMENT > historical CONTEXT/MANUAL > discussion > labeled inference. Remote source is not local or installed-schema evidence.

## 3. Objective & Observable End State

**Objective:** Establish the canonical PostgreSQL Project foundation with native same-owner integrity and association-only cascading deletion, ready for subsequent authenticated Project management.

- Three registered models represent independent Projects and typed direct file/folder references.
- One additive migration establishes the approved File composite uniqueness guarantee where absent and extends the Drive schema without losing existing rows or rewriting migration history.
- PostgreSQL accepts valid same-owner associations and rejects dangling, cross-owner, null-required and duplicate membership writes independently of application checks.
- Empty Projects and duplicate Project names are valid. A resource may be referenced by multiple Projects; overlapping direct file/folder references remain independent.
- Parent deletion cascades only to its direct memberships. Removing an association never deletes a canonical resource or Project.
- The existing 19 backend operations and Drive/RAG/client contracts remain unchanged.
- The foundation is `VERIFIED` only after separately approved native PostgreSQL and packaged acceptance, exact preservation and documentation reconciliation. PLAN_02 and PHASE_03 remain `BUILDING` after successful Amendment closure.

## 4. Authorized Scope & Explicit Exclusions

**Implementation Scope (After Entry Gates):**

- New Project and typed membership SQLAlchemy models; existing metadata registration.
- Approved keys, native ownership constraints, required reverse indexes and the additive `0003_projects` migration.
- Targeted schema/migration tests and version-aware updates to affected verification helpers; offline SQL checks, existing regressions and documentation reconciliation.
- The approved additive File composite uniqueness fix: `uq_files_id_owner_id` on `(id, owner_id)` in ORM metadata and `0003_projects` if absent, subject to Section 2. No other existing File schema change.

**Explicit Exclusions:**

- No Project routers, domain CRUD/membership services, DTOs, error codes, endpoint registration or `PUT` CORS change. These belong to later workstreams.
- No API-level attachment eligibility, upsert/idempotency, membership metadata queries, lock-order orchestration or full lifecycle/concurrency acceptance ahead of their owning workstreams.
- No modifications to Drive deletion, failed-upload compensation, ingestion, readiness or canonical file/folder metadata behavior. Native FK cascade tests are in scope; full pipeline integration is later work.
- No recursive resolver, Project Ask, new embeddings/Qdrant payloads, retrieval tuning, model/provider changes or SPA work.
- No pagination, counts, quotas, caching, dedicated pagination indexes, bulk operations, triggers, workers, new infrastructure or dependencies.
- No folder-deletion feature, file/folder movement, sharing, persistent originals or conversation storage.
- No Docker, live migration, paid provider, destructive operation or Git mutation without separate approval.

## 5. Inherited Contracts, Decisions & Invariants

| Decision            | Binding Boundary                                                                                                               |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| Canonical Authority | PostgreSQL owns identity, ownership, Projects, membership and Drive lifecycle; Qdrant is derived                               |
| Project Identity    | Stable UUID, single immutable owner, name, optional description, metadata-only timestamps; independent of Drive hierarchy      |
| Direct References   | Separate `project_files` and `project_folders`; no metadata copies, membership UUID, hierarchy expansion or polymorphic target |
| Ownership Integrity | Same-owner composite foreign keys enforced natively; server authorization remains mandatory for future APIs                    |
| Deletion Integrity  | `RESTRICT` Project→User; `CASCADE` parent→association only; preserve existing Drive FKs and lifecycle                          |
| Migration           | Additive revision; no startup migration, no history rewrite; explicit execution authority                                      |
| Verification        | Local model/SQL evidence is not native PostgreSQL enforcement; separately approved Stage 02 required                           |
| Existing Runtime    | 19 public application operations; File/Folder Ask authorization, limits, citations, SSE and client unchanged                   |
| Scalability         | Discussion 06 deferred; only approved structural indexes                                                                       |

- **LOCKED:** Discussions 01–05 and 07 as applicable to persistence; PLAN_02 Sections 5 and 11 specify the binding schema.
- **LOCKED — Owner-Approved File Composite Uniqueness Fix:** Establish `UNIQUE (id, owner_id)` named `uq_files_id_owner_id` in the existing File model and the new revision when absent; reuse a consistent qualifying predecessor guarantee if present. Actual local/installed evidence is a preflight requirement, not an OPEN architecture decision.
- **OPEN:** No material schema design choice within the expected persistence scope. Unexpected source/schema drift requires a STOP and owner resolution.
- **SUPERSEDED:** None authorized. Existing `0001_identity` and `0002_drive` revisions must remain intact.
- Keep Project `updated_at` metadata-only; no ORM event, database trigger or cascade may change it during association mutation.
- File state admission is a future application-level requirement: `processing`/`ready` allowed, `deleting` rejected; retained references stay visible while the canonical row exists. Do not add a database state restriction that forbids retained `deleting` memberships.
- The existing File/Folder Ask readiness policies remain independent of Project membership.

## 6. Implementation Requirements

**R01 — Confirm Entry Gates and Establish Change Inventory.** Complete Section 2; confirm the owner-approved File correction against actual local/source/schema evidence and obtain explicit Stage 01 authorization. Identify exact models, revision, registration, tests and documentation surfaces. Record the decision and reconcile stale OPEN wording. STOP only on unmet authorization/evidence gates or a material unexpected discrepancy, not to reopen the approved fix.

**R02 — Map Canonical Project Metadata.** Follow current typed SQLAlchemy mapping and timestamp conventions with shared `Base`. Do not add a separate persistence abstraction.

| `projects` Column | Type        | Constraint / Meaning                        |
| ----------------- | ----------- | ------------------------------------------- |
| `id`              | UUID        | Primary key; server-generated UUID          |
| `owner_id`        | UUID        | NOT NULL; FK `users.id`, ON DELETE RESTRICT |
| `name`            | TEXT        | NOT NULL; no unique-name constraint         |
| `description`     | TEXT        | Nullable                                    |
| `created_at`      | TIMESTAMPTZ | NOT NULL; server assigned                   |
| `updated_at`      | TIMESTAMPTZ | NOT NULL; metadata changes only             |

- Add `UNIQUE (id, owner_id)` as approved. No location, parent, status, count, sharing or additional lifecycle fields.
- Match existing explicit timestamp assignment; no implicit association-driven updates. The future domain enforces immutability and name validation; do not add new triggers or validation constraints beyond the PLAN.

**R03 — Map Typed Direct Memberships.** Use separate tables with the following complete column inventory.

| Column        | `project_files`                  | `project_folders`                  |
| ------------- | -------------------------------- | ---------------------------------- |
| `project_id`  | UUID NOT NULL; PK part           | UUID NOT NULL; PK part             |
| Resource UUID | `file_id` UUID NOT NULL; PK part | `folder_id` UUID NOT NULL; PK part |
| `owner_id`    | UUID NOT NULL                    | UUID NOT NULL                      |
| `created_at`  | TIMESTAMPTZ NOT NULL             | TIMESTAMPTZ NOT NULL               |

| Referencing Columns                     | Referenced Columns       | ON DELETE |
| --------------------------------------- | ------------------------ | --------- |
| `project_files(project_id, owner_id)`   | `projects(id, owner_id)` | CASCADE   |
| `project_files(file_id, owner_id)`      | `files(id, owner_id)`    | CASCADE   |
| `project_folders(project_id, owner_id)` | `projects(id, owner_id)` | CASCADE   |
| `project_folders(folder_id, owner_id)`  | `folders(id, owner_id)`  | CASCADE   |

- Composite PKs are `(project_id, file_id)` and `(project_id, folder_id)` in that order. No additional membership ID or timestamp.
- Use native composite FK declarations, not independent ID/owner checks that permit mismatched resources. Do not configure ORM cascades toward canonical parents.
- Use deterministic explicit names for composite keys/FKs/indexes where existing conventions require them. Do not add unapproved relationship machinery.

**R04 — Establish the Approved File Composite Target, Structural Indexes and Model Registration.** Retain all existing keys and indexes. In the expected absent-and-consistent case, extend `server/app/models/postgres/file.py` using the established Folder pattern. Import `UniqueConstraint` from SQLAlchemy if needed and add to `File.__table_args__`:

```python
UniqueConstraint("id", "owner_id", name="uq_files_id_owner_id"),
```

- Keep `File.id` as the existing primary key; retain its owner/folder foreign keys, status enum, columns, check constraint and browse index unchanged.
- The unique constraint supplies the composite FK target and its supporting unique index. Do not create a separate duplicate index or change any file lifecycle behavior.
- If preflight confirms an equivalent qualifying predecessor guarantee, reuse it rather than add another object. Apply the exact Section 2 decision branches.

| Table             | Key / Index Columns                                                                                                      |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------ |
| `files`           | Preserve PK `(id)` and existing indexes; establish unique `(id, owner_id)` via approved `uq_files_id_owner_id` if absent |
| `projects`        | PK `(id)`; unique `(id, owner_id)`                                                                                       |
| `project_files`   | PK `(project_id, file_id)`; nonunique reverse index `(file_id, owner_id)`                                                |
| `project_folders` | PK `(project_id, folder_id)`; nonunique reverse index `(folder_id, owner_id)`                                            |

- Register all three models through the existing PostgreSQL package so Alembic's `Base.metadata` discovers them. Use the established one-entity-per-module pattern; inspect current exports.
- No indexes beyond the listed approved keys/reverse indexes and the existing canonical indexes. Do not add pagination/collection-tuning indexes.

**R05 — Author the Additive Alembic Revision.** Establish `0003_projects` after the approved predecessor `0002_drive` (recheck actual head; STOP if different). Use the existing explicit migration style.

- Upgrade: in the expected absent-and-consistent case, establish the File composite target **before** creating `project_files` using the following operation in `0003_projects`:

  ```python
  op.create_unique_constraint(
      "uq_files_id_owner_id", "files", ["id", "owner_id"]
  )
  ```

- Create `projects` with its composite unique target before both association tables; create the approved reverse indexes. Use deterministic DDL derived from the confirmed predecessor, not runtime `IF NOT EXISTS` or branching DDL.
- Downgrade: remove association indexes/tables before `projects`. After all dependent association FKs are removed, drop the File unique constraint **only if introduced by this revision**:

  ```python
  op.drop_constraint("uq_files_id_owner_id", "files", type_="unique")
  ```

- If an equivalent File target belongs to the predecessor, neither create nor drop it in `0003_projects`. Preserve inherited keys/indexes, enum and identity/Drive tables. Constraint/index creation may lock `files`; assess the actual migration target and locking implications before seeking Stage 02 execution approval.
- Fresh head and predecessor upgrade must produce equivalent metadata. No data backfill, destructive rewrite, startup migration, drift-masking conditional DDL or changes to prior revisions.
- Review the generated PostgreSQL SQL offline; rendering SQL is not executing a migration. No live Alembic command during Stage 01.

**R06 — Establish Deterministic Schema Tests and Preserve Test Meaning.** Assert exact table/column types, nullability, PKs, composite FK pairs/actions, unique constraints, reverse indexes, the approved File composite target (including name, ordered columns and revision ownership), metadata registration, source head/chain and upgrade/downgrade SQL. Preserve predecessor-revision checks and extend head-aware helpers, including `postgres_live.py` where applicable. Update expected inventories from five to eight application tables **only for the new head**; never weaken old-revision or regression assertions just to pass. Ensure local checks do not use a live database or external services.

**R07 — Define Native Integrity and Preservation Tests.** Prepare guarded PostgreSQL tests for two synthetic owners, multiple Projects, root/nested files and folders, valid overlapping references, duplicate names and empty Projects. Cover invalid foreign/missing targets and required nulls; verify native rejection and rollback, independent references, cascade direction, timestamps and unrelated rows. Execute only in authorized Stage 02; no full API, upload compensation or concurrent attachment work in this Amendment.

**R08 — Preserve Existing Contracts and Reconcile Documentation.** Compare actual route inventory (19 operations), dependency/config/source changes and inherited Drive/RAG boundaries; reconcile Section 10. Prepare the scoped Stage 02 plan with precise migration and resource approvals. No subsequent Amendment implementation.

## 7. Stage 01 — Implementation & Local Acceptance

**Entry Condition:** Owner-confirmed local PLAN and governing documents, approved File fix, completed Section 2 evidence preflight, and explicit implementation authorization. No further design approval for the exact approved fix. If evidence or execution authority is missing, report `BLOCKED` and STOP before edits.

1. Complete R01–R08 within the authorized server and documentation scope. Use the existing project environment; no incidental dependency installation or model download.
2. Run focused model and migration unittest modules discovered from actual source; run applicable deterministic persistence, auth, Drive and Ask regression tests. Inspect scripts/imports for external side effects before execution.
3. Verify Alembic source graph and render relevant PostgreSQL DDL offline. Example commands from `server/`, conditional on inspected configuration and offline safety:

   ```bash
   python -m alembic heads
   python -m alembic history
   python -m alembic upgrade 0002_drive:0003_projects --sql
   python -m alembic downgrade 0003_projects:0002_drive --sql
   ```

   Render fresh upgrade SQL as well; check that the File composite target exists before its membership FK and that downgrade removes only revision-owned additions after dependents. Preserve predecessor SQL. Never substitute a live upgrade/downgrade for offline rendering.

4. Run `python -m tests.run` only after establishing its real BGE-M3 probes can execute entirely offline with existing cached inputs and isolated test stores. Otherwise report the limitation, run safe deterministic discovery/focused suites and propose separately authorized packaged coverage. No fabricated full-suite pass.
5. Run applicable existing Python syntax/static/typing checks and root `git diff --check`; inspect staged/unstaged/untracked files, prior user edits, UTF-8/LF/whitespace, unintended lock/dependency/config changes and secret exposure. Record exact commands and outcomes.
6. Update CONTEXT/MANUAL and applicable active documents using actual evidence. If first authorized Amendment, initialize PLAN_02 records with actual chronology and reproducible instructions only. Document any failing or skipped checks and Stage 02 requirements.
7. **MANDATORY STOP:** Stage 01 human-review checkpoint remains `BUILDING` under the approved prompting standard. Report source-complete/runtime-unverified facts explicitly if applicable; do not mark the Amendment `VERIFIED`. PLAN_02 becomes `BUILDING` only once authorized implementation begins. No Stage 02 without separate GO.

## 8. Stage 02 — Integrated/Runtime Acceptance (Requires Separate Approval)

> **AUTHORIZATION RULE.** Present reviewed changes, actual target environment, proposed commands, fixtures and resource changes for fresh explicit approval before execution. The completed approved run is recorded in CONTEXT/MANUAL; its authority does not transfer to another run or normal deployment. Earlier prerequisite inspection alone does not authorize this stage.

**S02-P1 — Source, Runtime & Baseline.** Revalidate checkout, reviewed source, migration head, installed revision, approved File composite-key decision and exact target identities. Recheck the predecessor guarantee before executing DDL; unexpected catalog/revision drift blocks execution. Before any mutation, privately inventory relevant PostgreSQL schema/rows/roles/privileges, Qdrant collections/config/indexes/aliases/points/payloads/vectors and Docker images/containers/volumes/networks/cache/service states. Establish fixture absence and the exact approved additive schema/deployment differences. Keep credentials and private data out of shared records.

**S02-P2 — Packaged Server.** Obtain target-specific authorization to build the affected server image because new models/migration files change packaged source. Inspect Docker/Compose and build inputs; retain existing dependency/model layers where possible. Verify packaged app and migration file inventory/content, Alembic configuration, relevant nonsecret configuration and immutable image/container identity. Use existing verification tooling and approved test-only mounts; no app source overlays or unrelated image rebuilds. Run focused/full applicable packaged tests; label isolated/mock evidence correctly.

**S02-P3 — Disposable Migration Matrix.** After explicit migration and disposable database authorization, use uniquely named, guarded disposable databases on the approved real PostgreSQL service:

| Scenario                 | Required Evidence                                                                                                                                                                                                           |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Fresh upgrade            | Base → `0003_projects`; exact eight application tables plus Alembic bookkeeping                                                                                                                                             |
| Predecessor upgrade      | Base → `0002_drive`; seed exact isolated predecessor fixtures; upgrade to `0003_projects`; compare all prior rows and schema objects except approved additions (including the File unique constraint/index when introduced) |
| Native schema inspection | PostgreSQL catalog and ORM metadata agree on expected columns/types, timezone, PKs, qualifying File/Folder/Project unique targets, FK pairs/actions, indexes, revision and inherited objects                                |
| Disposable downgrade     | `0003_projects` → `0002_drive`; Project objects removed, revision-owned File constraint/index removed only after dependent FKs, predecessor-owned guarantee retained if present; original rows/schema preserved             |
| Disposable re-upgrade    | New head restored, original rows intact, no metadata drift                                                                                                                                                                  |

- Keep destructive downgrade and disposable database removal strictly scoped to explicitly authorized, proven test-owned databases. Never downgrade the configured normal database. Do not use broad cleanup.
- A normal database upgrade is a distinct approval item. If the user authorizes deployment of the verified migration, confirm exact predecessor revision and baseline; execute the approved additive upgrade only, inspect the final schema and compare all existing rows. If normal deployment is not authorized, leave it unchanged; report that boundary and any outstanding required promotion. Do not claim normal installed-head verification based on a disposable database.

**S02-P4 — Native Ownership & Association Tests.** In approved disposable fixtures, exercise direct SQL writes (not only ORM or API validation). Use two owners and distinct IDs; test both membership tables independently.

- Valid same-owner rows; duplicate Project names and empty Projects; multiple Projects referencing the same resource; overlapping file/folder links remain distinct.
- Reject wrong Project owner, wrong resource owner, missing Project, missing resource, required nulls and duplicate composite PKs. Assert the relevant native constraint and rollback/non-mutation; valid siblings survive.
- Confirm a User owning a Project cannot be deleted while the Project exists. Use a dedicated owner fixture without other restricting Drive rows so the Project FK is the reason for rejection.
- Delete one association; Project and source remain. Delete one Project; only its own association rows disappear, including both membership types; other Projects/links and all Drive resources survive.
- Physically delete an isolated file referenced by multiple Projects; all direct file links disappear atomically while Projects, other links and unrelated source rows remain. Use a disposable SQL-only fixture without derived Qdrant points. Likewise delete an eligible empty leaf folder fixture (no canonical children/files); verify native association cleanup only, not a new folder deletion feature.
- Transition a linked file to `deleting` without physical removal; references remain. Compare Project timestamps after association writes, deletes and cascades. Distinguish direct SQL cascade proof from normal Drive pipeline deletion/failed-upload compensation, which remains later acceptance.

**S02-P5 — Regression & Scope Evidence.** Verify existing packaged identity/Drive schema and applicable deterministic auth/Drive/Ask regressions. Confirm application operation inventory remains 19. Use authorized narrow existing native HTTP smoke checks if needed to establish normal deployment continuity; no Project endpoints exist to exercise. No new Project browser journeys, live Gemini, retrieval benchmarks or persistent Qdrant writes are required. Preserve Qdrant state and compare it without invoking new indexing or ingestion. Full real-store Drive lifecycle/concurrency and new HTTP acceptance remain later workstreams.

**S02-P6 — Exact Cleanup & Preservation.** Track every synthetic ID/database/resource with absence-before evidence and ownership. Remove only ledgered disposable fixtures/resources under explicit approval, dependency-safe cleanup and fail-closed guards. Verify absence and compare fresh full relevant PostgreSQL/Qdrant/Docker inventories, accounting only for approved additive schema/image/container changes; restore original approved service states. No prune, reset, collection wipe, shared database drop, volume removal or historical exception reuse. Record literal differences, failures and separate user dispositions.

**S02-P7 — Reconcile Acceptance.** Record actual commands, package parity, catalog/constraint observations, test counts, all Axx results and affected PLAN evidence. Reconcile eight documents again. Mark only this Amendment `VERIFIED` after mandatory acceptance and human review of any specifically permitted exception; no automatic CRUD Amendment or Git operation.

**Approval Inventory to Present:** Exact Docker context/services/start-stop, affected server build and promotion, disposable database creation/migrations/downgrade/drop, fixture SQL writes and cleanup, normal database upgrade if applicable, read-only Qdrant preservation inspection, native HTTP smoke where justified, private baselines and restoration. No blanket permission.

## 9. Acceptance Criteria & Evidence Matrix

Completed checkboxes reflect the [final A01–A22 evidence ledger](../PHASE_03_PLAN_02_CONTEXT.md#independent-a01a22-disposition), including its conditional-check dispositions. Verification covers packaged/disposable-native persistence; normal database upgrade/server promotion and public Project APIs remain outside the completed scope.

### Local Implementation & Governance

- [x] **A01 (S1) — Entry Gates:** Approved PLAN and exact branch/source/dirty-state inventory confirmed; composite File/Folder target evidence reconciled with the recorded owner-approved fix before edits; no remote-document blocker. **PASS evidence:** preflight commands, catalog/source evidence reference and explicit authorization.
- [x] **A02 (S1) — Project Model:** Exact six columns, types/nullability, UUID PK, composite unique target and User RESTRICT; no extra fields or uniqueness on name. **PASS evidence:** focused metadata assertions.
- [x] **A03 (S1) — Typed Models:** Exact four columns in each association, ordered composite PKs, approved same-owner composite FK pairs and CASCADE actions, no parent-directed ORM deletion. **PASS evidence:** metadata/constraint assertions for both tables.
- [x] **A04 (S1) — Indexes & Registration:** Three registered models, exact approved keys/reverse indexes and qualifying File composite target; when absent in the predecessor, File metadata declares `uq_files_id_owner_id` over `(id, owner_id)` without changing the PK or duplicating an index; no speculative schema. **PASS evidence:** Base metadata inventory and focused tests.
- [x] **A05 (S1) — Migration Source:** One additive revision after `0002_drive`; fresh and incremental offline SQL establishes the File unique target before the dependent membership FK (or reuses the confirmed predecessor target); reverse DDL removes dependent FKs before any revision-owned File unique constraint and never drops a predecessor-owned guarantee. Prior migrations byte-preserved. **PASS evidence:** Alembic heads/history, offline SQL and diff assertions.
- [x] **A06 (S1) — Local Checks & Regression:** Focused schema/migration checks and applicable safe deterministic predecessor/auth/Drive/Ask checks pass; all commands and unrun items recorded. **PASS evidence:** actual exit statuses/results; no live PostgreSQL claim from local evidence.
- [x] **A07 (S1) — Scope & Patch Integrity:** 19 existing operations, client/RAG/Drive behavior, dependencies and prior user edits preserved; only approved persistence/test/docs paths changed. **PASS evidence:** operation inventory, tracked/untracked review, diff hygiene and dependency/config comparison.
- [x] **A08 (S1) — Stage 01 STOP:** Actual local evidence, initial doc ledger and concrete Stage 02 approval proposal delivered; no unauthorized external side effect. **PASS evidence:** CONTEXT/MANUAL and explain-back with explicit STOP.

### Separately Approved Runtime Acceptance

- [x] **A09 (S2) — Approval & Baseline:** Fresh resource-specific GO precedes side effects; reviewed source, runtime identities, installed revision and exact fixture/baseline inventories recorded. **PASS evidence:** approval and private before-state references.
- [x] **A10 (S2) — Packaged Parity:** Approved affected server build contains exact reviewed application/migration inputs; applicable packaged tests pass and no source overlay substitutes for packaging. **PASS evidence:** image/source/config comparison and executed packaged results.
- [x] **A11 (S2) — Fresh Migration & Native Schema:** Disposable fresh upgrade reaches `0003_projects`; native schema has exact approved columns, keys (including the qualifying File composite target), FK actions, indexes, enum and predecessor objects with no unexplained metadata drift. **PASS evidence:** migration commands, PostgreSQL catalog and ORM comparison.
- [x] **A12 (S2) — Predecessor Upgrade:** Existing isolated `0002_drive` rows/schema survive upgrade with only approved additions, including the File composite constraint and supporting index where introduced; normal database upgrade performed only if specifically approved. **PASS evidence:** full before/after comparisons and separately labeled installed-head observation or unrun deployment disposition.
- [x] **A13 (S2) — Reversible Migration:** Disposable downgrade and re-upgrade restore predecessor/new-head schema respectively while preserving original rows; verify revision-owned File constraint/index removal and restoration (or inherited guarantee preservation); no normal database downgrade. **PASS evidence:** actual revision/metadata/data comparisons at each boundary.
- [x] **A14 (S2) — Native Valid Relationships:** Same-owner rows, duplicate Project names, empty Projects, overlapping explicit references and multiple Projects sharing one resource succeed without copied data. **PASS evidence:** committed native SQL fixtures and exact row assertions.
- [x] **A15 (S2) — Native Ownership & Referential Rejection:** Both membership types reject cross-owner Project/resource combinations, missing targets and required nulls; Project owner deletion is restricted. **PASS evidence:** actual PostgreSQL constraint failures, rollback/non-mutation and surviving unrelated rows.
- [x] **A16 (S2) — Native Membership Uniqueness:** Duplicate composite PK insertions fail independently for each table; only the original association and timestamp survive. **PASS evidence:** native duplicate-key results and committed row comparison.
- [x] **A17 (S2) — Association & Project Deletion:** Association removal preserves parents; deleting a Project removes only its own file/folder links. **PASS evidence:** direct SQL and exact surviving-row/timestamp assertions.
- [x] **A18 (S2) — Canonical Parent Cascades:** Physical file/eligible empty-folder deletion removes only references to that source across Projects; status-only file transition retains links; Project timestamps and unrelated resources unchanged. **PASS evidence:** real PostgreSQL SQL-only fixture results, not full Drive lifecycle acceptance.
- [x] **A19 (S2) — Inherited Runtime Regression:** Required packaged regressions and approved applicable native HTTP smoke establish preservation of existing contracts; no new Project operation or RAG dependency. **PASS evidence:** actual test/route inventory and separately labeled HTTP observations where required.
- [x] **A20 (S2) — Preservation & Restoration:** Exact ledgered disposable fixtures removed; unrelated PostgreSQL/Qdrant/Docker state preserved and original states restored within approved additive differences. **PASS evidence:** authoritative before/after comparisons, absence checks and literal discrepancy dispositions.
- [x] **A21 (S1+S2) — Eight-Document Reconciliation:** Every required document has precise changed sections or reviewed evidence-backed no-op, with chronological CONTEXT and reproducible MANUAL. **PASS evidence:** S1 and refreshed S2 eight-row ledgers and human disposition; no unsupported status.
- [x] **A22 (S2) — Independent Closure:** Mandatory A01–A21 resolved at appropriate evidence boundaries, PLAN contribution mapped, Amendment status assessed independently; PLAN_02 and PHASE_03 remain `BUILDING`; no unauthorized Git/next workstream. **PASS evidence:** final criterion ledger and reviewed maturity reconciliation.

Use `PASS`, `FAIL`, `BLOCKED`, `NOT RUN`; `NOT APPLICABLE` only for explicitly conditional checks with a reviewed rationale (e.g. native HTTP smoke or normal deployment outside the authorized target). A required migration or native integrity check cannot be waived as irrelevant. Record actual commands/results in CONTEXT. Do not precheck criteria before their required evidence exists; after verification, reconcile checkboxes with the recorded dispositions. If a necessary promotion is outstanding, report it and retain a non-VERIFIED status until resolved under the approved acceptance policy.

### PLAN_02 Acceptance Contribution

| PLAN Criterion             | Amendment 01 Evidence Boundary                                                                       |
| -------------------------- | ---------------------------------------------------------------------------------------------------- |
| AC-01                      | Fresh and predecessor upgrade; preservation (A11–A12)                                                |
| AC-02                      | Exact model and native schema (A02–A05, A11)                                                         |
| AC-03                      | Native ownership/dangling rejection (A15)                                                            |
| AC-04                      | Native duplicate PK rejection (A16)                                                                  |
| AC-05                      | Disposable reversibility (A13)                                                                       |
| AC-06, AC-09, AC-15, AC-18 | Persistence-level support only (A14, A17–A18); public domain behavior later                          |
| AC-19, AC-20               | Native physical deletion cascade support (A18); full normal deletion/compensation integration later  |
| AC-24, AC-25, AC-26        | Applicable regression/scope/preservation evidence (A06–A10, A19–A22); complete PLAN acceptance later |

- Remaining public API, eligibility, live metadata, transaction/concurrency and integrated PLAN criteria are outstanding. Do not mark them passed using model or direct SQL evidence.
- Preserve all 26 PLAN and 19 PHASE criteria and IDs. This Amendment is not PLAN closure.

## 10. Documentation Reconciliation

Inspect all eight documents at both authorized stages; update only applicable active sections. Preserve headings/structure, historical evidence, diagram styles and existing contracts. No irrelevant edits merely to tick a box.

| Document                                               | Review / Reconciliation Boundary                                                                                                                                                                                         |
| ------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Root `AGENTS.md`                                       | Active milestone, canonical persistence and actual workstream maturity; preserve global governance                                                                                                                       |
| `client/AGENTS.md`                                     | Confirm unchanged routes, DTO/transport/session behavior and Project frontend exclusion; evidence-backed no-op if unaffected                                                                                             |
| `server/AGENTS.md`                                     | Actual schema/model/migration head and native integrity status, approved File composite fix and actual preflight/native evidence, unchanged public operations                                                            |
| `.agents/skills/rag/SKILL.md`                          | Confirm unchanged index/retrieval/generation authority and contracts; no Project RAG additions                                                                                                                           |
| `prompts/PHASE_03/PHASE_03.md`                         | Actual progress; preserve PHASE status and 19 criteria                                                                                                                                                                   |
| `prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02.md`         | Record the approved File constraint decision, reconcile Section 5/11/12/15 prerequisite and index wording (and any other stale active references), actual persistence workstream status/evidence; retain all 26 criteria |
| `prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02_CONTEXT.md` | Initialize if absent during authorized work; append actual decisions, edits, commands/results, approvals, failures, cleanup and criterion ledger                                                                         |
| `prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02_MANUAL.md`  | Initialize if absent during authorized work; reproducible tested local/runtime procedures, explicit unrun steps, migration guards, fixture cleanup and restoration                                                       |

**Required Ledger:** `(path, inspected section, applicability, changed section/diff or exact justified no-op, evidence, reviewer disposition)`.

- Stage 01: document actual code/local results and pending runtime checks; no premature verified schema/deployment claim.
- Stage 02: update actual verified contracts/status after execution; retain literal failures, prior historical exceptions and scope of any newly approved disposition.
- Use the owner-confirmed local governing documents as the active copies; preserve all pre-existing edits. Report any actual material conflict and request approval for corrections outside the approved scope. Do not treat remote absence as a conflict or wholesale-replace user files. Missing required alignment blocks verification.

## 11. Approval, STOP/GO & Completion Rules

1. **Preflight:** The local document placement and File schema decision are resolved by the owner. Confirm Section 2 evidence and apply the exact approved correction when its conditions hold; report unexpected drift or missing evidence before implementation. Do not request redundant design approval or choose an alternative correction independently.
2. **Stage 01:** Explicit implementation permission required. Complete only approved local work; `BUILDING` checkpoint, source-complete/runtime-unverified distinction and mandatory STOP.
3. **Stage 02:** Separate exact authorization for runtime, Docker/build/promotion, live stores, migrations, fixtures and cleanup. No implicit provider spend or destructive permission. Prior approval does not transfer.
4. **VERIFIED Gate:** All mandatory Axx criteria pass with actual evidence, reviewed doc alignment and exact preservation. A specifically approved exception may apply only within existing policy; retain literal failed observation. `FAIL`, `BLOCKED` or `NOT RUN` mandatory gates prevent closure.
5. **Independent Maturity:** Only Amendment 01 can become `VERIFIED` here; PLAN_02 and PHASE_03 remain `BUILDING`. Handoff only the verified persistence foundation; Project CRUD is the next dependent workstream, not authorized now.
6. **Git Safety:** No staging, commit, push, branch operation, PR or merge without separate instruction. No unapproved dependency, infrastructure or lifecycle change to force acceptance.

## 12. Required Explain-Back

### Stage 01 — Human Review & STOP

| Field            | Required Report                                                                                                                                       |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| `Checkout`       | Actual branch/HEAD/index/worktree, source/instruction alignment, user edits preserved                                                                 |
| `Implementation` | Exact changed/new paths, schema/constraint/index table, model registration and migration SQL/downgrade sequence; unchanged 19 operations              |
| `Decisions`      | Approved File fix, actual source/migration/catalog evidence, applied or reused target and revision ownership, LOCKED rules and any remaining blockers |
| `Verification`   | Actual commands/exits/counts, focused/regression results, failures and unrun checks; offline SQL versus runtime distinction                           |
| `Acceptance`     | A01–A22 ledger with S2 items unrun/blocked and affected PLAN AC contributions                                                                         |
| `Documentation`  | Eight-document ledger and actual CONTEXT/MANUAL entries; no-op evidence                                                                               |
| `Review Gate`    | Proposed exact Stage 02 services, package/build, migration targets, fixture IDs/guards, preservation/restoration and approvals needed                 |

End with **STOP — awaiting human code review and separate Stage 02 GO**. If preflight is blocked, report the precise discrepancy and requested decision instead of claiming Stage 01 completion.

### Stage 02 — After Explicit Scoped GO

- Report actual packaged source/image/container/configuration identity, build/reuse/promotion and precise runtime targets.
- Report native migration matrix, revision/catalog/metadata comparisons, real SQL constraint and cascade outcomes; distinguish disposable evidence from normal database deployment.
- Report exact fixture ledger/cleanup, fresh baseline comparisons, original service restoration, failures and any narrowly approved exception. Separate packaged deterministic, real PostgreSQL and any native HTTP observations.
- Report full Axx matrix, affected PLAN evidence, final eight-document ledger and independent statuses; identify remaining API/lifecycle/concurrency work without implementing it.
- State explicitly that no unapproved Git operation, provider invocation, resource mutation or next Amendment occurred.

---

_End of Amendment 01. The File composite uniqueness correction is approved; confirm its evidence preflight and obtain explicit Stage 01 authorization. This prompt grants no Stage 01 or Stage 02 execution permission._
