# PHASE_03 PLAN_02 — Amendment 05: Drive Lifecycle & Project Membership Concurrency Acceptance

> Codex CLI execution contract. Execute Stage 01 only after explicit implementation authorization; STOP for human review before Stage 02. Historical acceptance is not fresh runtime evidence.

> Stage 01 and subsequent authority/results: [CONTEXT](../PHASE_03_PLAN_02_CONTEXT.md). Amendment 05 is VERIFIED after complete Stage 02 Path A acceptance, raw-evidence audit, exact cleanup, preservation and stopped-state restoration. All historical failures and the narrow DNS representation exception remain intact; PLAN_02/PHASE_03 remain BUILDING.

## 1. Amendment Control

| Field                 | Contract                                                                                                        |
| --------------------- | --------------------------------------------------------------------------------------------------------------- |
| PHASE / PLAN          | `PHASE_03` / `PHASE_03_PLAN_02 — Projects Foundation & Membership`                                              |
| Amendment             | `05_DRIVE_LIFECYCLE_AND_PROJECT_CONCURRENCY_ACCEPTANCE.md`                                                      |
| Expected branch       | `phase-03/plan-02`                                                                                              |
| Work type             | SERVER-ONLY; persistence, lifecycle and inherited RAG regression                                                |
| Classification        | Verification-first with conditional defect correction                                                           |
| Status                | `VERIFIED` — all A01–A29 satisfied with sufficient actual evidence and independent closure                      |
| Entry gate            | Stage 01 only, upon owner implementation instruction                                                            |
| Primary PLAN criteria | AC-19–22; supporting AC-11–18, AC-23–26                                                                         |
| Prerequisites         | PLAN_01 and PLAN_02 Amendments 01–04 VERIFIED at their recorded boundaries                                      |
| Stage 02              | AUTHORIZED Path A complete; existing accepted image/container retained; original stopped service state restored |
| Decisions             | D-AM05.01–06, as approved in planning                                                                           |
| Handoff               | Independently verified lifecycle/concurrency workstream; PLAN_02 remains BUILDING pending Amendment 06          |

Both Windows local and Docker environments are development environments. Preserve existing data and reproducibility regardless. Prefer no rebuild, no dependency installation and no application edits unless evidence establishes a need. The owner approved the dynamic deployment and targeted Stage 01 correction policy during planning; this document does not authorize Stage 02 execution, Git mutations or unrelated resource changes.

### Source References (Repository-Relative Paths)

| Source                                                                                                        | Purpose                                                                |
| ------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| `AGENTS.md`, `server/AGENTS.md`, `client/AGENTS.md`                                                           | Root and scoped contracts; retained runtime and documentation rules    |
| `.agents/skills/rag/SKILL.md`                                                                                 | Inherited ingestion, readiness, retrieval and generation boundaries    |
| `prompts/PHASE_03/PHASE_03.md`                                                                                | PHASE destination and original 19 criteria                             |
| `prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02.md`                                                                | Lifecycle contracts, decisions and original 26 criteria                |
| `prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02_CONTEXT.md` and `PHASE_03_PLAN_02_MANUAL.md` in the same directory | Actual historical results, recovery, runtime and reproduction          |
| `prompts/PHASE_03/PLAN_02/AMENDMENTS/`                                                                        | Original AM01–04 requirements and acceptance; resolve actual filenames |
| `ATLAS_CODEX_CLI_AMENDMENT_PROMPTING_STANDARD.md` (owner-provided)                                            | Authoring standard; do not invent a repository path                    |

### Verified Starting State & Qualification

- AM01 persistence, AM02 CRUD, AM03 membership and AM04 runtime standardization are VERIFIED at their recorded boundaries. The December 11 corrected AM04 audit and December 20 administrative closure supersede earlier pending summaries; preserve original failures.
- AM04 established Python 3.14.11, PostgreSQL 18.6, Qdrant v1.20.2, eight application tables, migration head `0003_projects`, 1024-dimensional cosine collection and retained canonical deployment. Historical inventories (158 Linux runtime distributions and 107 packaged source/input hashes) are comparison inputs, not new test targets.
- AM03's six native probes and AM04's fresh regressions support this workstream but do not independently close AC-19–22. Current runtime state, package parity and data baseline remain unobserved until authorized Stage 02.
- PLAN_02 and PHASE_03 remain BUILDING. AM06 integrated closure is separate.

## 2. Required Reading & Preflight

Read this Amendment, root `AGENTS.md`, `server/AGENTS.md`, applicable nested instructions, `.agents/skills/rag/SKILL.md` (affected ingestion/retrieval regression), current PHASE, PLAN, latest CONTEXT and MANUAL. Review `client/AGENTS.md` for documentation applicability only. Inspect targeted application routes, DTOs, models, migrations, `server/app/pipeline/{projects,files,upload}.py`, Folder and Ask callers, storage deletion, session boundaries and relevant tests. Resolve exact paths and signatures from checkout, not assumptions. Inspect existing AM03 native probes and AM04 private verification tooling selectively; never execute historical mutation controllers or overwrite sealed evidence.

Before edits record branch, HEAD, status, staged/unstaged/untracked changes and relevant diff; preserve user edits. STOP on wrong branch, unresolved overlap, missing prerequisite, material contract conflict or unavailable required evidence. No checkout/branch changes. Establish current route inventory and exact baseline OpenAPI; use the approved historical comparison including D-AM03.07/.08. Confirm current test entrypoints, interpreter, pins and local tooling from MANUAL. Inspect actual accepted runtime records; Stage 01 must not contact Docker or live stores.

Historical baseline: Python 3.14.11; PostgreSQL 18.6; Qdrant v1.20.2; `0001_identity` → `0002_drive` → `0003_projects`; eight application tables; 1024-dimensional cosine collection; 158 Linux application-runtime distributions and 107 packaged source/input hashes in AM04 evidence. Historical counts and IDs are comparison inputs, not new test targets or proof of current state. Existing private evidence under `server/.evidence/` is protected; use a fresh exclusive AM05 namespace outside `.venv` and Docker context.

## 3. Objective & Observable End State

Prove that canonical Drive lifecycle operations and direct Project membership mutations remain correct under successful execution, partial failure and actual concurrent PostgreSQL transactions, with minimal changes and no new functionality.

### Required End State

| Surface        | Required observable end state                                                                                                                    |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| File lifecycle | Processing and ready attachment; live metadata; deleting rejects new/repeated attachment; final physical removal cascades every direct reference |
| Compensation   | Exact vector cleanup and canonical SQL deletion; incomplete cleanup preserves recovery row and references                                        |
| Concurrency    | Real PostgreSQL contention proves both relevant orders, uniqueness, eligibility, cascade and committed outcomes                                  |
| Isolation      | Project removal/detachment never removes canonical Drive resources or vectors; unrelated and foreign data preserved                              |
| Inherited RAG  | File/Folder Ask readiness, request-start scope, fallback, citations and SSE unchanged                                                            |
| Deployment     | Actual tested canonical container retained; reuse unchanged deployment or approved server-only replacement                                       |

No new product capability or PLAN closure is implied.

## 4. Authorized Scope & Explicit Exclusions

### Stage 01 Implementation Scope (Only After Explicit Authorization)

Add or extend focused server tests, reusable native verification scripts and evidence tooling. Correct only demonstrated application defects necessary to satisfy existing contracts in Stage 01; establish a failing reproducer, root cause, minimal correction and regression proof. No speculative refactoring or cosmetic source churn. If no defect exists, application source and packaged inputs must remain unchanged. Document actual changes and decisions.

### Stage 02 — Proposed Scope (Separate Approval Required)

Reuse the accepted deployment when parity is established, or build and retain an approved server-only candidate when packaged inputs changed. Execute packaged regressions, actual HTTP/native PostgreSQL/Qdrant checks, isolated process-local faults, scoped synthetic fixtures, exact cleanup and preservation audit. No authority is granted by this specification alone.

### Explicit Exclusions

No new endpoints, DTO changes, schema/migrations, dependencies, runtime upgrades, model changes, collection/index changes, isolation-level changes, distributed locks, triggers, background workers, recovery APIs, Project RAG, recursive expansion, client changes, or provider spending. No new production-style test hooks or fault endpoints. No Docker/live stores in Stage 01. No AM04 fresh initialization, host cleanup, cache pruning or environment recreation. No Git stage/commit/push/merge/branch changes. Any material architectural/API/schema/dependency change requires STOP and owner decision.

## 5. Inherited Contracts, Decisions & Invariants

### Approved Decision Ledger

| ID        | State  | Contract                                                                                                                                                                                                                 |
| --------- | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| D-AM05.01 | LOCKED | Dynamic Stage 02: reuse accepted image/container if reviewed packaged inputs and actual parity are unchanged; rebuild only for approved deployment-sensitive changes. Unexpected drift is a STOP, not automatic rebuild. |
| D-AM05.02 | LOCKED | Isolated process-local fault injection using actual packaged application and real development stores; no global service disruption or persistent test hooks. Label evidence class accurately.                            |
| D-AM05.03 | LOCKED | Native PostgreSQL contention evidence with both relevant orderings, bounded waits and committed-state assertions; reuse applicable earlier probes.                                                                       |
| D-AM05.04 | LOCKED | At most two verification-only repair/retry cycles in Stage 02 if explicitly authorized; preserve literal failures and rerun affected gates.                                                                              |
| D-AM05.05 | LOCKED | Stage 01 may correct demonstrated application defects within existing approved contracts without per-fix approval; otherwise preserve source exactly.                                                                    |
| D-AM05.06 | LOCKED | Stage 02 application defect requires STOP, return to Stage 01, review and fresh Stage 02 approval. No hot patching or source overlays.                                                                                   |

D-AM05.05 supersedes the earlier proposed per-defect approval requirement, not the architecture or stage gates. D-AM04.05–08 retained-candidate, rollback retention and material preservation apply when replacement is required; D-AM04.09/.12–15 one-time setup is not recurring authority. Preserve D-AM03.07 shared ErrorCode additive FILE_DELETING and D-AM03.08 FileUpload binary format exactly; no new inherited schema differences.

### Persistence, Domain & Transaction Invariants

PostgreSQL owns identity, resource lifecycle and direct references. Composite owner FKs and PKs enforce same-owner and uniqueness; native CASCADE removes association rows on canonical physical deletion (ORM and explicit SQL DELETE). Project → File lock order for attachment; Project lock serializes membership mutations; Folder attachment uses existing owner lookup and native FK. No DB transaction held across Qdrant cleanup, ingestion, generation or SSE. Do not introduce manual membership cleanup or Project-owned vector operations. Project updated_at is metadata-only; live joined membership DTOs reflect canonical names/descriptions/status, no snapshots or recursive expansion.

### Public API & Error Contracts

| Operation                                                                                     | Existing contract to preserve                                                                                  |
| --------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| GET `/projects/{project_id}/files`, `/projects/{project_id}/folders`                          | Direct owner-scoped live metadata; existing states visible while row exists                                    |
| PUT `/projects/{project_id}/files/{file_id}`                                                  | New 201, repeated eligible 204; owned deleting 409 FILE_DELETING even if already attached; missing/foreign 404 |
| PUT `/projects/{project_id}/folders/{folder_id}`                                              | New 201, repeated 204; owned existing Folder only, no virtual root                                             |
| DELETE `/projects/{project_id}/files/{file_id}`, `/projects/{project_id}/folders/{folder_id}` | 204 existing/absent after Project authorization; no target lookup disclosure; canonical resources untouched    |
| DELETE `/projects/{project_id}`                                                               | Owned Project and associations only; repeat missing 404                                                        |
| GET/PATCH `/projects/{project_id}`, Project collection GET/POST                               | Existing metadata, CRUD, auth and timestamp contracts                                                          |
| Existing Drive upload/delete/read/update and Folder routes                                    | Preserve exact checkout routes/status/DTOs and lifecycle; do not invent Folder deletion endpoint               |
| POST `/files/{file_id}/ask`, `/folders/{folder_id}/ask`                                       | Existing owner/ready gates, authorized exact scope, fallback, citations and SSE                                |

All 30 application operations (11 Project, 19 inherited) remain. Preserve authentication-before-validation, 401 INVALID_ACCESS_TOKEN, path validation, missing/foreign privacy, bodyless membership request/query validation, sanitized errors and approved PUT CORS extension. Resolve exact error codes from existing contract; no guessed new codes. Two-owner tests must prove no foreign resource disclosure or writes. No client/model-supplied ownership authority.

## 6. Implementation Requirements

### R01 — Establish Coverage Inventory & Fixture Design

Crosswalk existing tests and actual prior native evidence to the matrices below; identify gaps rather than duplicate entire AM04 acceptance. Create synthetic two-owner fixtures with root/nested Files and Folders, multiple Projects sharing a File, overlapping direct File/Folder references, unrelated same-owner and foreign sentinel rows/vectors. Use unique IDs and an ownership ledger. For real lifecycle cases use actual normal PostgreSQL/Qdrant; distinguish seeded deterministic vectors from actual upload/embedding. Use existing installed models only where needed to prove successful real ingestion; no download or live Gemini. Deterministic generation is acceptable for inherited Ask regressions and must be labeled. Do not assert new retrieval quality or model performance.

### R02 — Verify Canonical File Lifecycle (AC-19)

| Case                                                  | Required result and evidence                                                                                                                                                                                                                                                                       |
| ----------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| L01 Processing attachment and successful finalization | Attach owned root/nested processing File; list processing; actual successful finalization preserves association and shows ready; no Project timestamp change. Include actual upload path with controlled observation where feasible; seeded state alone is not full upload evidence.               |
| L02 Normal Drive deletion                             | Actual HTTP delete of ready File shared across Projects; exact Qdrant cleanup; native ORM row deletion cascades all links; Projects, other resources and vectors unchanged.                                                                                                                        |
| L03 Deleting boundary                                 | Observe committed deleting before cleanup; existing memberships visible; new/repeated PUT 409; new Ask excluded; detachment allowed; retry does not change deleting timestamp unnecessarily.                                                                                                       |
| L04 Cleanup failure and retry                         | Inject failure at exact-file Qdrant cleanup boundary; confirm retained deleting row and links, sanitized error, no premature physical delete; retry with real cleanup and cascade. Include cleanup completed but acknowledgement failed or partial cleanup equivalent, with observed vector state. |
| L05 Finalization failure                              | Fail final SQL transaction before commit after confirmed vector cleanup; row/links retained deleting; retry safely completes. Distinguish actual committed deletion from lost acknowledgement.                                                                                                     |
| L06 Concurrent Drive deletion                         | Two actual authorized competing delete requests; safe repeated exact cleanup and finalization; fresh request after disappearance returns existing not-found; no unrelated mutations.                                                                                                               |
| L07 Project/detach isolation                          | Delete Project and detach existing/absent File/Folder references; canonical rows/vectors and other Projects preserved; no Qdrant call from Project operations.                                                                                                                                     |
| L08 Folder cascade                                    | Verify native FK cascade on physical Folder deletion in approved isolated fixture scope; exercise existing public lifecycle only if present. No new Folder deletion API or recursive deletion policy.                                                                                              |

Normal deletion commits deleting, performs exact Qdrant cleanup, then physically deletes canonical row in separate transaction. Never assert atomicity across stores. For failure cases record exact pre/post status, membership counts, timestamps, points and error. Drive owns retry, not Projects.

### R03 — Verify Upload Compensation (AC-20)

| Case                                                              | Required result                                                                                                                                 |
| ----------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| U01 Ingestion failure after durable processing row and attachment | Actual compensation removes exact points then explicit SQL DELETE cascades all memberships; upload reports existing sanitized failure.          |
| U02 Qdrant compensation failure                                   | Processing recovery row and memberships retained; points may remain; no Ask eligibility; unrelated data unchanged.                              |
| U03 SQL compensation failure after cleanup                        | Fail before physical DELETE commit; row and links remain, exact points absent; no false success.                                                |
| U04 Ready finalization failure before commit                      | Reconcile canonical state before cleanup; preserve recovery row if cleanup incomplete.                                                          |
| U05 Ready commit succeeds but acknowledgement fails               | Prove actual committed ready state then existing reconciliation returns to non-ready before cleanup; verify final row/link/point outcome.       |
| U06 Reconciliation failure                                        | If safe reconciliation cannot be established, do not proceed with vector cleanup; preserve observed recovery state and report existing failure. |

Use actual transaction boundaries and process-local wrappers; do not fabricate commit results or assert a ready row can never exist in an ambiguous failure window. Verify existing compensation contract, including guard against incompatible lifecycle transitions; report any contract ambiguity rather than invent recovery semantics. No automatic processing retry or new public recovery API. Fixture cleanup is separately authorized exact-ID maintenance, not proof of a public recovery feature.

### R04 — Verify Native Concurrency (AC-21/22)

Use independent sessions and real competing HTTP requests where applicable; observe actual lock holder/waiter via `pg_stat_activity`, `pg_blocking_pids()` and `pg_locks`, with identified backend PIDs, transaction/tuple/relation evidence as applicable. Use bounded synchronization and deadlines; no sleep-only proof. Record initial state, actual ordering, responses, committed rows, timestamps, unrelated sentinels and termination. Reuse AM03 six probes and extend missing cases. SQL-controlled parent mutation proves DB ordering, not two public HTTP operations; include actual competing application operations for the relevant public lifecycle claims.

| Case                                  | Required orderings/outcomes                                                                                                                                                                                                                  |
| ------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| C01 Duplicate File/Folder PUT         | Initially absent: exactly one 201 and one 204, one row; initially present: both 204, one row.                                                                                                                                                |
| C02 Duplicate File/Folder DELETE      | Initially present and absent: both 204, no row, canonical resources intact.                                                                                                                                                                  |
| C03 File/Folder PUT vs DELETE         | Both serialized orders, initially absent and present; PUT status reflects actual prior membership; final state follows last mutation.                                                                                                        |
| C04 File/Folder PUT vs Project DELETE | Attach first: committed link cascades; delete first: attach 404; no Project or dangling links, canonical resources preserved.                                                                                                                |
| C05 File PUT vs deleting transition   | Attach first: eligible 201/204, link retained until physical delete; transition first: 409 even repeated.                                                                                                                                    |
| C06 File PUT vs physical File DELETE  | Eligible attachment before lifecycle deletion cascades; physical deletion first: 404; if already deleting before physical removal, attachment 409 while row exists. Do not force an impossible eligible insertion after deleting transition. |
| C07 File PUT vs upload compensation   | Attachment first: successful compensation cascades; compensation first: 404; incomplete compensation retains recovery row and committed links.                                                                                               |
| C08 Concurrent File DELETE            | Both authorized in-flight requests settle safely; verify actual lifecycle and exact cleanup, fresh missing response.                                                                                                                         |

Test Project→File lock order and existing Project serialization, no unexpected deadlock/timeout/500, no duplicates or dangling/cross-owner state. Use actual transaction order rather than HTTP arrival order. Release all locks, join workers, rollback failed transactions and prove no residual sessions/fixtures. A prior probe may be reused as historical supporting evidence but required current AM05 contention must execute. Avoid changing isolation or lock strategy unless a demonstrated defect can be fixed within approved contracts.

### R05 — Preserve Security, Metadata & Inherited RAG Contracts

Verify AC-17/18 live direct metadata and Project timestamp isolation on rename, processing→ready, deleting, detach and cascade. Verify affected AC-11–16 eligibility/idempotence and same-owner/foreign/missing cases; native FK rejection for cross-owner and dangling links. Preserve all 11 Project operation contracts and 30-operation OpenAPI baseline; run applicable auth, DTO, validation, CORS and inherited Drive regressions. No foreign target existence disclosure on detach.

For new File/Folder Ask, reject/exclude non-ready/deleted sources before retrieval; preserve exact authorized filters, canonical citations and SSE. For already-authorized request, deletion may occur after snapshot; no immediate revocation promise. Test empty retrieval fallback vs genuine retrieval error using deterministic provider and real-store evidence as applicable. No locks across streaming or provider call. Project membership must not change existing Ask scopes or initiate indexing/generation. No client/browser work unless separately approved.

### R06 — Prepare Verification Tooling & Conditional Deployment

Reuse actual AM03/04 observers and evidence consumers. Test target guards, exact lock identity, timeout/failure propagation, immutable receipts, fixture cleanup and material-preservation comparisons. Use a fresh exclusive evidence namespace. Prepare the reviewed package-input manifest, fault boundaries and conditional deployment recommendation; do not execute live checks in Stage 01. Apply D-AM05.05 only to demonstrated in-contract defects.

### R07 — Reconcile Documentation & Prepare Review

Complete Section 10 at the actual stage boundary; preserve historical evidence and original criteria. Prepare the Stage 02 authorization inventory and mandatory explain-back.

## 7. Stage 01 — Implementation & Local Acceptance

1. Complete preflight and coverage crosswalk; establish local exact interpreter and pinned graph without reinstalling unless separately authorized. Use current MANUAL and scoped commands; record actual versions, pip check and relevant parity inputs.
2. Implement focused tests and verification tooling for R01–R05. Use deterministic barriers/fault wrappers for offline cases; prepare real-store scripts but do not execute them. Test verification tooling itself, including comparator rejection of material drift, fixture cleanup guards, timeout handling and evidence ledger correctness.
3. Reproduce any application defect, distinguish test/tool/environment failure, implement minimal in-contract correction, rerun failing test and affected regressions. Preserve source unchanged if no defect. STOP for material decision conflicts.
4. Run focused lifecycle/membership/auth/Ask tests, applicable full offline suite (`python -m tests.offline --report <fresh-evidence-path>` where current MANUAL confirms), tooling tests, Pyright using established interpreter/tooling, syntax checks, pip check and `git diff --check`. Record exact commands, exit codes, counts, failures and corrections. No invented test counts. Offline/mocked results do not prove native stores or HTTP.
5. Prepare reviewed Stage 02 plan: exact target context/service/immutable baseline, source/input manifest, fixture ledger design, fault injection mechanism, native probe order/deadlines, cleanup/recovery plan, evidence paths, required permissions and conditional path. Identify any source/package changes versus accepted baseline; tests-only changes outside packaged inputs select Path A provisionally. Inspect Dockerfile/context rules statically; do not assume all test changes are excluded.
6. Reconcile documentation at local boundary, append actual CONTEXT and MANUAL procedures with unrun Stage 02 explicitly labeled. Report A-criteria and explain-back. **STOP for owner review; Stage 02 NOT AUTHORIZED.** Status BUILDING while incomplete; IMPLEMENTED when required local work is complete, runtime acceptance outstanding.

## 8. Stage 02 — Integrated/Runtime Acceptance (Requires Separate Approval)

**NOT AUTHORIZED until separate explicit GO.**

### Proposed Runtime Targets

| Surface  | Target / constraint                                                                                     |
| -------- | ------------------------------------------------------------------------------------------------------- |
| Context  | Actual owner-approved Docker context; Compose project `atlas`                                           |
| Path A   | Existing `atlas-server:latest` and `atlas-server-1`, unchanged immutable identities                     |
| Path B   | `atlas-server:phase-03-plan-02-am-05`, canonical server retained through promotion                      |
| Stores   | Existing normal PostgreSQL and Qdrant, exact configured database/collection; no migration or recreation |
| Evidence | Fresh exclusive `server/.evidence/` namespace; protected baseline and exact fixture ledger              |
| Final    | Healthy normal services, accepted image latest, no residual fixtures or test tooling                    |

### Execution Gates

P1 preflight → P2 approved reuse or replacement → P3 packaged acceptance → P4 lifecycle/compensation → P5 concurrency and regression → P6 cleanup and mandatory acceptance gate → P7 final deployment audit. Any unresolved mandatory failure blocks closure and promotion.

### S02-P1 — Fresh Baseline & Scoped Authorization

This section is a proposed execution contract, not permission. Obtain explicit owner GO for chosen path, Docker operations, exact synthetic writes/cleanup, native sessions and isolated fault injection, temporary packaged test tooling and up to two verification-only repairs. If replacement is needed, approval must name server-only build/replacement/promotion/obsolete-image removal and recovery scope. No migrations, broad resets, provider calls or unrelated changes.

Inspect current Docker context, canonical server, actual immutable IDs, image references, Config/HostConfig/mounts/network, health, normal PG/Qdrant identities, versions, schema/collection/aliases, application source and dependency-input hashes, installed graph, model artifacts and pip check. Compare reviewed Stage 01 manifest with accepted AM04 evidence and actual package. Capture protected rows/points/payloads/vectors, catalog, volumes, networks, unrelated containers/images (including Lightning if present), build cache IDs and historical evidence. Protect private backups and verify recoverability/checksums as required by root AGENTS. No credentials in logs. Existing data need not be empty; never assume historical empty state. STOP on unexplained drift or unsafe baseline. No automatic rebuild to hide mismatch.

### S02-P2 — Establish Actual Runtime

#### Path A — Reuse (Preferred)

If no deployment-sensitive changes and parity passes, reuse existing `atlas-server:latest` immutable image and `atlas-server-1` container. No build, replacement, retag, removal or restart solely for testing. If existing services are stopped, start only with scoped approval using documented same-container Compose start; do not use generic up that could recreate due to historical candidate reference string. Record exact same image/container identities before and after. Execute all common acceptance below.

#### Path B — Conditional Server Rebuild

Only when reviewed application/packaged inputs changed and owner approved replacement:

1. Retain prior latest image and recovery metadata; build `atlas-server:phase-03-plan-02-am-05` using reviewed source, existing exact pins/base and cache. No upgrades or fresh model downloads by default; unexpected download/network requirement is a STOP for disposition. Verify immutable candidate ID and packaged inputs. Build failure leaves existing server untouched.
2. Stop/remove only old canonical server container; retain old image. Create new canonical server from candidate using existing Compose config and normal PG/Qdrant services/volumes/network. No temporary acceptance containers, datastore recreation or migration. Verify health and package/runtime parity. Record new container ID and exact config.
3. Execute all common acceptance directly against this retained candidate. Do not overlay application source or patch live application. If mandatory gate fails, retain prior image and candidate evidence; STOP or use only approved verification repair policy. Restore prior deployment only under explicit recovery authority; do not claim old container identity can be restored after removal.

### S02-P3 — Packaged Acceptance & Actual HTTP Baseline

- Run actual HTTP integration against canonical server using synthetic users and ledger-owned fixtures. Execute normal lifecycle, membership, CRUD and security cases, actual concurrent HTTP operations and independent PG observers. Use existing approved auth test setup; no external email/provider spending. Verify native catalog/FKs and committed state independently. Use exact Qdrant file filters and inspect actual point data, not just counts.
- Run packaged applicable offline suite and affected regressions using existing packaged application. Where necessary stage only missing reviewed/checksummed tests and static references plus isolated test environment (AM04 pattern: system-site-packages venv without pip, pinned test-only dependencies, no application/migration overlay or application-runtime graph changes). Prefer external scripts where sufficient. Record staged manifest, collision checks and exact cleanup; do not overwrite actual `.env`. No new dependencies or permanent tools. Use fresh evidence namespace and preserve prior seals.

### S02-P4 — Native Lifecycle & Compensation Acceptance

Execute R02/R03 in full, including normal actual HTTP lifecycle cases and independent native state checks.

- Execute L/U fault cases in isolated test process using packaged app, real stores and narrowly scoped process-local injection. Prove actual transaction and cleanup boundaries; use deterministic provider only where appropriate. Distinguish actual canonical HTTP, packaged in-process/ASGI, native SQL and injected failure evidence. An injected process does not modify the running HTTP process. If required case cannot be reproduced safely with existing seams, STOP for owner decision; no global Qdrant outage or production test hooks.

### S02-P5 — Native Concurrency & Inherited Regression

- Execute C01–C08 with bounded independent sessions, actual observed blockers and both relevant orderings; distinguish SQL-held lock from competing public request. Verify no residual transactions or workers. Run applicable native regression and OpenAPI comparisons; reuse prior evidence only as supporting history, not fresh PASS. No need to repeat unrelated AM04 installation/model benchmarks or AM06 full PLAN closure.
- Record actual commands/results and all failure/repair cycles. Two cycles maximum if authorized, verification-only changes; preserve original failure, diagnose, rerun affected checks and dependent gates. Application defect returns to Stage 01. Never weaken assertions or mark a mandatory failed gate passed by inference.

### S02-P6 — Exact Cleanup & Mandatory Acceptance Gate

Use exact ledger-owned IDs for synthetic cleanup, including recovery rows/points and any authorized disposable DB within normal PG. Confirm ownership and scope before deletion; no global collection/table resets or broad deletes. Verify fixture absence, no residual sessions, exact protected rows/points and catalog/collection configuration, volumes, network attachments, unrelated resources, historical evidence and entry cache IDs. Copy private evidence to host and checksum independently before removing staged tooling. Confirm original application-runtime graph/source/model hashes and pip check. Compare stable configuration strictly; record incidental runtime metadata changes per D-AM04.08, not byte-identical volatile observations. No automatic exceptions from historical AM04 audit. Path A same original image/container; Path B same accepted candidate container after promotion. Verify actual health and final intended tags. Seal fresh evidence, reconcile criteria and docs. STOP on any unresolved mismatch; no automatic destructive restoration.

### S02-P7 — Final Deployment Audit & Conditional Promotion

After all prepromotion acceptance, cleanup, preservation and recovery gates pass, assign `atlas-server:latest` to the exact accepted immutable candidate ID without recreating/restarting tested container. Verify tag and container identity/config/mounts/health. Inspect references; remove only exact obsolete prior image and redundant candidate tag after successful promotion and approved reference checks; no force/prune. If prior image is referenced elsewhere, STOP for disposition rather than remove unrelated references. Final audit must prove latest-only intended server reference, same tested container, protected data/resources and no test tools. No generic Compose up solely to update container's original image-reference string.

For Path A, prove unchanged original image/container and no build, replacement, retag or removal. For both paths, independently verify final health, exact protected state, evidence integrity and documentation after any approved promotion. No closure before final audit PASS.

## 9. Acceptance Criteria & Evidence Matrix

All criteria initially NOT RUN. Use PASS/FAIL/BLOCKED/NOT RUN; N/A only for explicitly conditional path with evidence and justification. Each row records command/probe, exit/result, evidence path/hash, observed state, execution class and applicable PLAN IDs. Historical evidence labeled separately. No criterion waived by passing a different test.

### Stage 01 — Implementation & Local Acceptance

- [x] **A01 (S1) — Preflight:** Correct checkout, prerequisites, preserved user changes and coverage inventory. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-26.
- [x] **A02 (S1) — Lifecycle Tests:** Focused deterministic lifecycle L01–L08 tests as applicable; actual results. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-19.
- [x] **A03 (S1) — Compensation Tests:** Compensation U01–U06 deterministic boundary tests; actual results. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-20.
- [x] **A04 (S1) — Regression & Probe Preparation:** Membership/ownership/metadata/Ask regressions and prepared C01–C08 probes. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-17–18,21–25.
- [x] **A05 (S1) — Targeted Corrections:** No unnecessary source changes; each correction has failing reproducer/root cause/regression; approved contracts preserved. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-19–25.
- [x] **A06 (S1) — Local Acceptance:** Full applicable offline suite, tooling tests, Pyright, syntax, pip check, diff check pass. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-24,26.
- [x] **A07 (S1) — Review & STOP:** Stage 02 manifest, path recommendation, fixture/fault/lock/cleanup plan, docs and mandatory STOP. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-26.

### Stage 02 — Native & Packaged Acceptance

- [x] **A08 (S2) — Authorized Baseline:** Fresh explicit authorization, actual baseline and parity, protected-state/recovery evidence. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-26.
- [x] **A09 (S2) — Conditional Deployment:** Correct conditional deployment: A same image/container or B approved candidate build/replacement; exact IDs/config. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-26.
- [x] **A10 (S2) — Successful Finalization:** L01 actual successful ingestion/finalization and live processing→ready association evidence. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-19,20.
- [x] **A11 (S2) — Drive Deletion:** L02/L03 actual HTTP/native deletion, deleting visibility/rejection and multi-Project cascade. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-19.
- [x] **A12 (S2) — Cleanup Failure & Retry:** L04/L05 injected failure and retry with real stores, exact points and retained row/links. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-19.
- [x] **A13 (S2) — Concurrent Drive Deletion:** L06/C08 actual concurrent delete and safe finalization. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-19,22.
- [x] **A14 (S2) — Project Isolation & Folder Cascade:** L07/L08 Project/detach isolation and native Folder cascade, no Project vector cleanup. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-19,25.
- [x] **A15 (S2) — Successful Compensation:** U01 actual compensation SQL DELETE cascade and exact vector cleanup. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-20.
- [x] **A16 (S2) — Incomplete Compensation:** U02/U03 incomplete compensation retains recovery row and memberships. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-20.
- [x] **A17 (S2) — Finalization Reconciliation:** U04–U06 actual committed-state reconciliation/failure boundaries. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-20.
- [x] **A18 (S2) — Duplicate Membership Mutations:** C01/C02 native duplicate add/remove File and Folder, observed contention and final rows. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-21.
- [x] **A19 (S2) — Competing Add/Remove:** C03 both add/remove orderings, initial absent/present, exact statuses/state. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-21.
- [x] **A20 (S2) — Project Deletion Races:** C04 both Project deletion orderings for File/Folder attachment. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-22.
- [x] **A21 (S2) — File Deletion Races:** C05/C06 deleting/physical deletion races, legal eligibility and cascade outcomes. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-22.
- [x] **A22 (S2) — Compensation Races:** C07 compensation race and incomplete recovery outcomes. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-20,22.
- [x] **A23 (S2) — Native Integrity:** Native same-owner constraints, no dangling/duplicate links, bounded sessions, sentinel preservation. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-21–23.
- [x] **A24 (S2) — Metadata & Public Contract:** Live metadata and Project timestamp isolation; affected auth/DTO/status/CORS; exact 30-operation contract. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-17–18,23.
- [x] **A25 (S2) — Inherited Drive & Ask:** Inherited File/Folder Ask/Drive regressions, readiness/snapshot/fallback/citation/SSE; no Project RAG. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-24–25.
- [x] **A26 (S2) — Packaged Acceptance:** Applicable packaged suite, exact package/runtime parity and evidence-class separation. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-24,26.
- [x] **A27 (S2) — Cleanup & Preservation:** Exact fixture/tool cleanup, protected data/config/evidence/cache preservation and final health. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-26.
- [x] **A28 (S2) — Final Deployment:** Path A no replacement/tag mutation or Path B same-container promotion and exact obsolete-reference cleanup; final audit. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-26.

### Documentation & Independent Closure

- [x] **A29 (S2) — Independent Closure:** Complete A01–A28 reconciliation, eight-document audit, sealed evidence, independent status and final diff check. Evidence: actual applicable command/probe, result and artifact reference; PLAN AC-26.

### PLAN Acceptance Contribution

| PLAN criteria | AM05 contribution                                                     |
| ------------- | --------------------------------------------------------------------- |
| AC-11–16      | A04, A18–24: affected membership and ownership regressions            |
| AC-17–18      | A10–12, A24: live metadata and timestamp isolation                    |
| AC-19         | A02, A10–14: canonical lifecycle, recovery and cascade                |
| AC-20         | A03, A15–17, A22: compensation and recovery                           |
| AC-21         | A18–19, A23: duplicate and competing membership mutations             |
| AC-22         | A13, A20–23: parent deletion and compensation races                   |
| AC-23–25      | A04–06, A23–26: API, inherited regressions and scope discipline       |
| AC-26         | A01, A07–09, A26–29: runtime, preservation, documentation and closure |

A10–A25 require actual evidence at their stated boundaries; local mocks alone cannot close them. AM06 independently reconciles all 26 PLAN criteria. Preserve the original 19 PHASE and 26 PLAN definitions.

## 10. Documentation Reconciliation

Review all eight surfaces at Stage 01 and Stage 02. Produce per-file row: file, inspected section, applicability, changed section/diff or exact no-op reason, evidence, reviewer disposition. No forced irrelevant edits.

| File                        | Review focus                                                                                                                 |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| Root AGENTS                 | Dynamic reuse/rebuild policy, status, safety; preserve universal gates                                                       |
| server/AGENTS.md            | Lifecycle/transaction contracts and runtime procedure; update only actual changes                                            |
| client/AGENTS.md            | No client contract changes expected; justify no-op                                                                           |
| .agents/skills/rag/SKILL.md | Inherited ingestion/Ask lifecycle boundaries; no-op if unchanged                                                             |
| PHASE_03.md                 | Reconcile stale active AM04 pending summary and actual AM05 state; retain PHASE BUILDING                                     |
| PHASE_03_PLAN_02.md         | Record approved AM05 decisions and actual workstream status; preserve 26 criteria and historical dispositions                |
| PHASE_03_PLAN_02_CONTEXT.md | Append chronological commands/results, failures, corrections, approvals, IDs, evidence and status                            |
| PHASE_03_PLAN_02_MANUAL.md  | Reproducible verified procedures for both applicable paths, fixtures/probes, cleanup and limitations; label unrun procedures |

Codex owns CONTEXT/MANUAL. Preserve historical prefixes, original 19 PHASE/26 PLAN criteria and sealed AM04 evidence; use explicit UTF-8 comparisons. No retroactive rewrite or status claim based on source alone. Missing required documentation or unjustified no-op blocks closure.

## 11. Approval, STOP/GO & Completion Rules

Stage 01 implementation permission permits scoped tests and demonstrated in-contract fixes only. STOP after local report even if all tests pass. Stage 02 requires fresh exact approval; dynamic path recommendation is not authority. Unexpected drift, unsafe data, architectural conflict, application defect in Stage 02, exhausted repair limit or unresolved mandatory failure requires STOP. Preserve prior image until required prepromotion gates pass; no promotion on failed acceptance. No broad destructive operations, migrations, provider spending or Git mutations. Report recovery needs and obtain specific authority.

Stage 01 status BUILDING while incomplete; IMPLEMENTED when required local implementation is complete but runtime acceptance remains outstanding. Stage 02 VERIFIED only after every mandatory criterion and documentation gate passes with actual evidence and approved conditional-path dispositions. PLAN_02 and PHASE_03 remain BUILDING; do not auto-start AM06 or commit/push. If incomplete, report IMPLEMENTED at most where appropriate and list unresolved criteria.

## 12. Required Explain-Back

### Stage 01 — Report & Mandatory STOP

| Field          | Required content                                                                                                                |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| Checkout       | Branch, HEAD, baseline/final status and preserved user edits                                                                    |
| Implementation | Changed/new files, tests/tooling vs application source, each defect/reproducer/root cause/fix or exact no-source-change finding |
| Decisions      | D-AM05.01–06, inherited contracts, unresolved decisions and deviations                                                          |
| Verification   | Actual commands, exit statuses, counts, failures/corrections, negative tests and unrun checks                                   |
| Acceptance     | A01–A29 status/evidence and PLAN contributions; Stage 02 NOT RUN                                                                |
| Documentation  | Eight-document reconciliation and actual CONTEXT/MANUAL entries                                                                 |
| Review gate    | Stage 01 STOP; selected Path A/B recommendation, exact manifest comparison, Stage 02 operations, risks and approvals needed     |

### Stage 02 — Only After Separate Explicit Approval

Additionally report actual immutable image/container IDs, source/package/config parity, build or reuse rationale, real HTTP/native/packaged/injected results separately, observed lock graphs/orderings, lifecycle state transitions and exact cleanup, repair cycles and literal failures, protected-state comparisons, promotion/removal results if applicable, final evidence seal and all criteria. Explain why canonical ownership, cascade direction, recovery states and transaction ordering are correct and what remains unverified. State Amendment/PLAN/PHASE independently. STOP; no automatic next workstream.

### Current AM05-specific continuation authorization

The owner explicitly superseded the numerical limit in D-AM05.04 and S02-P5 solely for remaining AM05 verification-only tooling, evidence and cleanup corrections. Original failures/cycles remain historical. Comprehensive evidence sufficiency audit precedes runtime; exact scoped safe cleanup and preservation remain mandatory. Material application/architecture/security/preservation failures, impossible acceptance or repeated tooling corrections without meaningful progress require STOP. This does not authorize source/dependency/Docker configuration changes, replacement, Git mutations or AM06. See latest CONTEXT for exact authority and execution.
