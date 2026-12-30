# PHASE_03_PLAN_01 — Implementation Context

## Current state

- **Amendment 01:** `VERIFIED`. Local, packaged and separately approved real PostgreSQL resolver acceptance, exact fixture cleanup and preservation passed. **PLAN_01 / PHASE_03:** `BUILDING`; remaining product workstreams are incomplete.
- **Amendment 02:** `VERIFIED`; local and source-matched packaged regressions, real PostgreSQL/Qdrant retrieval/lifecycle, cached BGE-M3 semantic evaluation, capacity matrix and exact cleanup/preservation passed under separate Stage 02 approval. The initial harness cleanup failure and successful exact-ledger recovery remain recorded below.
- **Amendment 03:** `VERIFIED`; immutable canonical source binding, shared request-local grounding, unified eight-field File Ask citations and client compatibility passed local, packaged, real-store/HTTP/browser and exact preservation acceptance.
- **Delivered boundary:** Amendments 01–03 VERIFIED internal foundations/File citations. Amendment 04 Stage 01 BUILDING implements Folder API and sole File chat route locally; runtime acceptance, numeric input policy/model parity, Folder composer/chat and Projects remain pending. PLAN_01 / PHASE_03 stay BUILDING.
- **Amendment 04:** Stage 01 BUILDING; local deterministic checks passed; Stage 02 not started. Approved overflow contract, unset production token ceiling/fail-closed nonempty File/Folder behavior; see latest chronological entry and MANUAL. Original planning prompt unchanged as required.
- **Evidence boundary:** Amendments 02/03 used cached server source-copy builds; Amendment 03 installed and verified the accepted canonical container. Semantic relevance is measured on `aster-v1`; controlled capacity is separate. Generation acceptance was deterministic. Exact Gemini token capacity/answer quality, final numeric policies and public Folder Ask acceptance remain unclaimed.

## Amendment 01 — 2026-11-24 — Stage 01

### Authorization, prerequisites and preserved work

- User requested the PHASE transition, Stage 01 implementation of `01_CANONICAL_FOLDER_SCOPE_RESOLUTION.md`, local checks and a mandatory review STOP. After a read-only planning pass, the user instructed: "Implement the plan." Stage 02 was not approved.
- Read root AGENTS, server AGENTS and the RAG skill before the PHASE/PLAN, historical Phase 2 closure evidence and current Amendment; inspected targeted source/tests and the existing runner. No client implementation is involved.
- Observed branch `phase-03/plan-01`, HEAD `e332b2fc97370e038c88928177d1505faf2f8071`, empty staged diff. `git merge-base --is-ancestor origin/phase-02/plan-04 HEAD` returned 0 during planning; recent history includes the Phase 2 merge and completed Amendment 06.
- Pre-existing modified files: root/server/client AGENTS, RAG SKILL and `.gitignore`. Pre-existing untracked files: PHASE_03, PLAN_01 and its Amendment 01 prompt. Preserved these edits; applied only narrow current-state updates to the relevant instructions/specifications. The Amendment prompt, client instructions and `.gitignore` were not edited by this implementation.
- Finalized instructions already contain unified eight-field citations and request-start deletion policy; PLAN Section 2's earlier preparation dependency is satisfied. No architecture rewrite was needed.
- Historical Phase 2 CONTEXT final closure and MANUAL Section 24 establish the inherited verified foundation. The MANUAL's opening Amendment 06 status is stale relative to its final section; preserved both historical records. Deterministic generation and the explicitly accepted historical cache-loss exception remain qualified historical evidence, not new acceptance or permission for resource loss.
- User's transition instruction explicitly requires Stage 01 `BUILDING`; it takes precedence over the Amendment prompt's allowance to report completed source as `IMPLEMENTED`. All three current statuses remain `BUILDING` at this checkpoint.

### Source, interface and ownership

| Path                                   | Responsibility                                                                                                                                 |
| -------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| `server/app/pipeline/folders.py`       | New `resolve(owner_id: UUID, folder_id: UUID, *, max_files: int) -> AuthorizedFileScope`; existing folder functions/callers preserved          |
| `server/app/schemas/scope.py`          | Frozen/slotted `FileSource(file_id, file_name)` and `AuthorizedFileScope(files)` dataclasses; tuple entries and derived `frozenset` membership |
| `server/app/errors/folder.py`          | `FolderScopeLimitError` using the established ApiError pattern                                                                                 |
| `server/app/errors/api.py`             | Add folder overflow code and 409 mapping; existing error mappings preserved                                                                    |
| `server/tests/test_27_folder_scope.py` | Sixteen focused deterministic resolver tests                                                                                                   |

- Ownership belongs in the existing folder domain pipeline; the scope module is an internal value boundary, not a public Pydantic DTO or alternate authorization service. No endpoint invokes the new resolver yet.
- Validate both IDs as UUID objects; reject strings, `None`/logical root and other types with `TypeError` before runtime/database access. `max_files` is required, integer and non-Boolean; wrong types raise `TypeError`, nonpositive values raise `ValueError`.
- One SELECT projects only folder identity, file identity and canonical name. Folder UUID/owner are in WHERE; the LEFT OUTER JOIN requires direct file location, independent file owner and `ready`. The selected folder equality binds joined file location to the requested UUID. Owned empty folders retain a null-file sentinel; missing/foreign folders produce no rows and the same existing `FolderNotFoundError`.
- SQL orders by file UUID and limits the materialized result to `max_files + 1`. File primary-key identity prevents duplicate joined entries. Exactly-at-limit returns every eligible source; overflow raises before publishing a scope. No count/read race or successful first-N truncation.
- Disable autoflush for this read statement; no flush, commit, row locks or writes. Build scalar immutable values within the existing short-lived session and return after session exit. ORM entities/cursors do not escape.
- Overflow uses code `FOLDER_SCOPE_LIMIT_EXCEEDED`, status 409 and exact safe message `This folder exceeds the supported Ask scope.` This adds an internal error representation only; no existing endpoint can produce the new resolver condition.
- SQLAlchemy entry/read/fetch/exit failures become the existing sanitized `PostgresOperationError`, distinct from missing/foreign/empty/overflow. No new question/name/UUID-inventory logging.
- The supplied ceiling is explicit. Tests at 100/101 are provisional candidate checks; no production default, environment variable, token budget or retrieval policy was chosen.
- Old captured scopes remain unchanged after independent fixture commits that rename, ready, mark deleting or remove sources; fresh resolutions see current eligibility. This proves the isolated resolver snapshot boundary, not real PostgreSQL concurrency, Qdrant cleanup races or SSE cancellation.

### Actual local verification

All Python commands below ran from `server/` with the existing `.venv/Scripts/python.exe` and these process-only settings: `HF_HUB_OFFLINE=1`, `TRANSFORMERS_OFFLINE=1`, `HF_HUB_DISABLE_TELEMETRY=1`, `PYTHONDONTWRITEBYTECODE=1`. No dependency installation or model download ran.

| Command                                                                                                                                                                  | Actual result                             |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------- |
| `.venv/Scripts/python.exe -m unittest -q tests.test_21_folders tests.test_26_api`                                                                                        | Planning baseline PASS: 25 tests, 1.389 s |
| `.venv/Scripts/python.exe -m unittest -q tests.test_27_folder_scope`                                                                                                     | PASS: 16 tests, 0.131 s                   |
| `.venv/Scripts/python.exe -m unittest -q tests.test_19_current tests.test_21_folders tests.test_23_files tests.test_24_rag tests.test_26_api tests.test_27_folder_scope` | PASS: 77 tests, 7.343 s                   |

- Focused coverage: exact two-owner UUID/name membership, duplicate names, empty/non-ready-only folders, root/sibling/child/grandchild exclusions, missing/foreign/privacy errors, strict argument validation, small boundaries and 100/101, ineligible rows not counting, bounded actual row fetch, SQL shape, snapshot immutability and subsequent canonical changes.
- Main SQLite fixture enables foreign keys. A separate disposable SQLite seam starts without FK enforcement solely to seed a foreign-owned file in an owned folder and exercise the independent owner predicate. No constraint in a real datastore was changed or bypassed.
- PostgreSQL-dialect compilation asserts owner predicates, folder-anchored outer join, eligibility in ON, selected resource in WHERE, bound, order and no row lock/recursion/count. Read-session instrumentation rejects flush/commit, observes closure and one SELECT on success/denial/overflow. SQLAlchemy errors are injected at safe local seams.
- Preserved regressions cover current-user identity, root/nested folder listing and CRUD/all statuses, file metadata/readiness/deletion, exact-file owner/readiness gates, trusted File Ask SSE/fallback and the exact 18 public application operations. The testserver is in-process; provider and datastore fixtures are isolated.
- All executed test runs passed on the first invocation. Existing Starlette/httpx deprecation warning remains; dependencies were not changed to suppress it.
- `python -m tests.run` was inspected but not executed: it performs real-model startup and Docling/BGE-M3 uploads. Host offline model availability was not established; that ingestion boundary was not needed for this resolver-only change. No full real-model or packaged-suite pass is claimed.
- No client build was applicable. No Docker/Compose, real PostgreSQL/Qdrant acceptance, migrations, live provider/browser calls, persistent fixtures or cleanup were performed.

### Stage 01 acceptance and outstanding work

| Amendment criteria | Evidence / remaining boundary                                                                                                                                             |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A01                | Matching branch, inherited Phase 2 baseline, aligned instructions and existing edits inspected                                                                            |
| A02–A08            | Source plus focused local SQL/membership/empty/bounds/errors/immutability/lifecycle evidence; real PostgreSQL portion outstanding                                         |
| A09                | Existing folder/file/RAG regressions and 18-operation inventory passed; public API/model/migration/dependency/client behavior preserved                                   |
| A10                | Actual local results above; final source/diff/new-file review recorded below                                                                                              |
| A11                | Stage 01 STOP; Stage 02 unapproved and unrun                                                                                                                              |
| A12–A13            | Outstanding: separately approved matching-source real PostgreSQL, committed independent-session observations, exact fixture cleanup and complete preservation comparisons |
| A14                | CONTEXT/MANUAL created from executed work; statuses remain `BUILDING`; full PLAN/PHASE acceptance outstanding                                                             |

- PLAN AC-01/02, bounded-scope part of AC-06 and resolver snapshot part of AC-18 have local evidence only. HTTP authentication, actual folder fallback, multi-file retrieval/citations, real PostgreSQL/two-owner acceptance and all complete PLAN/PHASE criteria remain open at their proper boundaries.
- Narrow current-state updates: root/server AGENTS, RAG SKILL, current PHASE and PLAN. Preserved 21 PLAN and 19 PHASE acceptance identifiers; no historical PHASE_02 record or planning-owned Amendment prompt rewritten.
- Downstream interface is `resolve(..., max_files=...) -> AuthorizedFileScope`, with immutable `files` UUID/name entries and `file_ids`. No retrieval consumer or future Amendment was generated.

### Unexecuted Stage 02 preparation

- Fresh explicit approval is required before runtime/Docker access or persistent fixture creation/cleanup. At that point, inspect current schema/runtime and source/package parity; do not assume the retained Phase 2 image contains this resolver.
- Proposed acceptance targets the internal resolver through the established Database/session boundary, without a fabricated HTTP route, upload, indexing or provider call. Runtime selection and any source-matching image/launcher action require an exact reviewed proposal after inventory.
- Use two uniquely owned synthetic users, direct/nested/sibling/empty folders and all file statuses with duplicate display names; maintain an exact ID ledger. Verify direct membership, privacy/empty/overflow and committed rename/new-ready/deleting/removal through independent sessions; preserve old detached scopes.
- Capture complete private before/after canonical rows/schema/catalog fingerprints and every touched resource configuration. Qdrant mutation is unnecessary; baseline any inspected/used Qdrant or Docker resource appropriately. Do not reuse historical snapshots or exceptions.
- Request approval for exact ledger cleanup in dependency-safe order; no public folder deletion feature, broad delete, reset, migration or prune. Record literal preservation mismatches and do not promote this Amendment to `VERIFIED` unless every applicable acceptance passes.

### Final Stage 01 repository review

- First stdin Python file check FAILED on mixed CRLF/LF in `server/app/pipeline/folders.py`; patch insertion retained existing CRLF lines alongside new LF lines. Normalized only the eight amendment-touched pre-existing files to LF, preserving textual content. The four new files already used LF.
- Initial default-shell normalization stopped with `PermissionError` at protected `.agents/skills/rag/SKILL.md` after normalizing the five preceding files. Normalized the two remaining specifications normally; a narrowly scoped escalated command then normalized the already-authorized RAG skill successfully. No automatic approval-review rejection occurred, and no runtime/datastore operation was involved.
- Re-ran the stdin Python static/file review: PASS for all twelve edited/new files (strict UTF-8, no BOM/NUL/CR, final newline, no trailing whitespace, no matches for the scanned API-key/JWT patterns); all five Python files parse. This targeted credential-pattern check is not a claim of a comprehensive secret audit.
- AST comparison against HEAD: all four inherited folder functions (`owned`, `listing`, `create`, `update`) are identical. Source/dependency/deployment comparison against HEAD passed for models, migrations, requirements, routers, file lifecycle, retrieval/generation, database code, client source/tests, Compose and Dockerfile. No implementation logic changed after the 77-test run; subsequent code changes normalized line endings only.
- Acceptance-identifier check PASS: complete PHASE AC-01–AC-19 and PLAN AC-01–AC-21 sets retained. Staged index remains empty. `git -c core.safecrlf=false diff --check` PASS.
- Final inventory: five application/test paths plus root/server/RAG maturity summaries, current PHASE/PLAN and new CONTEXT/MANUAL. Pre-existing client AGENTS, `.gitignore`, historical records and the current Amendment prompt remain untouched by this implementation. Branch/HEAD unchanged; no commit, stage, push, branch operation or destructive cleanup.
- Stage 01 is complete within its authorized boundary and stopped for code review. Amendment 01, PLAN_01 and PHASE_03 remain `BUILDING` by explicit user instruction; Stage 02 remains unapproved/unrun.

## Amendment 01 — 2026-11-24 — Stage 01 typing review follow-up

- User reported Pylance errors in `server/tests/test_27_folder_scope.py` and authorized the correction plan with "You can implement." This authorizes local fixes only; Stage 02 remains unapproved.
- Earlier runtime and AST checks did not include static type analysis; the reported test diagnostics were missed. Historical runtime passes above remain valid, but do not establish typing acceptance.
- Reconfirmed branch `phase-03/plan-01`, unchanged HEAD `e332b2fc97370e038c88928177d1505faf2f8071` and empty staged index. Preserved existing changes and test formatting.
- Replaced the callable passed to `Database.sessions` with a real `sessionmaker[Session]` configured for `ReadSession`; a typed optional observation list records created sessions. Annotated injected SQLAlchemy failures and narrowed the failure fixture to `ReadSession` before assignment. Production database types remain unchanged.
- Intentional invalid-input calls use a local `Callable[..., AuthorizedFileScope]` cast. SQL fixture tables use a concrete `Table` cast. Immutability checks use normal `setattr` and dynamic lookup without bypassing frozen dataclass behavior; canonical fixture reads assert existence before mutation/deletion. All sixteen test methods and their runtime contracts remain.
- Changes in this follow-up are limited to the test file and current PLAN CONTEXT/MANUAL; no production source, dependencies, configuration or public contracts were edited.

### Actual follow-up checks

| Check                                                                                                              | Actual result                                                     |
| ------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------- |
| Existing offline environment, `python -m unittest -q tests.test_27_folder_scope`                                   | PASS: 16 tests, 0.315 s                                           |
| Same six-module regression command recorded above                                                                  | PASS: 77 tests, 9.379 s; existing Starlette/httpx warning remains |
| Cached Pyright 1.1.414, explicit Pylance local typeshed, existing server interpreter, entire corrected test module | PASS: 0 errors, 0 warnings, 0 informations                        |

- Found the existing Pyright package under the local npm `_npx` cache; no installation/download or npm execution occurred. Its first invocation with default stub discovery failed with 609 errors and 39 warnings, including unresolved Python builtins. Re-running with the explicit installed Pylance `typeshed-fallback` directory passed; no diagnostic suppression or repository analysis setting was added. The exact successful command is in MANUAL Section 5. This is CLI static analysis, not a claim of a refreshed VS Code diagnostics panel.
- Final targeted file check PASS: all three follow-up files use strict UTF-8/LF, no BOM/NUL/trailing whitespace and a final newline. Test AST parses, all sixteen test methods remain, and no type-ignore suppression was introduced. `git -c core.safecrlf=false diff --check` PASS; branch/HEAD unchanged and staged index empty.
- No Docker/Compose, live datastore, migration, provider or browser verification ran. Amendment 01 / PLAN_01 / PHASE_03 remain `BUILDING`; STOP for code review.

## Amendment 01 — 2026-11-24 — Stage 02

### Authorization and bounded implementation

- Following Stage 01 review and typing correction, the user approved Stage 02 planning, selected the retained-image fallback to avoid expensive dependency/model rebuilds, and required exactly one final Atlas server image and container. The user then authorized the complete proposed procedure with "You can implement." Execution began only after Plan Mode ended and the user repeated authorization.
- Approval covered the explicit PostgreSQL fixture creation and exact-ledger cleanup as separate scoped actions, the temporary verification container, and replacement/removal of the obsolete Atlas server image/container after acceptance. No migration, Qdrant mutation, provider call, broad cleanup or Git mutation was included.
- Reconfirmed `phase-03/plan-01`, HEAD `e332b2fc97370e038c88928177d1505faf2f8071`, empty staged index and existing user edits. Root/server instructions, RAG skill, current PHASE/PLAN and latest CONTEXT/MANUAL were inspected; inherited Phase 2 evidence remains historical. The earlier planning Docker outage had cleared: actual engine version was 29.9.3.
- Added `server/tests/folder_scope_postgres.py`: an explicit CLI acceptance harness outside `test_*.py` discovery. It requires execution/cleanup flags, fresh run directory, existing private baselines, expected target database, PostgreSQL 18, revision `0002_drive`, canonical table inventory, composite ownership FK and owner/location index before fixture writes. No production application source changed during Stage 02.
- The harness invokes the actual resolver through `Database` and a real `sessionmaker[Session]`, replacing only the prepared-runtime accessor. It does not initialize the application lifespan, storage, Docling, BGE-M3 or Gemini. Existing `ReadSession` instrumentation rejects flush/commit and observes closure and emitted statements.

### Image, package and resource identity

- Private run directory: `%TEMP%/atlas-stage02-db9e9d14dfe44b148f1c411de9372ba8`. It contains full Docker inspections, cache inventories, database/global-role dumps, exact ledger, logs, app hashes, result JSON and temporary coordination scripts. These contain private configuration/data and are intentionally outside Git; only sanitized evidence is recorded here.
- Initial inventory: four containers, four image records, five volumes, five networks and 68 builder-cache records. All containers were stopped. Atlas server, PostgreSQL and Qdrant plus unrelated `lightning-mongodb-1` were preserved according to the approved replacement boundary.
- Retained server image: `sha256:5c42bb33604eb9d9f535b3eb34313965927b7b99f272009c52a766591f1906d7`. Its packaged requirements matched host SHA-256 `6d4fdc1ac91a707e222222205b8f9fe3cd3413817f644bc9c72a1f7517642e2d`; model/config schema matched `7f4cb78c51b4dc360b621efb15a932749ce30a7c9f7813e77fbd26d23ecec235`. Dockerfile, dependency, schema, migration and Compose inputs were unchanged from HEAD.
- Attempted normal build with `--network=none --pull=false --progress=plain` and the existing PORT build argument. Docker resolved the mutable `python:3.12-slim` tag to a newer base and downloaded its small base layers despite `--pull=false`; network isolation applies to RUN steps, not base resolution. The build missed at apt, was terminated at its first uncached output, and never reached pip or model downloads. No full normal-Dockerfile build pass is claimed.
- Initial temporary fallback incorrectly used `FROM sha256:<image-id>`, interpreted as a repository reference; it failed. Corrected to the retained local repository digest `FROM atlas-server@sha256:5c42bb33604eb9d9f535b3eb34313965927b7b99f272009c52a766591f1906d7`, followed only by `COPY app /server/app`. This build passed, reusing retained dependencies/models and unpacking existing large local layers; no model download or dependency installation ran. Repository Dockerfile/Compose were not edited.
- Final image: `atlas-server:latest`, immutable ID `sha256:1733544d990da688102ab45da7fdbd56648a52c05981d87cb164fc5d57c9885e`. All 84 packaged application files and their complete inventory matched checkout SHA-256 values. This verifies the retained-environment/source-copy fallback, not a fresh dependency/model build.
- Verification helper `729064b5a42f59ae14c091a7c3b4d06d165bb9aaf704cc1d0b5fb7ed2ec398b6` used that immutable image, existing Atlas network, private env file, read-only host tests and a writable run-owned evidence mount. No application mount, published port or persistent datastore volume was added. Tests are mounted fixtures; application code/dependencies are packaged image contents.

### Actual checks and PostgreSQL evidence

| Executed check                                                                                                                                                  | Actual result                                                                      |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| Packaged `python -m unittest -q tests.test_19_current tests.test_21_folders tests.test_23_files tests.test_24_rag tests.test_26_api tests.test_27_folder_scope` | PASS: 77 tests, 9.599 s                                                            |
| Packaged `python -m unittest -q tests.test_27_folder_scope`                                                                                                     | PASS: 16 tests, 0.341 s                                                            |
| Packaged `python -m tests.folder_scope_postgres --run /evidence --execute --cleanup-ledger`                                                                     | PASS: 17 real resolver calls, plus separately labelled injected SQLAlchemy failure |
| Cached Pyright with explicit Pylance typeshed and server interpreter, `tests/folder_scope_postgres.py`                                                          | PASS: 0 errors, 0 warnings, 0 informations                                         |
| Full packaged app inventory/hash comparison                                                                                                                     | PASS: 84 files                                                                     |
| Complete logical database dump and global-role dump comparison                                                                                                  | PASS: exact normalized pre/post equality                                           |
| Docker resource and original cache-ID comparison                                                                                                                | PASS within explicit approved replacement/restoration differences below            |

- Started only captured PostgreSQL container `13d42b7c02d111fb9983c8a20cc181f631eda26b797eb7a36870105eb6383e5d`; retained image, volume and configuration were checked before startup. It became healthy. Qdrant and old server remained stopped throughout acceptance.
- Before fixture writes, captured full `pg_dump` (all schemas, canonical rows, constraints, indexes, sequence state and object ACLs) and `pg_dumpall --globals-only` (global roles/grants/configuration). Dumps remain private. Removed only randomized `\restrict`/`\unrestrict` nonce lines for literal comparison. This is logical state preservation, not physical WAL/statistics/transaction-counter equality.
- Pre-created immutable ledger: two synthetic owners, eight folders and 114 distinct files. UUIDs were checked for absence before insertion. Existing canonical composite FKs stayed enabled; no schema creation, constraint disable, reset or migration ran. No intentionally invalid cross-owner insertion was needed: the independent file-owner predicate already has isolated adversarial and compiled-SQL coverage from Stage 01.
- Real PostgreSQL checks proved exact direct-ready UUID/name membership for both owners, duplicate-name identities, root/sibling/child/grandchild/non-ready exclusions, identical missing/foreign errors, and empty/non-ready-only scopes. Small limit minus/at/plus cases and 99/100/101 eligible-file cases passed; excess ineligible rows do not count and overflow returns no partial scope. The 100 candidate remains provisional, with no production default.
- Independently committed rename, processing-to-ready, ready-to-deleting and exact synthetic removal were observed by fresh resolutions. The earlier frozen/detached UUID/name scope remained unchanged. Read instrumentation checked one folder-anchored bounded SELECT per resolution, no row lock, session exit and no flush/commit/storage access. Injected SQLAlchemy failure separately proved sanitized `PostgresOperationError` and session closure; no shared-service outage was simulated.
- Existing packaged regressions preserve folder CRUD/all-status listing, auth, File Ask owner/ready gates, exact-file retrieval, fallback/SSE, file lifecycle and the exact 18-operation public API. Their SQL/Qdrant/provider fixtures remain isolated and deterministic; this is not persistent Qdrant or live Gemini/HTTP acceptance.

### Exact cleanup and restoration

- Harness cleanup deleted only ledgered file UUIDs with owner guards, then exact folders in reverse dependency order, then the two exact users. It committed and asserted all ledger IDs absent. The already-authorized lifecycle removal targeted one of these same files. No prefix/broad deletion, collection operation or public folder-deletion capability was introduced.
- Database normalized before/after SHA-256: `c18b7cfd14aea89142dd9cc5925335d06d30e4ca5fdd8c4cb8ea031d3085356f`. Global-role normalized before/after SHA-256: `d860e181ac6faa6c76a42c34bb46e8a2077ba45ea943677c1cf5940d31b345b2`. Both literal comparisons passed after exact cleanup.
- Removed only the captured helper after stopping it; stopped PostgreSQL cleanly to restore its initial state. A first temporary finish-script invocation failed before any lifecycle action because its imported coordinator lacked a main guard; corrected both temporary guards, then restoration passed.
- Tagged the accepted image `atlas-server:latest`; executed `docker compose --env-file server/.env -f compose.yml up --no-start --no-deps --no-build --pull never server`. Compose replaced only old server container `523afb62ae5bc2cf5a73ec7ad201f6c1ba713be4593d7a79df4003ba4529fd16` with `3703543d3df6dbde8086f91fca2ef34988691016fbce5dce42ef6405a19e11ee`. The replacement is `created`, not running; no server lifespan or dependency startup followed.
- Removed the temporary server tag and exact obsolete server image ID without force or volume deletion. Final inventory is four containers/four images, including exactly one Atlas server image record and one Atlas server container. PostgreSQL/Qdrant images and containers were not rebuilt/recreated; MongoDB is unchanged.
- All five volumes and five networks compared exactly. Qdrant and MongoDB container inspections compared exactly; retained non-server images compared exactly. PostgreSQL configuration/identity/mounts matched exactly, with only expected start/finish timestamps and health history differing after its restored stopped state.
- First literal replacement-server environment-list comparison failed because Compose reordered the same values. Comparison as key/value maps passed. Recorded all other replacement differences explicitly: new hostname and Compose image/replace/version/dependency labels; DNS default arrays changed `[]` to `null`, and OOM-kill-disable default changed `null` to `false`. These are equivalent runtime defaults, not literal byte equality; all other HostConfig/Config fields, mounts and environment values matched.
- Cache comparison: 68 → 84 records, zero original IDs missing, 16 added. No prune occurred. The historical Phase 2 failed cache comparison/accepted exception was not reused. New-base resolution added cache content but left no extra final image record.

### Acceptance and handoff

- A01–A11: Stage 01 evidence and mandatory review STOP retained; Stage 02 ran only after new explicit approval. A12: matching-image, real PostgreSQL two-owner membership, bounds and committed-state checks passed. A13: exact approved ledger cleanup, logical dumps and complete relevant Docker/resource/cache comparisons passed with the specified replacement metadata differences. A14: actual evidence/reproducibility and narrow current-state updates recorded.
- **Amendment 01: `VERIFIED`; PLAN_01 and PHASE_03: `BUILDING`.** The planning-owned Amendment prompt/checklist remains unchanged; this CONTEXT records execution status.
- Interface remains `resolve(owner_id: UUID, folder_id: UUID, *, max_files: int) -> AuthorizedFileScope`, immutable `FileSource` entries plus `frozenset` membership, privacy-safe `FolderNotFoundError`, explicit 409 `FOLDER_SCOPE_LIMIT_EXCEEDED`, and sanitized PostgreSQL failures. No production ceiling was chosen.
- Current-state edits are limited to root/server/RAG summaries, current PHASE/PLAN, CONTEXT/MANUAL and the explicit acceptance harness. Existing implementation/user edits and historical Phase 2 records are preserved.
- Not run or claimed: migrations, full model-ingestion runner, public Folder Ask, multi-file Qdrant filtering, new citation DTO, provider/browser/real HTTP acceptance, SSE deletion races or complete PLAN/PHASE closure. No Git staging, commit, push or branch operation.
- Final repository checks PASS: eight Stage 02 edited/new files use strict UTF-8/LF, final newline and no BOM/NUL/trailing whitespace; new harness AST parses and is excluded from default unittest discovery. All 84 current app hashes still match the accepted image; inherited folder functions remain AST-identical to HEAD; all 19 PHASE/21 PLAN acceptance IDs remain. `git -c core.safecrlf=false diff --check` PASS. Branch/HEAD unchanged and staged index empty. The final evidence-only append does not alter application/test behavior.

## Amendment 02 — 2026-11-25 — Stage 01

### Authorization, checkout and filename changes

- User approved the implementation plan and the filenames `01_FOLDER_SCOPE_RESOLUTION.md` / `02_MULTI_FILE_RETRIEVAL_EVALUATION.md`, then explicitly authorized Stage 01. Stage 02 is not authorized for this amendment. The prior amendment's approval and stopped deployment are historical, not authority for new resource actions.
- Branch `phase-03/plan-01`, HEAD `e332b2fc97370e038c88928177d1505faf2f8071`; staged index empty. Preserved pre-existing root/server/client/RAG instruction edits, `.gitignore`, folder/error implementation, scope schema, resolver tests/harness and all PHASE_03 artifacts. Read root/server/RAG, current PHASE/PLAN, historical Phase 2 closure, current evidence/manual and the amendment before implementation. No prerequisite conflict or new architecture decision was required.
- Renamed `01_CANONICAL_FOLDER_SCOPE_RESOLUTION.md` to `01_FOLDER_SCOPE_RESOLUTION.md` and `02_AUTHORIZED_MULTI_FILE_RETRIEVAL_EVALUATION.md` to `02_MULTI_FILE_RETRIEVAL_EVALUATION.md`. Updated Amendment 02's active Amendment 01 link. Historical filename mentions above retain their original text; Amendment 01 contents are unchanged. Both artifacts were already untracked; no Git rename/staging operation occurred.
- Installed qdrant-client is 1.20.0; inspected MatchAny exact string-list membership and query_points before implementation. No dependency upgrade/index/schema change was necessary. Deployed server capability/version is not freshly inspected in this stage.

### Implementation and boundaries

- `server/app/pipeline/retrieval.py` adds `retrieve_scoped(question: str, scope: AuthorizedFileScope, top_k: int) -> list[RetrievedChunk]`. It validates the existing immutable carrier, tuple/FileSource entries and actual UUID objects; rejects coercible non-integer/bool scoped limits; reuses QueryRequest trimming/range validation before storage access, including for empty scopes. Valid empty scope returns `[]` without runtime/model/Qdrant work.
- Shared private `_embed` / `_results` retain prepared Storage/provider/client ownership, ingestion's inference lock, dense-vector safety and complete candidate validation. A nonempty request embeds once and queries once. Every candidate must validate through existing RetrievedChunk and match the full captured UUID set; a bad candidate rejects the operation, including an otherwise valid prefix. Raw rank/scores, original chunk indexes, both text forms and nullable provenance remain intact.
- `server/app/db/qdrant.py` adds `query_scoped` taking AuthorizedFileScope, using one `file_id` MatchAny with the complete sorted/deduplicated UUID-string set, global limit, payloads enabled and vectors omitted. Single-file MatchValue query, deletion and collection setup remain unchanged. Connection/transport versus collection/query failures preserve existing sanitized categories; no questions, source text, exception bodies or full allowed sets are added to logs.
- `retrieve(question, file_id, top_k=5)` keeps its signature, QueryRequest behavior, exact-file query, messages and diagnostics. Shared helpers remove duplicate embedding/result-validation mechanics; File Ask routers, generation/SSE and current five-field citations were not edited. No new endpoint, production limit/default, PostgreSQL recheck, schema, index, ingestion/delete behavior, dependency, client, infrastructure or Project implementation was added.
- Request-start permissions remain snapshots: the isolated SQLite lifecycle test commits ready-to-deleting plus rename, verifies fresh resolution excludes the source, verifies the captured UUID/name scope can still retrieve remaining vectors with no resolver read, then verifies exact vector cleanup produces `[]` and canonical removal is excluded from fresh scopes. This is local evidence, not real PostgreSQL/concurrent SSE acceptance.

### Evaluation preparation and actual local results

- Added `tests/test_28_scoped_retrieval.py` (11 tests), `tests/test_29_retrieval_evaluation.py` (7 tests), explicit non-discovered CLI/support module `tests/scoped_retrieval_evaluation.py`, and `tests/fixtures/scoped_retrieval_v1.json`.
- `aster-v1` fixes 12 synthetic files / 36 chunks, 10 allowed files, 10 fact questions, 10 paraphrases, 6 cross-file questions and 4 unsupported questions before semantic evaluation. Labels use `(file_id, chunk_index)`. Excluded legacy/other-owner documents are distractors; unsupported Birch content exists outside the allowed set. Stable point UUIDs derive from source UUID plus original index.
- Corpus SHA-256 `9d84f82d2a463a6bf93c384954567e614637fa59b09e7762d6ca56aa16b8355f`; configuration SHA-256 `af8d0c1f5b109fffcd8cac460857aa5a40331e693a9f9e256487426ec666db61`. Reports include versions, scope/corpus/config identity, per-question rank/raw scores, evidence recall, hit rate, required-evidence file coverage, complete-evidence success, elapsed time and context proxies. Failed queries remain in positive denominators with zero recall; unsupported questions have no positive-recall denominator and prove no answer-generation behavior.
- Capacity preparation enumerates 16 configurations: 10/50/100/250 files × 2/20 chunks per file × 0/1000 excluded points, each at k=5/8/12. Controlled point generation is separate from writes. `measure_capacity` requires an explicitly prepared exact-inventory collection, precomputes one question vector, records embedding time separately, defaults to 2 warmups / 30 measured Qdrant-only samples per k, and records raw timings/p50/p95, full filter bytes/cardinality, exact total/eligible point counts and separate end-to-end/context measurements. No persistent collection is created by the CLI or measurement function.

| Actual local command/check                                                                                                                                                                                                                       | Result                                                              |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------- |
| Existing retrieval + current-user/folder/file/File Ask/API/resolver suites after shared-helper extraction                                                                                                                                        | PASS: 90 tests, 10.488 s                                            |
| `python -m unittest -q tests.test_28_scoped_retrieval`                                                                                                                                                                                           | PASS: 11 tests, 0.098 s                                             |
| `python -m unittest -q tests.test_28_scoped_retrieval tests.test_29_retrieval_evaluation`                                                                                                                                                        | PASS: 18 tests, 0.628 s                                             |
| `python -m unittest -q tests.test_07_retrieval tests.test_19_current tests.test_21_folders tests.test_23_files tests.test_24_rag tests.test_26_api tests.test_27_folder_scope tests.test_28_scoped_retrieval tests.test_29_retrieval_evaluation` | PASS: 108 tests, 10.616 s, exit 0                                   |
| Cached Pyright with explicit Pylance typeshed and server interpreter, all five changed Python modules                                                                                                                                            | PASS: 0 errors, 0 warnings, 0 informations, exit 0                  |
| `python -m tests.scoped_retrieval_evaluation --deterministic --output <fresh temporary report>`                                                                                                                                                  | PASS: 90 controlled retrievals, zero failures; isolated memory only |

- Host interpreter Python 3.14.7 on Windows; cached Pyright 1.1.414, qdrant-client 1.20.0. Commands use the existing server venv with `PYTHONDONTWRITEBYTECODE=1`, Hugging Face/Transformers offline settings; no installation/download occurred. Existing Starlette/httpx test-client deprecation warning remains; no dependency change was made in response.
- Initial Pyright found two diagnostics on a test's optional percentile return passed to assertAlmostEqual. Added explicit non-None narrowing and reran all changed targets successfully. A documentation patch initially failed its context match and was corrected before application; no runtime failure was hidden.
- Synthetic ranking tests cover global 1/5/8/12/20 limits, one/multiple/100 allowed UUIDs, duplicate-ID deduplication, stronger excluded foreign/descendant/sibling/root/orphan competitors, full filter/metadata/raw score/order parity, read-only vectors, valid empty and zero hits, malformed vectors/payloads/nonfinite scores, connection/query errors, shared lock and safe logs. These category labels in vector fixtures are not a replacement for real canonical authorization evidence; the resolver tests and local lifecycle test provide isolated SQL evidence.
- Metric tests independently hand-check 2/3 chunk recall versus complete file coverage, complete-evidence failure, unsupported/failure denominator behavior, percentiles and fixed corpus labels. A tiny 2-file × 3-chunk / 4-excluded capacity smoke case verifies query/embedding timing separation (3 measured + 1 warmup per k), inventory checks and precomputed query counts. The candidate capacity matrix itself was NOT benchmarked.
- Label-derived oracle-vector results at k=5/8/12: recall, hit rate, cross-file coverage and complete-evidence success all 1.0 for 26 positive questions; four unsupported questions excluded from these denominators; zero failures. Mean word-count context proxies: 42.97 / 65.10 / 98.47. These expected perfect scores exercise pipeline/metrics only: they are NOT semantic BGE-M3 relevance, a latency baseline, a no-answer/answer/citation result, or evidence for choosing k=5. Stored token_count uses an explicitly labeled word-count proxy, neither real BGE-M3 nor Gemini tokens.
- Machine-local logs/reports: `%TEMP%/atlas-am02-regression-stage01.log`, `atlas-am02-focused.log`, `atlas-am02-evaluation-stage01.log`, `atlas-am02-controlled-stage01.json`; hash-only preflight inventory is `atlas-am02-stage01-baseline.json`. These are evidence artifacts, not repository/runtime dependencies.

### Acceptance, review STOP and outstanding work

- A01–A15: Stage 01 implementation/local contributions have evidence above; no claim is made that isolated tests satisfy their later real-store portions. A16: mandatory Stage 01 review STOP is preserved. A17–A20: NOT RUN; require fresh specific Stage 02 approval. A21: actual local evidence/manual and narrow current-state summaries updated, preserving earlier chronology and acceptance contracts.
- **Amendment 02 / PLAN_01 / PHASE_03: `BUILDING`. Amendment 01 remains `VERIFIED`.** The planning-owned Amendment prompt retains its original proposal/checklist; execution status belongs here.
- Outstanding: user code review; a separately approved source-matched packaged strategy; real two-owner PostgreSQL → persistent-Qdrant retrieval/lifecycle acceptance; cached BGE-M3 semantic k comparison; actual 10/50/100/250 capacity measurements; exact fresh fixture/resource ledger, cleanup and complete datastore/Docker/cache preservation evidence. No final k, eligible-file ceiling or generation prompt-token budget is selected.
- Stage 02 preparation recommends inspecting the then-current retained image/dependency/model parity and reusing cached dependencies/models through an approved matching-source package strategy. No image was rebuilt or container started/replaced in Stage 01; the existing server image therefore does not include this amendment's new source. PostgreSQL/Qdrant images do not need a source-code rebuild for this change, subject to the later inventory/compatibility check.
- No Docker/Compose, retained datastore connection or mutation, real model inference, migration, live HTTP/browser/Gemini, Git staging/commit/push or branch operation ran for Amendment 02 Stage 01. SQLite and in-memory Qdrant writes above were disposable isolated test fixtures only. No prior preservation exception was reused.

- Final read-only checks: default fixture-validation CLI PASS (exit 0, no datastore); all five Python files AST-parse; 15 changed/renamed logical files pass strict UTF-8/no BOM/NUL/final-newline/trailing-whitespace/secret-pattern and local Markdown-link checks. Fourteen content-edited/new files use LF. The initial all-files LF assertion failed on rename-only Amendment 01's inherited CRLF; preserved its byte-identical historical content and recorded this narrow qualification instead of reformatting it. No source behavior changed during newline normalization of the two edited application modules.
- Hash-only preflight inventory confirms only the two intended app modules changed; all other inventoried app/client source, migrations, dependencies, Compose/Dockerfile, existing client AGENTS and `.gitignore` remain unchanged from Stage 01 start. Amendment 01 rename matches its original hash; reversing Amendment 02's one active-link edit restores its original hash. All inherited Qdrant functions are AST-identical to HEAD. All 19 PHASE / 21 PLAN acceptance IDs and changed-document local links remain present/valid. `git -c core.safecrlf=false diff --check` PASS, exit 0; branch/HEAD unchanged and staged index empty. Documentation-only final append does not change the tested source.

## Amendment 02 — 2026-11-25 — Stage 02

### Approval, fresh baseline and packaging

- User reviewed Stage 01, approved Stage 02, confirmed only the server image would be rebuilt with available cache, approved the detailed Stage 02 plan, then instructed: `Perfect, implement Stage 02`. This authorized retained-service lifecycle, source-copy packaging, temporary helpers/benchmark collection, synthetic fixture writes and exact cleanup, stopped server replacement and exact obsolete-image retirement. No migration, paid provider, browser or Git mutation was authorized or performed.
- Re-read applicable root/server/RAG instructions, current PHASE/PLAN, current CONTEXT/MANUAL and Amendment 02. Branch remained `phase-03/plan-01`, HEAD `e332b2fc97370e038c88928177d1505faf2f8071`, index empty; preserved all inherited worktree/untracked changes. No production app source changed during Stage 02.
- Fresh Docker baseline: context `desktop-linux`, Engine 29.9.3; four containers/images, five volumes/networks, 84 build-cache records. Atlas server/PostgreSQL/Qdrant were stopped. Unrelated MongoDB was now running with a new container ID `39d9c19e6434d198aeafad3bcce1934cb262c0caa34cf6fa3d5ac3c5d30827fd`; preserved its live PID/configuration throughout. The initial guard incorrectly required every unrelated container to be stopped and failed before mutation; narrowed it to Atlas services and captured a fresh baseline.
- Retained server `sha256:1733544d990da688102ab45da7fdbd56648a52c05981d87cb164fc5d57c9885e` had matching requirements, constants, embedding adapter, chunking source and Alembic configuration plus cached BGE-M3 weights/tokenizer. A temporary network-disabled probe was removed exactly after inspection. No installs or model downloads ran.
- Built only the server from its inspected local `atlas-server@sha256:1733544d990da688102ab45da7fdbd56648a52c05981d87cb164fc5d57c9885e` with an external two-line Dockerfile (`FROM` local digest; `COPY app /server/app`), `docker build --network=none --pull=false --progress=plain`. Result: `sha256:27baf030759b5e88699997d073231d56293382c2dfd185fd6424144e0f2a75da`. This is a **cached source-copy build, not a clean dependency/model build**. Normal Dockerfile, Compose, dependencies and database images were unchanged.
- Candidate helper used the existing Atlas network, no published ports, tests mounted read-only, private evidence mounted read/write, no application-source or persistent-volume mount, offline Hugging Face/Transformers settings. All 84 packaged app-file hashes matched the checkout; the replacement container's archived files matched again at closure.
- Runtime: Linux/WSL2, Python 3.12.16; PostgreSQL 18.6, revision `0002_drive`; Qdrant 1.20.2 commit `23065a0bf6857c3e5da45f6c8939cc746cc0580e`, qdrant-client 1.20.0, SQLAlchemy 2.1.9, psycopg 3.3.9, FlagEmbedding 1.4.2, torch 2.14.1+cpu, transformers 5.23.0, Docling 2.150.1, Pydantic 2.14.3. BGE-M3 remained dense-only, 1024 dimensions, fp16 false, cosine; CPU inference used two threads. Docker reported 7.611 GiB available memory; unrelated MongoDB remained active, so timings are observations on this shared machine.

### Acceptance harness and actual retrieval evidence

- Added explicit `server/tests/scoped_retrieval_persistent.py`, outside normal unittest discovery, with required `--run`, `--execute`, `--cleanup-ledger`; ownership-checked exact UUID ledger, fresh-run guards, full Qdrant inventories, real resolver/retrieval/lifecycle, semantic/capacity measurement and exact cleanup/recovery. It does not add an endpoint, production collection/index or alternative authorization path.
- `measure_capacity` now accepts an optional genuine resolver scope and rejects a mismatched UUID set before embedding. The persistent coordinator passes the actual PostgreSQL result with an explicit experimental `max_files=250`; existing isolated callers remain compatible. Extended the existing evaluation test to verify supplied-scope use and mismatch rejection without provider work. No production ceiling/default changed.
- Preledger: two synthetic owners, nine folders, 273 canonical file UUIDs, 50 production-collection point IDs (14 controlled + 36 semantic), 6,000 possible temporary capacity point IDs; all canonical/production IDs and the unique benchmark collection were absent before writes. Fixtures used synthetic invalid-domain accounts; no real credentials or original file bytes were introduced.
- Real PostgreSQL resolves direct ready sources before retrieval: root, child/deep descendant, sibling, processing/deleting, foreign and orphan points are excluded; foreign/missing resources retain identical errors; two owners resolve their own files only; empty/nonready folders bypass runtime/model/Qdrant.
- Real Qdrant controlled geometry deliberately gives excluded competitors score 1.0 above the six allowed chunks. One embedding and one complete MatchAny query per nonempty operation at k=1/5/8/12/20 return the expected global sequence/raw scores, min(k,6) results, duplicate original indexes across UUIDs and both source text forms/nullable provenance. Recorded full filter arguments, global limit and payload/vector flags prove pre-ranking filtering.
- Real malformed stored payload and a real missing collection cause errors. A deliberately injected unfiltered transport response fails membership validation; an injected connection fault preserves the sanitized connection category. These injected observations are explicitly distinct from actual service outages. Packaged deterministic tests cover the remaining vector/payload/integrity/error permutations; no partial trusted result or false fallback is accepted.
- Independent writer commits rename/ready-to-deleting/delete. Fresh resolution excludes removed/nonready sources; captured UUID/name scope still searches remaining points without PostgreSQL reauthorization. Exact point cleanup progressively reduces and then empties the old scope. No deletion-pipeline rewrite, long-held lock or active SSE claim.

### Cached BGE-M3 semantic comparison

- Unchanged `aster-v1`: 12 files/36 chunks, ten eligible files, 30 fixed questions (26 positive, including six cross-file; four unsupported). Corpus SHA-256 `9d84f82d2a463a6bf93c384954567e614637fa59b09e7762d6ca56aa16b8355f`; configuration SHA-256 `af8d0c1f5b109fffcd8cac460857aa5a40331e693a9f9e256487426ec666db61`. All three k values use the same canonical scope, labels, indexed vectors and query settings.
- Actual cached BGE-M3 loaded in 4.324 s; embedding the 36 source chunks took 6.998 s. Counts use the existing Docling `HuggingFaceTokenizer.count_tokens` for BGE-M3, not word proxies or Gemini tokens. One explicit model warmup preceded serial k=5/8/12 runs; each request still embeds once through Storage's shared lock. Raw rank/score/query timings are retained privately.

| k   | Recall@k | Hit rate | Complete evidence, 26 positives | Cross-file evidence coverage | Cross-file complete, six questions | Mean stored BGE tokens | Embedding p50/p95 ms | Qdrant p50/p95 ms | End-to-end p50/p95 ms |
| --- | -------- | -------- | ------------------------------- | ---------------------------- | ---------------------------------- | ---------------------- | -------------------- | ----------------- | --------------------- |
| 5   | 0.98718  | 1.000    | 25/26                           | 0.94444                      | 5/6                                | 73.83                  | 234.28 / 264.04      | 2.712 / 3.476     | 237.53 / 267.30       |
| 8   | 0.98718  | 1.000    | 25/26                           | 0.94444                      | 5/6                                | 116.33                 | 206.57 / 228.40      | 2.507 / 2.734     | 209.59 / 231.30       |
| 12  | 1.00000  | 1.000    | 26/26                           | 1.00000                      | 6/6                                | 177.37                 | 210.49 / 241.95      | 2.571 / 2.830     | 213.57 / 245.14       |

- Zero retrieval failures across 90 semantic queries. Unsupported questions remain outside positive-recall/coverage denominators; hits for them prove no answer/fallback behavior. Scores are raw cosine similarities, not confidence. Mean context includes all 30 queries; assembled prompts, Gemini tokens, answer correctness and citation attribution were not measured.
- `cross-6` needs three files; its third evidence chunk (file ending `...000004`, original index 0) ranks 12th, score 0.5511637. k=5/8 each retrieve 2/3 labeled chunks; k=12 retrieves all. **Recommendation:** consider fixed global k=12, the smallest tested candidate achieving complete labeled evidence on this corpus, rather than assuming provisional k=8. It costs about 52% more stored BGE context than k=8. This is a small synthetic corpus, not a universal quality guarantee; serial warmup/order effects mean lower observed latency at larger k does not establish that larger k is faster.
- Final k, file ceiling, latency and assembled provider-context budget remain **PROVISIONAL / awaiting user decision**. No score threshold, quota, reranker, index or production setting was changed. Capacity at 250 does not establish a production ceiling; the ~12,000 prompt-token proposal is not validated by these short source chunks.

### Persistent capacity matrix

- One explicitly approved run-owned collection `atlas_am02_capacity_ed7ba4f6`, then exact deletion. Its full configuration matched the retained production collection at creation: 1024 cosine, one shard/replica, HNSW m=16/ef_construct=100/full_scan_threshold=10000, optimizer indexing_threshold=10000, WAL 32 MiB, no payload indexes. Raw configs retained; no production configuration/index mutation occurred.
- Controlled geometry, not semantic embeddings: 10/50/100/250 actual PostgreSQL-resolved files × 2/20 chunks × 0/1000 higher-scoring excluded points; k=5/8/12. Each case/k has two warmups and 30 measured filtered queries with a precomputed vector: **1,440 Qdrant-only samples**, plus separate embedding/end-to-end observations. Each case also has two resolver warmups and 30 timed complete-scope resolutions (480 samples). Raw samples, p50/p95, filter bytes/cardinality, total/eligible counts and context proxies are preserved.

| Files | Chunks/file | Excluded points | Total points | Resolver p95 ms | Qdrant p95 ms, k=5 / 8 / 12 |
| ----- | ----------- | --------------- | ------------ | --------------- | --------------------------- |
| 10    | 2           | 0               | 20           | 1.239           | 1.800 / 1.850 / 1.965       |
| 10    | 2           | 1000            | 1020         | 1.689           | 2.466 / 2.340 / 2.361       |
| 10    | 20          | 0               | 200          | 1.202           | 2.243 / 2.080 / 2.177       |
| 10    | 20          | 1000            | 1200         | 1.090           | 2.236 / 2.294 / 2.292       |
| 50    | 2           | 0               | 100          | 1.183           | 1.946 / 1.916 / 2.128       |
| 50    | 2           | 1000            | 1100         | 1.120           | 2.101 / 2.401 / 2.601       |
| 50    | 20          | 0               | 1000         | 1.112           | 2.263 / 2.178 / 2.318       |
| 50    | 20          | 1000            | 2000         | 1.770           | 2.702 / 2.696 / 2.803       |
| 100   | 2           | 0               | 200          | 1.167           | 1.899 / 2.007 / 2.012       |
| 100   | 2           | 1000            | 1200         | 1.168           | 2.682 / 2.567 / 4.388       |
| 100   | 20          | 0               | 2000         | 1.159           | 2.847 / 3.346 / 3.033       |
| 100   | 20          | 1000            | 3000         | 1.303           | 4.618 / 3.354 / 3.347       |
| 250   | 2           | 0               | 500          | 1.544           | 3.310 / 3.982 / 3.066       |
| 250   | 2           | 1000            | 1500         | 1.523           | 2.618 / 2.743 / 2.722       |
| 250   | 20          | 0               | 5000         | 2.263           | 4.029 / 3.868 / 3.948       |
| 250   | 20          | 1000            | 6000         | 2.153           | 4.473 / 4.703 / 4.469       |

- Filter serialization bytes: 436 / 1,996 / 3,946 / 9,796 for 10/50/100/250 UUIDs; no truncation. Qdrant p50 ranges respectively 1.521–2.007 / 1.725–2.467 / 1.674–3.303 / 2.371–4.159 ms; maximum measured per-case p95 4.703 ms. All eligible/global-count/membership assertions passed.
- Capacity embedding/end-to-end use a controlled provider; token_count is a fixed synthetic value of four per chunk, not a tokenizer measurement. The initial report called this a word-count proxy inaccurately; final harness metadata corrects that label without changing measured values. Actual BGE embedding latency/token counts come from the separate semantic run above. Single-client, warmed, fresh collections up to 6,000 total points do not establish concurrent/large-index production performance, real-document chunk density, a service latency SLO or Gemini context costs.

### Failures, exact cleanup and preservation

- First persistent execution completed correctness, semantic and all capacity measurements, then exited 1 with `DetachedInstanceError`: cleanup read IDs from ORM objects expired by an earlier commit. Production fixture points and the temporary capacity collection had already been removed; PostgreSQL fixture rows remained. This was a harness cleanup failure, not an accepted preservation exception.
- Corrected cleanup to consume immutable UUIDs from the prewritten ownership-checked ledger, not detached objects. Added guarded `--recover-cleanup`; it rechecks target/run/collection identity, removes only exact ledger IDs in dependency order and compares the original full Qdrant inventory. Recovery exited 0. The ordinary harness's finally block now uses the same cleanup. Full correctness/quality/capacity experiments were not rerun unnecessarily after this cleanup-only correction.
- Initial static typing found three invariant list-argument diagnostics in PointIdsList construction; corrected before persistent execution. Final Pyright on all changed harness/test targets passed. A metadata-only final adjustment reports the real Qdrant version in persistent identity instead of the reused offline CLI placeholder; the observed run's top-level Qdrant result already recorded 1.20.2. Final recovery console wording distinguishes cleanup from a full rerun.
- The coordinator's initial recovery reused the original module-log filename and replaced that log; detailed structured correctness/semantic/capacity reports survived. The initial exit/category and cleanup gap were observed and recorded here; subsequent command logs now use unique timestamped names. No original benchmark report/ledger/baseline was overwritten or fabricated.
- Fresh full PostgreSQL database/global-role dumps matched byte-for-byte after removing only random pg_dump `restrict`/`unrestrict` nonces. Database SHA-256 `c18b7cfd14aea89142dd9cc5925335d06d30e4ca5fdd8c4cb8ea031d3085356f`; roles `d860e181ac6faa6c76a42c34bb46e8a2077ba45ea943677c1cf5940d31b345b2`. Includes schema/catalog/logical rows/ACLs, not just fixture counts. All exact owner/folder/file IDs absent after cleanup.
- Full Qdrant comparison passed: all original collections, aliases, vector parameters, collection/HNSW/optimizer/WAL configuration, payload indexes and complete payload/vector point inventories. Original `atlas-chunks` had zero points; remained the same empty collection after exact cleanup. Canonical inventory SHA-256 `d0cd6343b4d6377abbcd3143ba338fdc519ba2b967cb427ad77760b6fcaffa95`. Volatile service/segment/optimizer execution status is not durable data; it is excluded from this explicitly durable inventory.
- Pre-promotion comparison guards initially failed on expected active Atlas network membership/IP allocation, local-digest image reference attribution and published-port runtime metadata. Each difference was inspected; comparison was narrowed to exact expected helper/database endpoints, unchanged configured bindings and the old server image's added local repository attribution. No fixture/data mismatch was waived. Final stopped network inventories matched exactly.
- After datastore/cache gates passed, promoted candidate to `atlas-server:latest`; Compose `up --no-start --no-deps --no-build --pull never server` replaced only the stopped server. Final container `9ad5e05a4500c7a63a4cd184edb69b60cca4c8c205d093e9c5dee83ed19e6860`, state `created` (stopped). Removed only the run helpers/candidate tag and exact obsolete server image without force/prune. PostgreSQL/Qdrant original container/image/volume identities retained; both restored stopped. No MongoDB lifecycle action.
- Final Docker comparison PASS: four images/containers, five byte-identical volume/network inspect records; PostgreSQL/Qdrant differ only in start/finish timestamps and health history; running MongoDB differs only in advancing health logs, with same PID/configuration. Server differences are exact approved image/container paths/timestamps/digest, hostname, image label, unstarted network fields and environment ordering (maps identical); DNS []→null and OOM null→false are explicitly equivalent defaults. No blanket normalization or prior historical exception was reused.
- Builder cache **84 → 85 records; zero original IDs missing**. Database/Mongo image inspections unchanged. Final server archive matches all 84 expected application-file hashes. No unrelated image/container/volume/network removal, reset, cache prune, migration, dependency/model download, Gemini/browser call or Git mutation occurred.

### Executed checks, evidence and acceptance reconciliation

| Command/check                                                | Actual result                                                                                                            |
| ------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------ |
| Cached local-digest source-copy build                        | PASS; only server source layer rebuilt                                                                                   |
| Candidate nine-module packaged unittest suite                | PASS: 108 tests, 4.141 s                                                                                                 |
| Host evaluation suite during coordinator preparation         | PASS: seven tests, 0.298 s                                                                                               |
| Explicit persistent harness                                  | Correctness + 90 semantic + 16 capacity cases completed; exit 1 at detached-object cleanup; exact-ledger recovery exit 0 |
| Full PostgreSQL/global roles and Qdrant durable inventories  | PASS after exact recovery; no accepted data mismatch                                                                     |
| Final offline disposable-helper packaged nine-module suite   | PASS: 108 tests, 5.612 s; includes supplied-scope/mismatch assertions                                                    |
| Final stopped server app archive and Docker/cache comparison | PASS: 84 app hashes, 84 original cache records retained, five volumes/networks unchanged                                 |
| Cached Pyright, changed evaluation/persistent/test modules   | PASS: 0 errors / 0 warnings / 0 informations; final documentation/static closure recorded below                          |

- Private machine-local run directory: `%TEMP%/atlas-am02-stage02-ed7ba4f681e24e8abcae9090389a4e57`. It holds `control.py`, `finish.py`, `verify.py`, external Dockerfile/build log, source/resource/cache snapshots, backups, target/ownership/fixture ledger, raw semantic/capacity/config reports, cleanup/preservation results and final regression log. Contains private environment/database inspections: do not publish its raw contents. Repository harness and MANUAL describe reproduction; temporary orchestration scripts are evidence, not application dependencies.
- A01–A04: branch/instruction/prerequisite inspection, genuine immutable scope, early validation/empty bypass, one prepared locked embedding covered by Stage 01 and fresh packaged/real-store observations.
- A05–A07: full MatchAny before global rank, bounded total k, exact source identity/index/text/provenance/raw score covered by controlled real Qdrant and packaged tests.
- A08–A10: whole-response invalid/out-of-scope failures, sanitized embedding/query/connection categories, committed snapshot/lifecycle and zero-hit behavior covered; injected faults identified separately.
- A11–A14: exact-file/File Ask/SSE/historical citation/18-operation regressions pass; no production API/schema/index/provider/ingestion/client/infrastructure change. Approved temporary benchmark collection is an experimental exception, removed exactly. Local/static/packaged checks have actual evidence.
- A15–A16: fixed labels/configuration preserved; Stage 01 STOP and subsequent user approval recorded chronologically, not retroactively inferred.
- A17–A19: source-matched real two-owner PostgreSQL/Qdrant acceptance, actual BGE-M3 k comparison and full approved capacity matrix passed; measured recommendations remain proposals.
- A20: initial cleanup FAILED, then exact-ledger recovery plus complete fresh datastore/Docker/cache preservation PASS. No data reset or inherited preservation exception accepted. A21: current CONTEXT/MANUAL and narrow maturity summaries updated with failures/qualifications/approvals and outstanding scope.
- **Amendment 02: `VERIFIED`. Amendment 01 remains `VERIFIED`; PLAN_01 / PHASE_03 remain `BUILDING`.** Remaining work: user numeric-policy decision, unified grounding/citations, public Folder Ask, file/folder browser routes and later integrated acceptance. No public answer or full PLAN/PHASE completion is claimed.
- Final closure checks: cached Pyright across all six relevant retrieval/evaluation/test modules returned 0 errors/warnings/informations; six AST parses, seven changed-document local-link/encoding/whitespace/secret-pattern checks and all ten Stage 02 changed files' LF/final-newline checks passed. The 246-file source inventory permits only the two evaluation/test edits plus the new persistent harness; all app/client source, corpus, migrations, dependencies, Compose/Dockerfile and `.gitignore` match Stage 02 preflight. All 19 PHASE / 21 PLAN acceptance IDs remain present. `git -c core.safecrlf=false diff --check` passed; branch/HEAD unchanged and index empty. Final harness edits after recovery clarify metadata/log wording only; no second persistent experiment was claimed or needed.

## Amendment 03 - 2026-11-27 - Stage 01

### Authority, checkout and review boundary

- User explicitly authorized Stage 01 after reviewing the implementation plan and the coordinated client/server citation migration. User also approved shortening the supplied amendment to `AMENDMENTS/03_UNIFIED_CITATIONS_GROUNDING.md`; only its filesystem name changed, not its planning-owned instructions/checklist. It was already untracked. No Git rename/stage/commit/branch operation occurred.
- Actual branch `phase-03/plan-01`, HEAD `8d0496c05122a1b5d15b0ef7fd37bb34fe2127de`; index and tracked worktree initially clean. The untracked supplied Amendment 03 was the sole initial change. The older recorded HEAD is historical, not a reset target. Root/server/client AGENTS, RAG skill, current Amendment/PHASE/PLAN and applicable CONTEXT/MANUAL evidence were inspected. Amendment 01/02 verification is inherited historical evidence, not newly executed acceptance.
- Stage 01 only: isolated SQLite, in-memory Qdrant, deterministic provider/SDK transport fixtures and existing loopback HTTP tests. No Docker command, retained-service inspection/start/stop, real PostgreSQL/Qdrant write, dependency installation, migration, model download or external Gemini request was performed. SDK test logs showing a Google API URL use a mocked HTTP transport; they are not paid/live provider evidence.
- **Amendment 03: BUILDING; PLAN_01 and PHASE_03: BUILDING. Stage 01 ends at the human code-review STOP. Stage 02 is not authorized.**

### Implementation and complete changed-file inventory

- `server/app/pipeline/files.py`: adds `ready_source(owner_id, file_id) -> FileSource`, capturing canonical UUID/name from the same existing owner-scoped SELECT and readiness check. Missing/foreign 404 and nonready 409 remain. The read session exits before retrieval, with no row lock, post-gate filename read or stream-time reauthorization. `ready()` retains its UUID return via this helper; upload/update/delete definitions remain unchanged.
- `server/app/pipeline/generation/sources.py` (new): `bind(AuthorizedFileScope, list[RetrievedChunk]) -> tuple[Source, ...]` validates scope metadata and every result before provider construction. Frozen Source entries pair verbatim contextual text with a frozen Citation. Strict revalidation rejects malformed/bypassed chunk models, out-of-scope UUIDs, absent/blank names, conflicting/duplicate scope metadata and duplicate `(file_id, chunk_index)` identities. Serialization warnings are suppressed during revalidation to avoid leaking malformed input values; invalid inputs still fail safely.
- `server/app/schemas/generation.py`: the sole public frozen Citation now has exactly `index`, `file_id`, `file_name`, `chunk_index`, `page`, `heading`, `section`, `excerpt`. UUID/name come from captured server authorization, chunk provenance from validated retrieval, excerpt from display_text. Nullable/empty text and existing integer page behavior remain; no score/confidence is emitted. The five-field DTO is intentionally superseded.
- `server/app/pipeline/generation/citations.py`: existing bounded parser uses request-local indexes, validates contiguous bound sources, permits mixed files and retains first-reference deduplication, ASCII digits/leading zeros, saturated giant numeric state, arbitrary split markers, unknown/malformed/unfinished failure and finish-only publication.
- `server/app/pipeline/generation/prompt.py`: ranked labels use the same source map, retaining verbatim context, adaptive delimiters and untrusted source/question separation. AskScope restricts server fallback selection to the exact File/Folder sentences. Delimiters do not prove prompt-injection immunity.
- `server/app/pipeline/generation/grounded.py`: consumes bound immutable sources and AskScope, preserves provisional text, exact fallback/no citations, substantive answer/citation requirements, empty-source provider bypass, single consumption and cancellation/provider cleanup. Only successful exhaustion and successful cleanup publish final citations. Adds content-free context/input character and UTF-8 byte diagnostics.
- `server/app/routers/files.py`: owned-ready FileSource dependency, unchanged exact-file retrieve(question, file_id, top_k), binding before Gemini construction, existing endpoint/request defaults/range, no-context bypass and native SSE preparation/error/cleanup lifecycle. No MatchAny substitution for File Ask.
- `client/src/schemas/ask/ask.ts`: requires UUID/file_name/chunk_index with the existing citation runtime schema; no legacy compatibility DTO. `client/src/components/Citations/CitationList.tsx`: escaped canonical filename beside Source N, original Chunk detail, preserved server order/provenance/excerpt whitespace and no invented link.
- `server/tests/test_09_grounded_generation.py`, `server/tests/test_10_ask.py`: migrate parser/prompt/stream fixtures and actual File Ask SSE expectations to bound sources/request indexes/eight fields while preserving existing marker, SDK, lifecycle, disconnect and HTTP tests. Test-only wrappers bind explicit synthetic canonical scopes; there is no production legacy adapter.
- `server/tests/test_24_rag.py`, `server/tests/test_26_api.py`: follow the new ready_source router seam; retain auth/privacy/closed-session and exact 18-operation public API regressions.
- `server/tests/test_30_unified_grounding.py` (new): cross-file equal chunk indexes/equal names, reference order, all split boundaries, frozen snapshots, invalid membership/provenance/name/duplicate rejection, malicious filename/UUID text, exact fallbacks, DTO fields and prompt-size diagnostics. In-process HTTP checks prove one file authorization SELECT, independently committed rename/deleting snapshot continuity, new readiness denial and invalid-source rejection before provider construction.
- `server/tests/rag_acceptance.py`, `server/tests/integrated_acceptance.py`, `server/tests/smoke_grounded.py`, `server/tests/smoke_ask.py`: update directly affected deterministic/opt-in helper expectations to request indexes and eight-field attribution. Live smoke helpers were adapted and typed, not executed against real services/providers. The integrated helper captures canonical expected metadata independently; production File Ask still uses only one authorization/metadata read.
- `client/tests/unit/ask/askSession.test.ts`, `client/tests/unit/ask/citationList.test.tsx`, `client/tests/unit/ask/fileSession.test.ts`: migrate successful fixtures; assert filename/chunk rendering/escaping and legacy/invalid-UUID rejection, no provisional citation publication, terminal/EOF failures and logout/account/route/abort isolation. `client/tests/unit/ask/citationSchema.test.ts` (new): eight-field presence, UUID/name/index validation and nullable/empty text compatibility.
- Documentation: this CONTEXT append and MANUAL reproduction section; supplied amendment renamed as above. No other planning artifact/AC numbering or historical evidence is rewritten.

### Index and transport explain-back

- Ranked File chunks with original indexes 7,2 bind to request indexes 0,1. Example: `[[cite:0]]` returns index=0, canonical file UUID/name, chunk_index=7 and trusted nullable provenance/excerpt.
- Internal Folder scope with file A chunk 7 and file B chunk 7 binds to 0,1, even when both names are same.md. References 1,0,1 publish citations in order 1,0, with each original chunk_index still 7. Each Ask constructs a new tuple. Names are snapshots, not current route metadata or vector/model filenames.
- File fallback is exactly "I don't have enough information in this file to answer that." Folder fallback is exactly "I don't have enough information in this folder to answer that." Empty sources skip generation; provider/parser/scope failures are errors, not fallback.
- Existing POST /files/{file_id}/ask, owner/ready gate, MatchValue query, question/top_k=5 default and 1..20 validation remain. SSE still emits clean provisional answer events, then citations and one completed done only on success; committed failures emit sanitized error without citations/done. Cancellation and early dependency closure release provider resources.
- Client source matches the tested eight-field backend contract in deterministic tests; full browser-to-packaged-server compatibility remains a Stage 02 gate. No route, navigation, AskSession/native fetch/ReadableStream ownership or auth-session architecture changed.

### Executed local checks, failures and corrections

Commands below run from server/ with `.venv/Scripts/python.exe`, PYTHONDONTWRITEBYTECODE=1, HF_HUB_OFFLINE=1 and TRANSFORMERS_OFFLINE=1 unless stated otherwise.

| Actual command/check                                                                                                                                                                                                                                                                                                                                                                   | Actual result                                                                                                                                                                                      |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `python -m unittest -q tests.test_08_generation tests.test_09_grounded_generation tests.test_10_ask tests.test_24_rag tests.test_26_api` (first migration run)                                                                                                                                                                                                                         | FAILED: 63 tests, 4.839 s, 74 subtest errors, exit 1; test helper shadowed local parser variable                                                                                                   |
| `python -m unittest -q tests.test_09_grounded_generation tests.test_10_ask tests.test_24_rag tests.test_26_api tests.test_30_unified_grounding`                                                                                                                                                                                                                                        | FAILED: 60 tests, 4.045 s, one error, exit 1; residual split marker used old index 7                                                                                                               |
| `python -m unittest -q tests.test_07_retrieval tests.test_08_generation tests.test_09_grounded_generation tests.test_10_ask tests.test_19_current tests.test_21_folders tests.test_23_files tests.test_24_rag tests.test_25_integrated tests.test_26_api tests.test_27_folder_scope tests.test_28_scoped_retrieval tests.test_29_retrieval_evaluation tests.test_30_unified_grounding` | First FAILED: 177 tests, 20.639 s, two failures, exit 1; temporary wrong-encoding Unicode test-fixture rewrite. Restored exact original Unicode from HEAD. Rerun PASS: 177 tests, 13.379 s, exit 0 |
| `python -m unittest -q tests.test_09_grounded_generation tests.test_10_ask tests.test_25_integrated tests.test_30_unified_grounding` after final source review and extra cross-file split test                                                                                                                                                                                         | PASS: 58 tests, 5.493 s, exit 0                                                                                                                                                                    |
| Cached Pyright on all 16 changed/new Python modules with server interpreter and explicit Pylance typeshed                                                                                                                                                                                                                                                                              | PASS: 0 errors, 0 warnings, 0 informations, exit 0, including final reviewed sources/tests                                                                                                         |
| Client `bun test tests/unit/ask tests/unit/stream`                                                                                                                                                                                                                                                                                                                                     | PASS: 64 tests, 595 expectations, exit 0 (before added schema/rejection cases)                                                                                                                     |
| Client `bun run format:check`, `bun run lint`, `bun run typecheck`, `bun test`, `bun run build`                                                                                                                                                                                                                                                                                        | PASS; initial full suite 426 tests; final full suite 428 tests / 2250 expectations / 22 files, 1.052 s, exit 0; Vite 582 modules, final build 667 ms, exit 0                                       |

- Fixed test-helper naming and migrated the remaining split marker. Restored Arabic-digit rejection fixture and Unicode metadata fixture after discovering Windows default decoding corruption in an intermediate edit script; subsequent reads/writes use explicit UTF-8. No application validation was relaxed to accept the corrupted fixture.
- Existing Starlette/httpx deprecation warning remains. Malformed-model fixture initially triggered Pydantic serialization warnings; strict revalidation now suppresses warning text rather than logging untrusted malformed values.
- Initial final-newline/encoding gate found CRLF in six application files written by the Windows patch tool. Normalized those edited files to LF; subsequent static results are recorded below. The supplied amendment content is preserved separately from this implementation formatting operation.
- Private deterministic logs are under the machine temporary directory: atlas-am03-focused.log, atlas-am03-regression.log, atlas-am03-final-backend.log, atlas-am03-final-focused.log and atlas-am03-final-client.log. Initial first-run output was tool-captured; these are execution logs, not repository dependencies or permission to run Stage 02.

### Prompt-size methodology and policy limits

- Diagnostics measure the exact existing provider assembly: two newlines between each source block and the instruction/question prompt; context_characters sums source-block character counts. input_characters counts full assembled Unicode characters; input_utf8_bytes counts UTF-8 bytes. Neither is a Gemini tokenizer measurement. Stored BGE token_count is not used as a Gemini estimate.
- Offline diagnostic using the first 10 canonical synthetic aster-v1 files and first 5/8/12 chunks in fixture order (NOT ranked semantic retrieval) produced: k=5 context/input characters 550/1568, input bytes 1568; k=8 876/1900 and 1900 bytes; k=12 1293/2325 and 2325 bytes. This measures assembly only and selects no production k.
- An unclipped source of 20,000 repeated non-ASCII characters produced context_characters=20057, input_characters=21031, input_utf8_bytes=41031. Deterministic test proves complete context delivery and matching diagnostics. This is not proof of a provider token overflow or live-provider capacity.
- No configured hard input-token ceiling was found in the inspected generation path; exact Gemini input tokens/provider availability remain unmeasured. No silent trimming, new token ceiling, adaptive k or provider configuration change was introduced. Demonstrable provider/runtime overflow remains an explicit error; final policy needs user approval.
- k=12 remains the earlier evaluation candidate, File Ask remains k=5 default; folder k, 100-file ceiling and approximately 12,000 prompt tokens remain PROVISIONAL.

### Outstanding acceptance and proposed Stage 02 operations

- A01-A15 have Stage 01 source/local evidence only; real-store, packaged HTTP and browser aspects remain unverified. A16 human review STOP is active. A17-A20 require new explicit approval and execution; A21 evidence is maintained without Amendment/PLAN/PHASE roll-up verification.
- Proposed approval scope: inventory exact Docker context/Atlas Compose resources and cache/model/dependency/source identities; full private PostgreSQL/global-role and Qdrant durable-state baselines; ledgered two-owner synthetic fixtures; necessary retained PG/Qdrant lifecycle; one cache-based source-matched Atlas server candidate rebuild; packaged suites/internal multi-file generation/actual POST-SSE HTTP; production-SPA citation/session smoke; controlled deletion/cleanup race tests; exact-owned cleanup and full preservation comparisons; accepted immutable-image promotion and target-specific Atlas server-container replacement; verify final source/image/container parity and restore approved startup states.
- Additional image rebuilds and obsolete-resource retirement require demonstrated necessity and specific approval with actual identities. No migration, broad deletion, volume/cache prune, unrelated service interruption or live Gemini spending is requested or inferred.
- Next downstream workstream remains public Folder Ask plus the approved File chat-route migration, outside Amendment 03. No Folder endpoint, new chat route/composer, Project code, provider/model, retrieval-policy/default or infrastructure feature was built ahead.

### Final Stage 01 closure

- Final combined fourteen-module backend command listed above was rerun against all final application/test sources: **178 tests, 10.709 s, OK, exit 0**. This includes the extra mixed-file every-split-boundary test. Private log: `%TEMP%/atlas-am03-closure-backend.log`. No further application/test changes followed this run.
- Final cached Pyright across all 16 changed/new Python modules: zero errors/warnings/informations, exit 0. Final static inspection: all 25 edited/new/renamed files decode strict UTF-8, use LF/final newline, have no BOM/NUL/trailing whitespace or matching private-key/provider-key patterns; all 16 Python AST parses passed. Existing file-domain lifecycle functions and unaffected router definitions are AST-identical to HEAD. All 19 PHASE/21 PLAN AC identifiers are preserved.
- Git whitespace check initially flagged an extra EOF blank line in each new documentation append; removed those blank lines and reran `git -c core.safecrlf=false diff --check`, exit 0. No code change or test failure was hidden by this correction.
- Final branch/HEAD remain `phase-03/plan-01` / `8d0496c05122a1b5d15b0ef7fd37bb34fe2127de`; staged index empty. The 25-file inventory consists of 16 server Python modules/tests, six client source/test files and three documentation artifacts including the supplied renamed amendment. Amendment 03 / PLAN_01 / PHASE_03 remain **BUILDING**. **STOP for human code review; Stage 02 is not authorized.**

## Amendment 03 - 2026-11-27 - Stage 02

### Approval, checkout and execution boundary

- The user explicitly verified Stage 01, approved Stage 02, reviewed the runtime plan, instructed use of the rebuilt server's actual container, and instructed retention of the updated image/container. The final explicit GO was "Perfect, you can implement Stage 02". The user selected restoration of previous stopped service states and started Docker Desktop. Stage 01's historical STOP above is preserved; this entry records its subsequent release.
- Fresh branch/HEAD: phase-03/plan-01 / 8d0496c05122a1b5d15b0ef7fd37bb34fe2127de; index empty. All 25 inherited Stage 01 files remain. Stage 02 changed only this CONTEXT and MANUAL; no implementation changes, staging, commits, pushes, branch operations, migrations, pulls, dependency installations or additional image rebuilds occurred.
- Rechecked the supplied renamed amendment in the current execution boundary, current PHASE/PLAN/latest CONTEXT/MANUAL, root/server/client AGENTS and RAG skill. The supplied amendment's historical PENDING prompt header is preserved as planning-owned text; actual execution maturity is recorded here. Its shortened filename remains 03_UNIFIED_CITATIONS_GROUNDING.md. No Folder Ask endpoint, new chat routes/composer, Projects, retrieval/default policy or provider/model change was built ahead.
- Evidence and external acceptance scripts are private under %TEMP%/atlas-am03-stage02. Full Docker inspections include private configuration; full database/role dumps and source payload/vector snapshots remain private there. Do not print or commit them. Temporary standalone runtime.env, credentials.json and browser-private.json were removed after use; final runtime has no acceptance mounts/bootstrap. Full private inventory evidence is deliberately retained, not a public report.

### Fresh inventory and one cached image rebuild

- Docker context desktop-linux, retained engine 29.9.3. Initially atlas-server-1 (9ad5e05a4500) was created/stopped; atlas-postgres-1 (13d42b7c02d1), atlas-qdrant-1 (4c32dc05e90d) and unrelated lightning-mongodb-1 (39d9c19e6434) were exited. Captured full container/image/volume/network and 84 builder-cache records before changes. MongoDB remained stopped throughout. PostgreSQL/Qdrant were started by exact existing container names, without recreation/pull.
- Original Atlas image: sha256:27baf030759b5e88699997d073231d56293382c2dfd185fd6424144e0f2a75da (12.4 GB). Previous read-only inspection established requirements and all migrations match current source; only six changed app files and the new sources.py differed. No dependency, Dockerfile, Compose or client dependency input changed.
- Exactly one warm source-copy build: external Dockerfile `FROM atlas-server:latest` then `COPY app /server/app`; command `docker --context desktop-linux build --pull=false --network=none --progress=plain -f <evidence>/Dockerfile -t atlas-server:am03-candidate server`. Exit 0. Build resolved the inspected original immutable base; no RUN/install/download, network, cold dependency build or model update occurred. Final image layers are exactly the original layer prefix plus one app COPY layer; image configuration is unchanged. This establishes retained dependency/model layers, including cached BGE-M3 and Docling assets.
- Accepted image ID: sha256:a05ec21590838e1893278a1105f672c79298ddb1372684b0f82a4139ac90f343. Platform manifest: sha256:d2d01b331c389120257d117a3312948c84a2b8ba1b7f0462499c768703c272ea; image config: sha256:1d3d32cf4962d1776da0d9797e65c4835293d50f60f0cb19404e19b3b365e8be. These are different Docker identity layers, not conflicting hashes.
- All 85 non-bytecode app files matched workspace SHA-256 before HTTP acceptance and again inside the final normal container. Source manifest SHA-256: 4e22bd4bd9487c451fce1fbec1fff6ea5bdfc4e32bd215c5abf9ceaa50a5d9d7. Actual packaged runtime: Python 3.12.16, FastAPI 0.163.1, Pydantic 2.14.3, qdrant-client 1.20.0, FlagEmbedding 1.4.2, torch 2.14.1+cpu, Docling 2.150.1; 122 files under /opt/huggingface. Earlier historical dependency observations were not substituted for these versions.
- Only the Atlas server needed an image rebuild. PostgreSQL 18.6, retained Qdrant, MongoDB and their images/volumes were reused. Client is a Bun-built static Vite bundle, without a Docker service/image. No obsolete image was retired; original Atlas image remains untagged and inspectable by exact ID. Candidate/latest are two tags for the same single new image.

### Packaged, real-store, HTTP and production-browser execution

| Executed boundary                                                                                                                              | Actual result                                                                                                                                                                                                                                               |
| ---------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| New image, existing tests mounted read-only, network none, fourteen-module Stage 01 regression command                                         | 178 tests, 13.329 s, OK, exit 0                                                                                                                                                                                                                             |
| Promoted atlas-server:latest, tests mounted read-only, network none; `python -m unittest -q tests.test_10_ask tests.test_30_unified_grounding` | 25 tests, 1.213 s, OK, exit 0                                                                                                                                                                                                                               |
| Packaged internal grounding, real retained PostgreSQL/Qdrant, controlled 1024-D query/vector geometry                                          | Seven ranked chunks across two canonical ready files; equal original index 7 and identical names remained separate UUIDs; citation first-reference order [6,0]; File/Folder exact fallbacks; detached name snapshot and cleanup-race empty retrieval passed |
| Actual canonical Atlas container HTTP, cached real BGE-M3 query inference, retained stores, deterministic provider                             | 61 assertions passed, plus the separate request-start deletion test                                                                                                                                                                                         |
| Production client `bun run build`                                                                                                              | 582 modules, 1.74 s, exit 0; Bun/Vite preview served static dist with history fallback at 127.0.0.1:3000                                                                                                                                                    |
| Local installed Playwright/system Chrome, production SPA to packaged HTTP, two isolated owner contexts                                         | 14 assertions passed; no page errors; no client runtime/transport modifications                                                                                                                                                                             |
| Final normal Compose container, provider bootstrap removed                                                                                     | Eight health/datastore/auth/no-context Ask/image/source/config checks passed                                                                                                                                                                                |

- Tests used no live Gemini calls or spending. Packaged isolated tests include SDK mocks, SQLite/in-memory stores and loopback HTTP; these are distinct from separately executed persistent acceptance. Persistent HTTP ran native FastAPI/POST-SSE in atlas-server-1 from the new immutable image, never a host-bound app or substitute API. Real query inference loaded cached BGE-M3 in approximately 3.16 s at acceptance startup. Fixture vectors are controlled geometry, not a new semantic-quality benchmark; prior aster-v1 semantic results remain historical.
- External bootstrap replaced only the provider factory and wrapped real retrieval for observations and ledger-restricted race/error injection. Packaged app bytes remained unchanged. Temporary override had evidence/tests mounts, PYTHONPATH and two CPU thread settings; these were removed when normal Compose recreated the final container. No test-only production hooks were added.
- HTTP verified exact eight fields (index, file_id, file_name, chunk_index, page, heading, section, excerpt), trusted canonical filename/UUID, source rank index 0 and actual original index/display_text mapping. Stored forged filename metadata was ignored. Observed actual Qdrant request retained exact-file MatchValue and default limit 5; limits 1/20 worked, 0/21 and blank questions returned existing 422. Owner 2 could ask its own file and received 404 for owner 1's file; missing/foreign privacy, processing/deleting 409 and absent-auth 401 passed.
- Successful HTTP wire remained answer(s), citations, one done. Empty and unsupported cases emitted exact File fallback with no citations. Malformed/unknown marker, deterministic provider failure and simulated provider overflow emitted sanitized terminal error, no citations/done. Injected out-of-scope source failed before commitment with existing 502 GENERATION_FAILED; injected dependency failure stayed 500, not fallback. Native client disconnect closed the owned provider iterator. These injected failures establish error handling, not real Gemini capacity/accuracy.
- For deletion continuity, reset only the preledgered race source/point after the separate internal check, then actual HTTP authorized the original UUID/name, committed rename/deleting during retrieval and still returned original canonical name/chunk 7. The next Ask returned 409. Another actual HTTP case committed deleting and removed its exact ledger point before retrieval: empty results followed normal fallback, next request was denied. No continuous revocation or active-generation revocation claim.
- Browser used locally seeded, encrypted access-token persistence for the two ledgered verified accounts, then actual current-user/metadata/Ask HTTP. No login/refresh-session creation was needed; cleanup explicitly confirmed no fixture session rows. Verified authenticated deep link, clean answer, canonical filename/original chunk detail, literal hostile filename/heading/excerpt escaping, no injected DOM execution, fallback with no Sources, malformed stream without citation promotion, navigation abort/answer clearing, foreign-file Ask absence and separate-owner citations/isolation. This is a focused citation/auth-context smoke, not a rerun of every historical login/refresh browser journey.
- Prompt metrics count exact assembled context/input characters and UTF-8 bytes, never Gemini tokens. Real-store seven-source internal assembly measured context=973 characters, input=1959 characters/bytes for the first cross-file answer. Last one-source browser assembly was context=139, input=1111 characters/bytes. Exact provider tokenizer use and true provider input-limit rejection were not measured. k=12 remains only an evaluation candidate; File default=5, folder k, 100-file ceiling and approximately 12,000 prompt tokens remain PROVISIONAL.

### Failures, corrections and automatic-review boundary

- First disposable packaged run stopped during import: LOG_LEVEL absent because runtime environment was omitted. No tests executed. Reused the inspected server configuration privately; full rerun passed. No dependency/image rebuild was required.
- External HTTP harness initially expected 400 for validation and 500 for GenerationError; inspected current tests/STATUS_BY_CODE and corrected to existing 422 and 502. Rerun passed all 61 assertions; production validation was unchanged.
- Browser connector runtime did not expose require/dynamic import. Automatic approval review then rejected embedding synthetic JWTs in the connector payload because this exposed credentials to an untrusted connector. The rejected action was not retried or routed indirectly through that connector. Used an already installed local Playwright runner/system Chrome, with credentials read and used entirely on this machine; no installation or credential transfer. Initial local token seeding raced the SPA's unauthenticated bootstrap; waited for network-idle before seeding encrypted persistence. Rerun passed all 14 checks. This was harness setup correction, not an application auth change.
- Initial strict server Config comparison failed because replacement changes automatic hostname/image label and orders environment entries differently; inspected key names privately and confirmed all environment name/value pairs equal. HostConfig differs only in equivalent Docker defaults: DNS empty arrays versus null, OomKillDisable false versus null. Final comparison explicitly enumerated these expected server replacement/serialization differences; all remaining server config/HostConfig values match. Literal byte-for-byte server inspection identity is not claimed.
- Image preservation's first list-based comparison failed because ordinary image ls omitted the newly untagged original parent. Exact `image inspect` and `image ls -a --no-trunc` proved original sha256:27baf... still present. Corrected after-inventory to include all images, then reran full checks. No image loss, cleanup exception, cache exception or broad deletion was accepted/inferred.

### Exact cleanup, preservation and final installation

- Before writes: private canonical database pg_dump and pg_dumpall global roles; full Qdrant collection/config/payload schema/aliases and every payload/vector; canonical fingerprint including every model row and alembic head; full Docker/cache baseline. Immutable fixture ledger was written before persistent fixture creation, and all proposed UUIDs/points were confirmed absent. PostgreSQL 18.6, existing six-table schema and alembic 0002_drive were retained.
- Ledger contains two owners, one folder, nine files, twelve exact Qdrant point UUIDs and a never-inserted missing UUID. Ledger SHA-256: 712d0d137f122bc149f5a0d6884083e1780fdc70280b3439e816b2c0a5994eaf. Display names were never deletion selectors. Runtime injection mutators assert their exact preledgered file/point identities; direct fixture accounts use example.test addresses. Temporary runtime artifacts were the external Dockerfile/env/bootstrap/runtime/Compose override and disposable acceptance processes; evidence outputs and scripts are retained privately for audit.
- After tests, stopped server and closed local browser/preview processes. Guarded cleanup checked ledger run/database/collection and absent-before proof, current file owners, exact point file_id membership and absence of synthetic session rows; deleted only ledger point IDs, file IDs+owners, folder ID+owner and owner IDs. Verified exact row/point absence and full before/after canonical fingerprint and Qdrant equality. No cleanup failure or recovery was necessary.
- Full PostgreSQL database and global-role dumps match after excluding pg_dump's random restrict/unrestrict guards and optional dump timestamps. This excludes nondeterministic dump wrappers, not row/schema/role values. Qdrant equality includes all durable collection configuration, indexes, aliases, point IDs, complete payloads and vectors; not only counts.
- Docker final: four containers before/after; only approved atlas-server-1 replaced. PostgreSQL/Qdrant/Mongo IDs, images, Config/HostConfig and mounts unchanged; full volume records and network configuration equal. Container service lifecycle timestamps/state and approved Atlas network endpoints/hostname/image changes were assessed separately. Mongo remained stopped; Atlas services restored stopped. All four original image IDs remain, five image IDs now exist (one added server image). Every prior builder-cache ID remains: 84 -> 85, missing IDs=[]; no prune/retirement/pull.
- Canonical image installation: tagged accepted immutable image as atlas-server:latest, then normal root Compose `up -d --no-deps --no-build --pull never --force-recreate server`. Acceptance HTTP container was 032d104952525668f6b2ed27e2697e79b7002a8a6347ee844960e834ee796a6f; final normal retained atlas-server-1 is 717944e65a30edba7abec8b8c41d365544125069e9921d07868d27bd96eb67c6. Both reference accepted sha256:a05ec21590838e1893278a1105f672c79298ddb1372684b0f82a4139ac90f343. Final container has zero mounts, normal command/environment, unchanged Compose configuration hash, all 85 source hashes, working health/datastore/owned-empty File Ask and 401 unauthenticated behavior, then was stopped as selected. Updated image/container are kept; no rollback.

### Acceptance reconciliation and maturity

- A01: fresh branch/instructions/history/change inspection; A02-A07: Stage 01 plus packaged source binding/parser/prompt tests and real-store collision/name attribution; A08-A09: exact fallbacks, native wire/error/disconnect and provider cleanup; A10-A11: observed exact-file query/top-k/auth and actual eight-field SSE; A12: 428-test Stage 01 client foundation plus fresh build/14 production browser checks.
- A13: packaged invalid-source/metadata/marker coverage plus real HTTP scope/dependency/provider-error injection; true provider token limit remains unmeasured and no policy was introduced. A14: public route inventory and unchanged infrastructure/schema/provider boundaries. A15: existing final Stage 01 checks preserved; A16: human review and explicit Stage 02 release recorded. A17-A18: one new source-matched cached build and canonical normal container installation, real HTTP/production client plus post-promotion checks. A19: separately authorized real two-owner stores, internal generation, HTTP and deletion/race observations. A20: exact cleanup/full datastore/resource/cache comparisons passed with enumerated server replacement/serialization differences. A21: actual results, failures, qualifications and independent maturity recorded.
- Amendment 03 execution is **VERIFIED** at its approved unified grounding/File Ask/client boundary. PLAN_01 and PHASE_03 remain **BUILDING**. This does not approve final numeric policies or establish Gemini answer quality/token capacity. No outstanding required Amendment 03 runtime gate remains; next smallest downstream workstream remains the public Folder Ask endpoint and approved File/Folder chat presentation, requiring its own authorization.

Final closure: all 25 inherited edited/new files passed strict UTF-8/LF/final-newline/trailing-whitespace/key-pattern inspection; all 16 Python AST parses passed. All 85 application hashes still match the accepted image manifest; branch/HEAD and empty staged index remain unchanged. Final git diff --check passed after removing extra EOF blank lines from this Stage 02 documentation append. Final Docker inspection confirmed all four containers exited, updated server ID/image retained and zero server mounts.

## Documentation alignment — 2026-11-28

- User explicitly authorized alignment of root/server/client AGENTS, the RAG skill, PHASE_03 and PLAN_01 current-state descriptions, and completed Amendments 01–03 headers/checklists. Amendment 04 was excluded entirely: its contents were not read, hashed or modified. No application/runtime work was authorized or performed.
- Reconciled Amendment 01's 14, Amendment 02's 21 and Amendment 03's 21 acceptance items with their existing Stage 01/02 records and user confirmation; marked all completed items checked and linked Stage 02 evidence. Checkmarks represent acceptance at each amendment's completion boundary; original instructions, historic exclusions/failures and exact-ledger recovery remain intact.
- Aligned verified internal resolution/retrieval/grounding and current File Ask eight-field schema/client compatibility across current-state summaries, capability tables and diagram labels. Preserved legacy DTO history, locked trust/streaming contracts, pending public Folder/Project integration and chat routes, deterministic-provider qualifications and provisional numeric policy. PLAN_01 and PHASE_03 remain BUILDING. Refreshed this file's current-state block; dated execution entries were preserved.
- Documentation-only change set: ten files. Existing application/test/MANUAL changes were preserved; no tests/builds, Docker/datastore/provider operations, migration, Git staging/commit/push/branch operation or new acceptance run. Documentation validation results are recorded at closure below.

Documentation closure: ten intended files changed relative to the task-start snapshot; all other snapshotted files, including existing application/tests/MANUAL work, are byte-identical. Checklists are complete (14/21/21), nine new local evidence links/anchors resolve, all PLAN/PHASE criterion identifiers and dated execution entries are preserved, and structural checks passed for 26 existing/updated Mermaid blocks (no rendering or parser installation). UTF-8/LF/final-newline/trailing-whitespace checks and git diff --check passed; expected branch and empty staged index confirmed. Initial protected RAG-skill write was blocked by filesystem permissions; the explicitly authorized scoped update succeeded with elevation. Amendment 04 contents were never opened or hashed, and no operation targeted that file.

## Amendment 04 — 2026-11-28 — Stage 01

### Authorization, checkout and scope

User approved the reviewed Stage 01 plan and then explicitly instructed `Yes, implement Stage 01`. Planning also obtained explicit approval for HTTP 413, `GENERATION_INPUT_LIMIT_EXCEEDED`, safe text `This question requires more source context than Atlas supports.` This approves the error contract, not a numeric production ceiling or live provider requests. Branch `phase-03/plan-01`, HEAD `8d0496c05122a1b5d15b0ef7fd37bb34fe2127de`; index empty throughout. Existing Amendment 03 and prior documentation work was present and preserved. Baseline SHA-256 inventory captured 379 versioned/untracked nonignored files in `%TEMP%/atlas-am04-stage01-baseline.json`; private `.env` was neither printed nor edited. Incremental task scope is 39 paths (including old-route deletion/new-route creation); unrelated baseline files remain byte-identical.

Read Amendment 04 first; inspected current PHASE/PLAN, latest CONTEXT/MANUAL, root/server/client instructions and RAG skill, branch/status and targeted source/tests. No subagents, branch/staging/commit/push operations, Docker operations, persistent datastore writes/migrations, dependency installs/downloads, browser or live Gemini calls occurred. Local ASGI/loopback HTTP, SQLite and in-memory Qdrant are explicitly separate from persistent/runtime acceptance.

**Status:** Stage 01 `BUILDING`; Amendment 04 runtime/token-policy acceptance unverified. The planning-owned Amendment 04 remains byte-identical, including its supplied PENDING text and unchecked checklist, as it explicitly requires. PLAN_01/PHASE_03 remain BUILDING; Amendments 01–03 retain historical VERIFIED evidence.

**Supersession:** Previous active PLAN AC-14/PHASE AC-02/root/client guidance required a compatibility redirect. The user's 2026-11-28 Amendment 04 decision intentionally supersedes that requirement: remove `/drive/file/:id` completely, no redirect/alias, ordinary root not-found. Those IDs remain unchanged; the superseded decision is recorded here rather than left as an active contract. Folder k=8/100-provisional guidance is superseded by approved fixed global k=12/max 100. The historical Amendments 01–03 and their evidence were not rewritten by this task.

### Implementation and observed contracts

- Exactly one new `POST /folders/{folder_id}/ask`: shared `AskRoute` authenticates once before parsing; strict `FolderAskRequest` accepts only trimmed nonblank question, and `FolderQuery` forbids all query selectors. Missing/foreign Folder is indistinguishable 404. Resolve once at max_files=100, reject 101 with existing safe 409 before embedding; use complete direct owned-ready canonical UUID/name snapshot, `retrieve_scoped(...,12)` and canonical `bind` before provider construction.
- Empty scope bypasses storage/embedding/Qdrant/provider/count; zero hits bypasses provider/count. Exact Folder fallback is `I don't have enough information in this folder to answer that.` Successful native SSE is answer(s), eight-field trusted citations (possibly []), one completed done. Shared `routers/ask.py::emit` preserves terminal error without citations/done. Request dependencies own stream cleanup, including preflight rejection and disconnect. No extra readiness/name lookup or repeated authorization after request-start snapshot.
- File endpoint remains `POST /files/{file_id}/ask`, exact-file retrieval, default 5/range 1–20, owned-ready gate, exact File fallback and unified citations. Both routes use shared preflight before SSE. File Ask now also authenticates before JSON parsing via the common route boundary.
- Move `$id.tsx` to `$id.chat.tsx`, reuse FilePanel/workspace/session, update FolderListing hrefs, regenerate `routeTree.gen.ts` through normal Vite build. No transport/session/controller rewrite, Folder composer, Folder chat route, handoff or Project work. Old route module and registration absent.
- **Seven canonical SPA URLs:** `/`, `/login`, `/register`, `/verify`, `/drive`, `/drive/:id`, `/drive/file/:id/chat`. **19 backend operations:** system GET health/databases (2); auth POST register/verify/login/resend/refresh/logout and GET `/auth` (7); file POST `/files`, GET/PATCH/DELETE `/files/{file_id}`, POST file Ask (5); folder GET/POST `/folders`, GET/PATCH `/folders/{folder_id}`, POST folder Ask (5). Generated docs excluded. Exact inventories executed in router/API tests.

### Token mechanism, measurements and promotion blockers

Installed `google-genai` **2.33.0**. `GeminiFlashProvider.preflight` uses official `client.models.count_tokens(model=..., contents=...)` accepting plain Unicode text. `generation/input.py::assemble` is the single final-string assembly function for counting and Interactions. Grounded prompt/source blocks are captured before preflight. The provider authorizes one exact `(model,input)` and checks it again before generation; changed model/text, unset ceiling or invalid/unsupported count cannot bypass. Count client and generation client are independently context-owned; retry suppression and SDK content-log protection retained. Output limit remains independent.

The supported SDK representation and decoded mock HTTP payload were checked, including equality of CountTokens contents text and Interactions input. Official references: [Google SDK](https://googleapis.github.io/python-genai/) and [Google token guide](https://aistudio.google.com/docs/tokens). This is input-identity/suitability evidence, **not actual configured-model accounting parity**. No provider input-token measurement, provider latency, real cost or live model support result exists. Count adds one provider call for nonempty evidence when an approved ceiling is configured; no measured cost/latency claim. Mock timings are not provider benchmarks. Unicode fixture assembled File input was 1,141 characters/1,153 UTF-8 bytes, Folder 1,143/1,155; injected counts 99/100/101 are synthetic and unrelated to those sizes.

`GEMINI_MAX_INPUT_TOKENS` is optional with **no numeric default**; example/Compose forward an empty value. Private `.env` unchanged. Nonempty File/Folder Ask returns sanitized 502 GENERATION_FAILED before count/generation when unset. Missing/invalid/unsupported counts and transport failure are safe errors, never fallback or unbounded generation. Above configured injected limit => approved exact 413; equal/below preserve every source and order. **Operational change requiring review:** both grounded File and Folder nonempty requests fail closed until numeric policy is approved/configured; empty/no-hit fallback still succeeds. Approximately 12,000 tokens remains an evaluation candidate, never a selected default.

**Before public runtime promotion/VERIFIED:** explicit numeric ceiling and compatibility/enforcement decision, actual model-compatible counting evidence, fresh Stage 02 Docker/runtime approval and separate authorization for any live count/generation. Do not promote an uncapped runtime or infer parity from these mocks.

### Actual local checks and corrections

- Final 19-module backend command (MANUAL reproduction below): **241 tests / 22.725 s / OK**, `%TEMP%/atlas-am04-backend-closure.log`. Includes relevant current-user/auth, upload/delete, File Ask, folders, SQL resolver, exact/scoped retrieval, generation/citations/native SSE, integrated helper and 19-operation inventory. Real-SDK HTTP tests use MockTransport; loopback File streaming tests use no external provider/store. New test_31/test_32 initially passed 17 tests; final added shared-route guard check brings focused new coverage to 18 tests.
- Final client: **431 passed / 0 failed / 2,265 expectations / 22 files / 1.379 s** (`%TEMP%/atlas-am04-client-final.log`), including route SSR/not-found/link/memory-history, File detail/readiness, session/account retirement, citations and SSE parsing. `bun run format:check`, `lint`, `typecheck`, `build` all exit 0; final Vite build **582 modules / 791 ms**, generated canonical route. No built-browser test was executed.
- Cached Pyright over **22 changed Python modules**: 0 errors/warnings/information with explicit local Pylance typeshed and server venv. Changed Python AST parsing, strict UTF-8/LF/final newline, unchanged Amendment hash, preserved PHASE 19/PLAN 21 acceptance identifiers, empty index and `git -c core.safecrlf=false diff --check` pass. Untracked additions included in the hash/source audit; no inference from tracked Git diff alone.
- First backend probe: 73 tests, one failure/two errors. Corrected missing preflight in deterministic acceptance Provider, real-SDK route mock count/limit setup and mock client-exit expectation after adding separate count ownership. No production workaround/bypass added.
- One regression command guessed five nonexistent module names (`test_16_current`, `test_20_upload`, `test_22_file_metadata`, `test_23_file_delete`, `test_25_integration`): 151 reported tests, five import errors. Corrected to actual file inventory before final run.
- Broader run: 240 tests, two failures/one error exposed missing optional config override/key inventory and YAML blank/null expectations; updated safe example/Compose empty-string forwarding and optional-key tests. Final 241 passes. Private env was not changed to satisfy tests.
- First client run: 425 pass/five failures because test cache helper read last path segment (`chat`) as UUID; corrected helper to penultimate segment. Then 430 passed; added memory-history test yields final 431.
- Initial client format check flagged changed client AGENTS; scoped Prettier fixed it. One command double-quoted PowerShell `$id` incorrectly and matched no route file; reran with literal single-quoted path. Early guessed folder-test filenames/Windows rg glob reads failed harmlessly; narrowed to actual `rg --files` inventory.
- Final documentation audit caught one capitalized legacy `Redirect` row in PLAN Section 9 and stale final-boundary wording after the earlier case-sensitive scan. Removed that row, reconciled the boundary and reran a case-insensitive active-contract audit; no positive legacy redirect instruction remains.
- Initial Pyright: two optional-member errors in new SQLite mutation fixture; added an actual row-existence assertion, no type-ignore. First source audit found CRLF/BOM in five changed files; normalized only changed files to UTF-8/LF and reran successfully. RAG skill write was denied by filesystem protection; the explicitly scoped prepared update succeeded through approved escalation. No auto-review rejection or user permission deferral occurred.

### Incremental changed-path ledger

This lists Amendment 04 changes relative to the captured start-of-task baseline, not all existing uncommitted work. Backend config/errors/assembly/provider/grounding/router paths implement the contracts above; client paths migrate only route/navigation and tests; acceptance helpers adapt deterministic preflight or the explicit live smoke preparation without running them. Documentation paths reconcile the current contract and evidence.

- `.agents/skills/rag/SKILL.md`
- `AGENTS.md`
- `client/AGENTS.md`
- `client/src/components/Folder/FolderListing.tsx`
- `client/src/routeTree.gen.ts`
- `client/src/routes/drive/file/$id.chat.tsx`
- `client/src/routes/drive/file/$id.tsx`
- `client/tests/unit/file/detail.test.tsx`
- `client/tests/unit/folder/presentation.test.tsx`
- `client/tests/unit/router.test.tsx`
- `compose.yml`
- `prompts/PHASE_03/PHASE_03.md`
- `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01.md`
- `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01_CONTEXT.md`
- `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01_MANUAL.md`
- `server/.env.example`
- `server/AGENTS.md`
- `server/app/core/constants.py`
- `server/app/errors/api.py`
- `server/app/errors/generation.py`
- `server/app/pipeline/generation/gemini.py`
- `server/app/pipeline/generation/grounded.py`
- `server/app/pipeline/generation/input.py`
- `server/app/routers/ask.py`
- `server/app/routers/files.py`
- `server/app/routers/folders.py`
- `server/app/routers/validation.py`
- `server/app/schemas/constants.py`
- `server/app/schemas/generation.py`
- `server/tests/integrated_acceptance.py`
- `server/tests/rag_acceptance.py`
- `server/tests/smoke_grounded.py`
- `server/tests/test_01_constants.py`
- `server/tests/test_08_generation.py`
- `server/tests/test_09_grounded_generation.py`
- `server/tests/test_10_ask.py`
- `server/tests/test_26_api.py`
- `server/tests/test_31_folder_ask.py`
- `server/tests/test_32_input_budget.py`

### Required documentation reconciliation ledger

Every required file was inspected and changed; there are no no-op claims requiring acknowledgement. Sections below identify actual edited contracts; `git diff` includes preserved earlier changes, so use the incremental path/hash inventory and this section boundary when reviewing Amendment 04. Runtime verification is expressly absent; revisit all eight documents after approved Stage 02.

| Inspected path                                         | Changed section(s)                                                                  | Actual contract/status diff and evidence                                                                                                                                                                                                                         | Final state                                                          |
| ------------------------------------------------------ | ----------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| `AGENTS.md`                                            | Sections 1/2, 4 and 7; Amendment 04 current-state bullet                            | Pending browser/public integration, old redirect, 18 operations and provisional 8/100 replaced with Stage 01 BUILDING, removed route, 19 operations and approved 12/100; exact-input guard and open numeric/parity gates recorded.                               | Changed; Stage 01 source/local evidence only; revisit after Stage 02 |
| `server/AGENTS.md`                                     | Sections 2/7; Amendment 04 Stage 01 subsection                                      | 19 operations; fifth Folder operation, question-only/no query selectors, auth before parsing, exact scope, 12/100, native SSE/fallback/cleanup, unchanged File 5/1–20, approved 413 and unset fail-closed token policy.                                          | Changed; Stage 01 source/local evidence only; revisit after Stage 02 |
| `client/AGENTS.md`                                     | Sections 1/2, architecture diagram, route ownership/tree, Sections 7/11             | Old redirect node/registration replaced with ordinary not-found; canonical $id.chat route and links are BUILDING. Existing auth/stream owner/history no-replay retained. Folder composer/chat are explicitly pending. Prettier applied to this changed document. | Changed; Stage 01 source/local evidence only; revisit after Stage 02 |
| `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01.md`         | Current-state note; Sections 1/3/4/7/8/9/11/12/13/14/15                             | File removal/no alias, approved Folder 12/100, exact-input count/no clipping/413 decision and open token ceiling/parity; workstream maturity; AC-06 and AC-14 revised with same IDs; all 21 IDs retained; PLAN BUILDING.                                         | Changed; Stage 01 source/local evidence only; revisit after Stage 02 |
| `prompts/PHASE_03/PHASE_03.md`                         | Current-state note; Sections 1/4/5/6/8/9/11/12                                      | Canonical File route/removal, Folder API BUILDING with UI pending, approved 12/100 and exact count policy; AC-02 revised without renumbering; all 19 IDs retained; PHASE BUILDING and Projects PENDING.                                                          | Changed; Stage 01 source/local evidence only; revisit after Stage 02 |
| `.agents/skills/rag/SKILL.md`                          | Current maturity, Sections 1/4/5/6/9/10/11 and Amendment 04 input-preflight section | Stale provisional k=8/100 and public-pending policy reconciled; exact input/model assembly, count suitability/parity distinction, fail-closed unset numeric policy, approved 413, empty bypass and File contract extension recorded.                             | Changed; Stage 01 source/local evidence only; revisit after Stage 02 |
| `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01_CONTEXT.md` | Current state and this chronological Amendment 04 Stage 01 entry                    | Preserve all earlier evidence; record implementation, local checks/failures, superseded redirect decision, full changed-path/docs ledger, A01–A25 results and review STOP.                                                                                       | Changed; Stage 01 source/local evidence only; revisit after Stage 02 |
| `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01_MANUAL.md`  | Current boundary and Amendment 04 Stage 01 reproduction section                     | Current BUILDING boundary, exact local commands, count policy and safe runtime gate, route/API inventories, documentation ledger references and Stage 02 prerequisites.                                                                                          | Changed; Stage 01 source/local evidence only; revisit after Stage 02 |

Source/verification linkage: `routers/folders.py`, `routers/ask.py`, `routers/validation.py`, `generation/input.py`/`gemini.py` and generated client routes provide the implementation evidence; test_26/test_31/test_32 and generated-route/client-session tests provide executed local evidence. Plan/Phase acceptance identifiers remain 21/19. Root/server/client and RAG wording consistently separate local implementation from historical verified baselines; old redirect history is superseded, not active. Stage 02 is still required for live documentation closure.

### A01–A25 result ledger — Stage 01 only

PASS here means the specified **local Stage 01 observation** passed. It never claims the corresponding persistent/production-browser Stage 02 gate or entire Amendment is VERIFIED. BLOCKED and NOT RUN remain outstanding.

| ID  | Result  | Evidence / remaining boundary                                                                                                                                                                                                   |
| --- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A01 | PASS    | Expected branch/HEAD and empty index; root/server/client/RAG, Amendment-first references and current evidence inspected; baseline hash inventory preserves unrelated edits.                                                     |
| A02 | PASS    | test_26_api exact effective registration + OpenAPI: 19 operations, new Folder POST only.                                                                                                                                        |
| A03 | PASS    | test_31 question/JSON/UUID/extra body/query rejection and auth-before-malformed disclosure; safe 422 envelope.                                                                                                                  |
| A04 | PASS    | test_31 actual SQLite two-owner/missing privacy; no retrieval/provider before authorization.                                                                                                                                    |
| A05 | PASS    | test_31 direct/ready filtering; test_27 full owner/direct SQL predicates and immutable scope.                                                                                                                                   |
| A06 | PASS    | test_31 real SQLite 100 accepted/101 exact 409; no search/provider on overflow.                                                                                                                                                 |
| A07 | PASS    | test_31 actual in-memory Qdrant with controlled vectors: one embedding/query, complete MatchAny, global 12; test_28 ranking regressions.                                                                                        |
| A08 | PASS    | test_31 same-name/two-file chunk-7 collision, eight trusted fields; test_30 provenance rejection.                                                                                                                               |
| A09 | PASS    | test_31 empty/no-hit exact Folder fallback and downstream bypass; File fallback regressions.                                                                                                                                    |
| A10 | PASS    | test_31 precommit dependency, provenance, count and overflow errors; test_28 malformed retrieval regressions.                                                                                                                   |
| A11 | PASS    | test_31 native SSE headers/order, postcommit provider/parser error and actual ASGI disconnect; test_10 loopback incremental File delivery/cleanup.                                                                              |
| A12 | PASS    | test_31 real SQLite rename/deleting between resolve/search preserves original name; subsequent request empty. Existing test_27/28 deletion/cleanup snapshot regressions pass. Persistent-store/actual Folder HTTP race NOT RUN. |
| A13 | PASS    | test_10/23/24/25/28/30 regressions plus test_31 real shared preflight through File endpoint; File default/range and exact MatchValue preserved.                                                                                 |
| A14 | PASS    | Generated-route SSR/detail tests pass at new canonical URL, metadata/readiness/Ask. Built-browser/deep-link host acceptance NOT RUN.                                                                                            |
| A15 | PASS    | Seven-route inventory, deleted old route module, legacy valid/invalid URLs neutral not-found, no redirect registration; updated internal href tests pass.                                                                       |
| A16 | NOT RUN | Live browser isolation/reload is Stage 02. All local session/account retirement, generated-route SSR and memory Back/Forward/no-loader tests pass; no browser inference.                                                        |
| A17 | BLOCKED | Exact Unicode string/model identity passes real-SDK MockTransport and deterministic tests. Actual configured-model CountTokens vs Interactions usage parity remains unverified; no provider permission/call.                    |
| A18 | PASS    | test_32 both scopes 99/100/101 against injected 100; invalid/absent/unsupported/failing counts, no guard bypass, exact input and cleanup. test_31 both real routes reject 413 before generation/SSE; unset => safe 502.         |
| A19 | BLOCKED | User approved 413/code/exact safe text during planning; numeric production ceiling and actual compatibility/enforcement evidence remain outstanding. No 12,000 default/private env change.                                      |
| A20 | PASS    | 241 backend tests, 431 client tests, cached Pyright 22 modules, format/lint/typecheck/build and source/diff audit; Stage 01 STOP for human review, no Stage 02 execution.                                                       |
| A21 | NOT RUN | Fresh explicit Stage 02 approval is required; prior Amendment approvals are historical.                                                                                                                                         |
| A22 | NOT RUN | No Docker/build/container/real-store/production-browser operation performed in Stage 01.                                                                                                                                        |
| A23 | NOT RUN | No persistent fixtures or Docker operations; full runtime preservation inventory/cleanup remains Stage 02. Original unrelated repository edits preserved by baseline hash comparison.                                           |
| A24 | PASS    | Scoped implementation/docs and exact original Amendment prompt retained; no migrations, dependency installs, Folder UI/Project work or Git mutations.                                                                           |
| A25 | PASS    | Stage 01 eight-file changed-document ledger below; no silent no-op. Active route/limit/input policy reconciled; criterion IDs retained. Stage 02 actual-evidence reconciliation remains required before VERIFIED.               |

### Review STOP and future runtime prerequisites

**STOP: Stage 01 complete for human code review; Stage 02 has not started.** No Docker operation or live datastore/provider call is authorized by this report. A future reviewed Stage 02 plan must inventory actual retained resources, rebuild only the affected Atlas server image from compatible cache, verify packaged source parity and install/retain the accepted normal canonical container, run controlled two-owner PostgreSQL/Qdrant/actual HTTP/built-SPA acceptance with exact fixture/preservation evidence and approved restored lifecycle states. No database/Qdrant/client/Mongo image rebuild is currently indicated; any additional image rebuild needs separate justification/approval. Numeric token policy and actual counting compatibility remain promotion/VERIFIED blockers; any real count/generation requires explicit separate provider approval. PLAN_01 and PHASE_03 remain BUILDING; Folder UI/chat and Projects remain outside this task.

## Amendment 04 — Stage 01 File Chat folder-structure correction (2026-11-28)

User requested nested source folders instead of `$id.chat.tsx`, explicitly chose to preserve `/drive/file/:id/chat`, reviewed the plan, and authorized implementation. Branch remains `phase-03/plan-01`; no branch/staging/commit operations. Moved the route byte-for-byte to `client/src/routes/drive/file/$id/chat/route.tsx`; the old flat route module is absent. Existing FilePanel, UUID normalization, route declaration, auth/session/SSE ownership and browser URL remain unchanged. TanStack/Vite regenerated the route tree through `bun run build`; no generated types were manually edited. Updated the route-directory inventory test and client AGENTS Section 5 structure. Other instructions/specification contracts remain accurate because the canonical URL and behavior did not change; earlier flat-path statements above describe the original execution and are superseded by this correction.

Executed from client: `bun run build` (582 modules, 1.55 s, exit 0); `bun run test` (431 pass, zero fail, 2,265 expectations, 22 files, 2.38 s); `bun run format:check`, `bun run lint`, `bun run typecheck` (all exit 0). Existing generated-route tests confirm seven canonical URLs, legacy ordinary not-found/no redirect, correct File detail and memory-history matching. Root `git -c core.safecrlf=false diff --check`, UTF-8/LF/final-newline and incremental scope/hash checks passed. Seven changed paths including move endpoints: old/new route modules, generated route tree, router unit test, client AGENTS, CONTEXT and MANUAL. New route hash equals the old route's pre-move hash; every other baseline file is unchanged. Backend tests were not rerun for this client-only structural change. No failed checks, Docker, real-store/provider or browser acceptance operations occurred. Stage 01 remains BUILDING at human review STOP; Stage 02 and token-policy/parity gates remain pending.

## Amendment 04 — Stage 02 token-policy checkpoint (2026-11-29)

Stage 02 was explicitly approved after the reviewed plan. The user selected bounded live provider measurements (at most six counts and two generations, each capped at 128 output tokens) and restoration of the observed starting service states, retaining the eventual accepted new server image/container. Stage 02 is in progress; Amendment acceptance is incomplete and is not VERIFIED. This entry supersedes earlier statements that Stage 02 has not started, without changing their historical evidence. PLAN_01/PHASE_03 remain BUILDING. The original Amendment 04 planning prompt and checkboxes remain unchanged.

Read Amendment first, PHASE/PLAN/current CONTEXT/MANUAL and root/server/client/RAG instructions. Branch phase-03/plan-01, HEAD 8d0496c05122a1b5d15b0ef7fd37bb34fe2127de and empty index confirmed. Private execution evidence is in `%TEMP%/atlas-am04-stage02`; no credentials or full prompts are included in tracked evidence.

### Cached build and packaged verification

- Fresh baseline: four stopped containers (Atlas server 717944e65a30, PostgreSQL 13d42b7c02d1, Qdrant 4c32dc05e90d, unrelated Mongo 39d9c19e6434), five image IDs, five volumes and 82 builder-cache IDs. Historical Amendment 03 cache counts are not the current baseline.
- Retained base image `sha256:a05ec21590838e1893278a1105f672c79298ddb1372684b0f82a4139ac90f343` has offline Hugging Face and Docling models. Its packages differ from local Stage 01: google-genai 3.4.0 versus 2.33.0; FastAPI 0.163.1 versus 0.162.0; SQLAlchemy 2.1.9 versus 2.1.6; Docling 2.150.1 versus 2.143.0. Qdrant client 1.20.0 and FlagEmbedding 1.4.2 match. No package/model download or update was performed. Public SDK interface inspection, packaged tests and bounded live calls establish the relevant compatibility, not identical environments.
- Built only `atlas-server:am04-candidate`, ID `sha256:1d8abd0cf26901331557c75c3b48421e9732702e82efce77a9fb9afc82cfb736`, using the cached base plus current app. All 87 app files match workspace SHA-256 hashes; all base layers and image configuration are preserved. Candidate retained, canonical container not yet replaced/promoted.
- Build command: `docker --context desktop-linux build --pull=false --network=none -f <private temporary Dockerfile> -t atlas-server:am04-candidate server`. Dockerfile uses a local tag pinned and checked against the recorded immutable base, then `COPY app /server/app`. The first attempt used a bare image ID in FROM; BuildKit interpreted it as a registry repository and failed metadata resolution. No image was downloaded; corrected local tag resolved entirely from cache.
- Offline packaged regression: the same 19-module/241-test Stage 01 suite, `docker --context desktop-linux run --rm --network none ... atlas-server:am04-candidate python -m unittest -q ...`. Tests/configuration/deployment files were mounted read-only; app source came from the image. Final **241 tests, 8.420 seconds, OK**. Initial run failed (two failures/69 errors) because the temporary harness omitted configuration/deployment files needed by test_01_constants; fixed mounts and reran. No application changes were required.
- Production client rebuilt from client with `bun run build`: **582 modules, 362 ms, exit 0**. This is build evidence only, not browser acceptance.

### Actual configured-model measurements

Direct private measurement harness uses actual `prompt.build` and shared `input.assemble`, trusted synthetic Source/Citation objects, the configured model `gemini-3.8-flash` and cached SDK 3.4.0. Model/input string are identical between counts and Interactions; no public API guard bypass or production policy assignment occurred. All inputs are synthetic and bounded to 64 KiB UTF-8. Retry attempts zero, each generation stream/client context owned and closed, `stream=True`, `store=False`, max_output_tokens=128. No output text, credential or full input was logged. Six counts and two generations were actually invoked; no additional provider calls are authorized by this record.

| Input                 | Sources | UTF-8 bytes | Repeated count_tokens | Interactions input usage | Output / thought tokens | Count latency seconds | Generation seconds |
| --------------------- | ------- | ----------- | --------------------- | ------------------------ | ----------------------- | --------------------- | ------------------ |
| Small Unicode         | 1       | 1,192       | 248 / 248             | 248                      | 11 / 42                 | 0.389 / 0.165         | 3.031              |
| Representative twelve | 12      | 21,028      | 4,628 / 4,628         | NOT RUN by plan          | NOT RUN                 | 0.207 / 0.154         | NOT RUN            |
| Larger twelve         | 12      | 53,178      | 11,578 / 11,578       | 11,578                   | 11 / 69                 | 0.236 / 0.287         | 4.618              |

Both generation terminal statuses were completed. Repeated counts were stable; actual reported input usage exactly matched preflight on both measured inputs. This establishes observed plain-text compatibility for these inputs/configured model/SDK, not a guarantee for every future model/API revision or source corpus. Monetary charges were not measured. The first harness invocation omitted PYTHONPATH=/server and failed at import before any provider call; corrected and ran once with a durable call ledger. Official documentation consulted: https://aistudio.google.com/docs/tokens and https://aistudio.google.com/api-reference/interactions-api; runtime observations are the evidence of parity.

### Required policy STOP and preservation

The reviewed plan requires an explicit numeric approval after measurements. **Proposed for user decision: 12,000 input tokens**, accommodating the measured 11,578-token larger sample while bounding input; this synthetic sample does not prove a universal production quality/capacity optimum. No ceiling has been approved or configured. Public nonempty Ask remains fail-closed until policy is set. Approved 413/code/text remain unchanged. No additional provider allowance is implicitly granted by numeric approval.

Checkpoint preservation: complete inspect JSON for all four original containers, all five volumes and all networks is byte-equivalent as parsed JSON to the fresh baseline; all containers remain stopped. All five original image IDs retained; six image IDs now exist including candidate. All 82 original builder-cache IDs retained, 86 current, zero missing. All 383 preexisting nonignored repository files were hash-unchanged before these two evidence-document appends. No datastore connection, fixture insertion, migration, server promotion, existing-container start/replacement, browser or actual application HTTP acceptance has occurred. Datastore content equality is NOT claimed from resource inspection; real-store inventories/acceptance remain ahead.

A01-A25 interim reconciliation: A01/A20 have fresh branch/package/build evidence; A17 observed parity PASS only for measured inputs; A19 remains BLOCKED on numeric approval and runtime enforcement; A21 explicit Stage 02 authorization PASS; A22 partial (build/source/package done, canonical installation and actual HTTP/browser remain NOT RUN); A23 checkpoint Docker/resource preservation PASS only, real-store baseline/fixture cleanup NOT RUN. All prior local-only results remain qualified as Stage 01 evidence. A16 and remaining real-store/HTTP/browser boundaries are NOT RUN. No whole-Amendment VERIFIED claim. All eight required instruction/specification/evidence documents must still be reconciled against final acceptance; this intermediate checkpoint changes only CONTEXT/MANUAL and does not satisfy that final documentation gate.

## Amendment 04 — Stage 02 runtime acceptance and preservation failure (2026-11-29)

**Final status: IMPLEMENTED, not VERIFIED.** User approved Stage 02 and subsequently explicitly selected “Keep it 12000 as default. You can also add it to the .env file. Continue”. The code, runtime and token-policy gates passed; A23 literal Docker network preservation failed. No exception has been approved. PLAN_01/PHASE_03 remain BUILDING; Folder composer/chat and Projects remain PENDING. This entry supersedes the intermediate policy STOP above without rewriting historical evidence or the planning-owned Amendment prompt/checkboxes.

### Approved policy and final image

`server/app/schemas/constants.py` now defaults GEMINI_MAX_INPUT_TOKENS to positive 12000; Compose uses `${GEMINI_MAX_INPUT_TOKENS:-12000}`; server/.env.example and the private ignored server/.env set 12000. Blank/absent overrides use the default. Updated tests/test_31_folder_ask.py and test_32_input_budget.py verify default enforcement and 12001 rejection with no generation. Exact preflight string/model, sanitized count errors and HTTP 413 GENERATION_INPUT_LIMIT_EXCEEDED with “This question requires more source context than Atlas supports.” remain. Input is never clipped; output budget is independent.

Rebuilt only Atlas server offline from retained base `sha256:a05ec21590838e1893278a1105f672c79298ddb1372684b0f82a4139ac90f343`, using the same source-copy build procedure recorded above. Final image `sha256:1c7266126092325ef607ec32ec59f7a6114a6328f31a7db39f2900dd8c33e47c` supersedes the intermediate pre-policy candidate; tagged atlas-server:am04-candidate and atlas-server:latest. All 87 application hashes match workspace, base layers/config retained. Normal retained atlas-server-1 container `09733184b49a7c0a31a1fb1274232f07ecc4050f88f1af8f27860cb936cd8b7b` runs that image, normal uvicorn command, approved env12000 and no acceptance-only mounts. This was a cached source-copy rebuild, not a dependency/model refresh. Dependency differences and configured-model measurements are recorded in the preceding checkpoint. The six count/two capped-generation allowance is exhausted; no further live provider calls were made after policy approval.

### Executed checks and evidence boundaries

- Local policy suite: `python -m unittest -q tests.test_01_constants tests.test_31_folder_ask tests.test_32_input_budget` from server using .venv Python: 35 tests, 1.790 s, OK. Cached Pyright on the three changed Python modules: zero errors. Initial wrong-working-directory invocation failed imports; corrected before rerun.
- Final image, offline/read-only mounted test/config files, same 19-module backend regression suite as Stage 01: **241 tests, 10.414 s, OK** (`packaged-policy-tests.log`). App source came from the image. Full ingestion/OCR suite was not rerun.
- Client: `bun run test`: **431 pass, zero fail, 2265 expectations, 22 files**; format:check, lint and typecheck passed. Production `bun run build`: 582 modules, 362 ms. Nested route source remains `src/routes/drive/file/$id/chat/route.tsx`; seven SPA routes, no legacy alias. Client AGENTS formatting was checked again after documentation edits.
- Canonical server actual HTTP, real PostgreSQL/Qdrant and cached BGE-M3: **169 assertions passed**, private http04.py/http-result.json. Two owners; auth-before-validation, missing/foreign privacy, strict question-only request, direct/ready-only complete 100 and safe 101 overflow, MatchAny global12, canonical collision attribution, exact empty/no-hit fallbacks, precommit failures, native SSE terminal rules, disconnect cleanup, request-start rename/deleting and Qdrant removal races; File exact MatchValue/default5/range1–20 regression. One-embedding structure is covered by source/local tests; HTTP observed one filtered query, not a separate embedding invocation counter.
- HTTP runtime provider boundary was deterministic: temporary external instrumentation replaced SDK count/generation responses while retaining actual GeminiFlashProvider preflight/stream, application routers and stores. Both scopes tested counts11999/12000/12001 and count failures. This proves enforcement/lifecycle, not live Gemini generation over fixture documents. The earlier separately bounded live measurements establish only observed sample parity (248 and11578 input tokens), not a universal API guarantee or monetary cost.
- Built-SPA local Chrome/Playwright: **36 assertions passed**, browser04.cjs/browser-result.json. Actual auth/current-user, metadata and Ask API; canonical direct/reload/UUID normalization, readiness, trusted citations/escaping, 413/error/fallback display, folder Back/listing/history without replay, legacy valid/invalid ordinary not-found without redirect or loader, owner isolation, route/unmount and public same-tab logout/account-switch retirement. Zero page errors. Asset/API404s do not return the SPA shell. Cross-tab logout synchronization and browser metadata editing were not verified; neither was implemented by this task.
- Normal final container, without instrumentation: **12 checks passed**, normal04.py/normal-result.json: health/real stores,19 operations, actual no-hit/empty Folder and File fallbacks,401, correct image/command/env/no acceptance mounts and source parity. No provider call was needed for these fallbacks.

Private evidence remains `%TEMP%/atlas-am04-stage02`; credentials, full inputs, browser seed, dumps, tokens and complete Docker environment inspections are not tracked. Temporary scripts are execution evidence, not a newly supported repository test harness. Reproducibility boundaries and sequence are in MANUAL.

### Failures and corrections

Earlier build metadata resolution, omitted packaged configuration mounts and missing provider-harness PYTHONPATH failures are preserved in the checkpoint above. Additional acceptance-harness corrections: API capture initially assumed localhost instead of127.0.0.1; listing assertion ran before async render; cross-tab logout synchronization was incorrectly assumed, timed out and was replaced with the existing public same-tab Back-to-Folder/logout flow; one PowerShell quoting edit failed before execution; one script edit read UTF-8 using the wrong encoding and corrupted an ellipsis selector, corrected to a stable selector; an asset404 HTML error page was incorrectly treated as SPA fallback, corrected to assert404 and absence of the SPA root. No product changes were needed for those corrections. One documentation correction invoked Python from client with a root-relative executable path and did not run; rerun from repository root. The private preservation report reused a network-difference variable in its HostConfig serialization field; corrected from saved before/after inspections without changing the literal network failure. No failed check has been relabelled as a pass.

### Exact fixture cleanup, restoration and preservation

Private preledger: two synthetic owners, ten folders,212 files,22 Qdrant points, with absence verified before insertion. Cleanup removed only ledger UUIDs/points, checked owner/no-session conditions, and confirmed absence. All canonical PostgreSQL rows and revision0002_drive match the baseline; full pg_dump schema/data and global roles match after normalizing only random restrict/unrestrict and dump timestamp comments. Full Qdrant collections/config/payload schemas/aliases/points/payload/vectors match. Evidence: cleanup-result.json, postgres-preservation.json and full private before/after snapshots.

Existing PostgreSQL/Qdrant containers were started without recreation; Mongo remained untouched. Final server/PG/Qdrant were stopped to restore all four observed initial stopped states. New normal server image/container retained. Other container IDs/config/mounts/images unchanged; five volume inspections equal; all five original image IDs retained (six final IDs); all82 original builder-cache IDs retained (87 final IDs). Only approved server replacement/image/automatic hostname/Compose hashes/env12000 differ, plus equivalent Docker default HostConfig null versus empty/false serialization.

**A23 FAIL:** built-in Docker `bridge` ID changed from `4a3df1b8aa53461b9f7bc047608d77432161e973224e1ad86af4950b206e6f5e` (created2026-11-29T14:06:45.048637785Z) to `33a7198d6cdec35da99863afdc3e75ec206a9b10743533251f1b259f0e4b6f99` (created2026-11-29T15:18:22.212686642Z). All other network fields/configuration and Atlas network match. Cause is unestablished. No network removal/prune was issued. Literal identity preservation FAILED; user has not explicitly accepted an exception. This is independent of successful datastore cleanup. Do not attempt to recreate an obsolete network identity or infer an exception from “Continue”.

### Final Requirement 11 reconciliation ledger

All eight named documents were inspected and updated; no silent no-op. Active contracts agree on `/drive/file/:id/chat`, legacy removal without redirect,19 API operations/seven SPA routes, Folder global12/max100, File default5/range1–20, approved12000 default and IMPLEMENTED pending preservation. Historical checkpoint entries retain their dated state.

| Inspected file              | Changed sections / contract                                                                                                                 | Implementation/runtime evidence and final state                                                                                         |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| AGENTS.md                   | Sections1/2 current File/Folder and Amendment maturity; Section4 scope architecture/search; Section7 citation/limit policy                  | HTTP169/browser36/source; Amendment IMPLEMENTED, A23 open; PHASE/PLAN BUILDING                                                          |
| server/AGENTS.md            | Current Amendment04 snapshot, Folder serialization, token policy/resource decision and SSE/API limits                                       | Actual Folder/File HTTP, packaged241 and normal12; runtime passed, preservation open                                                    |
| client/AGENTS.md            | Current route/API maturity, route inventory, nested source path and deferred Folder UI                                                      | Built-SPA36, seven-route tests; only canonical File chat; preservation open                                                             |
| .agents/skills/rag/SKILL.md | Maturity/filtering/grounding/native SSE/limit decision rows and shared input-preflight section                                              | Real retrieval, trusted eight-field citations and exact-input guard; approved12000/sample parity qualifications; no broader RAG rewrite |
| PHASE_03_PLAN_01.md         | Current Amendment04 block, resource/error decisions, current workstreams, AC-06, retained AC-14 removal contract, Sections9/12/dependencies | API/File route runtime passed; A23 open; all21 criterion IDs retained; Folder composer/chat and full integration remain PENDING         |
| PHASE_03.md                 | Current progress/product maturity, policy snapshot and retained AC-02 removal contract                                                      | All19 criterion IDs retained; PHASE BUILDING, Projects PENDING                                                                          |
| PHASE_03_PLAN_01_CONTEXT.md | This chronological execution/failure/preservation/criterion/reconciliation entry                                                            | Actual results and limitations; no inferred verification                                                                                |
| PHASE_03_PLAN_01_MANUAL.md  | Final Stage02 reproduction/evidence/status entry                                                                                            | Explicit private harness requirements, cleanup and unresolved A23; no automatic permission for rerun                                    |

### Final Amendment acceptance ledger

| Gate | Result | Observable evidence / limitation                                                                                                 |
| ---- | ------ | -------------------------------------------------------------------------------------------------------------------------------- |
| A01  | PASS   | Expected branch/HEAD, empty index, applicable contracts inspected; baseline file hashes protect prior edits                      |
| A02  | PASS   | Packaged and actual normal OpenAPI inventory19; only new Folder Ask operation                                                    |
| A03  | PASS   | Local/HTTP authenticated UUID/question-only/trim/invalid/extra validation                                                        |
| A04  | PASS   | Real two-owner indistinguishable404 and no unauthorized downstream calls                                                         |
| A05  | PASS   | Real direct owned-ready scope excludes root/child/sibling/foreign/nonready                                                       |
| A06  | PASS   | 100 accepted;101 safe409 before query/provider; complete immutable scope                                                         |
| A07  | PASS   | Actual MatchAny/global12 query; source/local one-embedding and no public selector                                                |
| A08  | PASS   | Trusted canonical snapshot names, duplicate chunk7 across files, exact eight-field citations                                     |
| A09  | PASS   | Actual empty/no-hit exact Folder fallback, citations[], one done; provider bypass                                                |
| A10  | PASS   | Safe actual pre-stream validation/dependency/provenance errors; deterministic injected failures                                  |
| A11  | PASS   | Native HTTP SSE order, postcommit terminal error, cancellation/resource closure                                                  |
| A12  | PASS   | Real rename/deleting/point-removal request-start races; subsequent scope exclusion                                               |
| A13  | PASS   | File exact filter/default5/range1–20/auth/fallback/citations/cleanup regressions                                                 |
| A14  | PASS   | Production canonical deep-link/reload/File metadata/readiness/Ask                                                                |
| A15  | PASS   | Generated route absent; real legacy404/no redirect/loader; updated listing links                                                 |
| A16  | PASS   | Browser navigation/history/account-switch/public same-tab logout retirement; cross-tab synchronization not claimed               |
| A17  | PASS   | Shared exact model/string tests and bounded configured-model sample counts/usage parity; qualifications above                    |
| A18  | PASS   | Both scopes below/equal/above12000, failed counts, no generation/SSE on overflow; deterministic SDK boundary                     |
| A19  | PASS   | Explicit user12000/default/private.env approval; approved413/code/text and measured compatible samples                           |
| A20  | PASS   | Stage01 local gates and human review honored; final policy/local/packaged/client checks recorded                                 |
| A21  | PASS   | Separate reviewed Stage02 approval and bounded provider/fixture/browser/restoration authorization                                |
| A22  | PASS   | New source-matched cached image; canonical actual-store HTTP169, browser36 and normal final12                                    |
| A23  | FAIL   | Exact stores/fixtures/resources/images/cache pass; literal built-in bridge identity changed, cause unknown, exception unapproved |
| A24  | PASS   | Scoped source/policy/docs; historical failures preserved; no migration/install/future UI/Project/Git mutation                    |
| A25  | PASS   | Eight-file reconciliation above; active contracts/statuses agree; planning prompt intentionally unchanged                        |

No further provider or datastore operation is needed to close documentation. Amendment04 cannot become VERIFIED until the failed preservation gate is resolved or the user explicitly accepts the identified exception. No commits, staging, pushes or branch operations were performed.

Final documentation/source audit executed after reconciliation: client `bun run format:check` passed; root `git -c core.safecrlf=false diff --check` passed. All13 Stage02 changed baseline files decode UTF-8 without BOM, use LF/final newline; three changed Python modules parse successfully. All370 other baseline file hashes, including the original Amendment04 prompt, are unchanged. PLAN21/PHASE19 acceptance-ID sets match exactly; expected branch/empty index and private.env ignored/default12000 confirmed. Narrow active-document stale-runtime/unapproved-policy search found no remaining contradiction (matches describing runtime passed with an open exception are intentional). Private final-source-audit.json lists13 paths: root/client/server AGENTS, RAG skill, Compose, PHASE, PLAN, CONTEXT, MANUAL, server/.env.example, schema constants and tests31/32; ignored private server/.env is additional. No client application source changed during Stage02.

## Amendment 04 — Final verification closure with accepted preservation exception (2026-11-29)

**Amendment 04: VERIFIED with a documented default-bridge preservation exception. PLAN_01/PHASE_03 remain BUILDING.** The user explicitly delegated the verification decision (“It is up to you to consider the amendment verified or not”), reviewed the closure plan and instructed “Implement the plan.” This authorizes the focused exception disposition and documentation closure. It does not authorize relabelling a failed literal comparison as a pass. The original planning-owned Amendment04 prompt/checklist remains unchanged as required by the approved plan.

### Bridge assessment and accepted exception

Docker's built-in network named bridge has an internal identifier separate from Atlas's named network atlas. Read-only full inspections establish that the server, PostgreSQL and Qdrant used only atlas before and after Stage02, while unrelated Mongo uses lightning. The full atlas network inspection, including ID `ccb55c0061005cc3d98117514acd0fea679533d28c455515014bfe458a989217`, matches the original baseline. No application dependency on the built-in bridge was found in Compose or container network configuration.

The previously recorded built-in bridge ID/creation change remains literal FAILED preservation evidence. During final read-only review, its identity changed again: `33a7198d6cdec35da99863afdc3e75ec206a9b10743533251f1b259f0e4b6f99` /2026-11-29T15:18:22.212686642Z became `5cc79b2fddcb4e4841382787e53adfe9f0a215c9b930580789107549682bd454` /2026-11-29T15:49:18.044306338Z. All other fields/configuration match. Cause remains unestablished; a Docker daemon restart is not asserted. No network recreation/removal/prune or configuration repair was performed. Technical assessment: no observed effect on Atlas, whose separate network and completed runtime checks are intact. Accept only this built-in bridge identity/timestamp discrepancy under the user's delegated judgment and approved closure plan. This exception does not cover configuration changes, missing resources, data loss or future unrelated preservation failures.

Docker reference explaining default versus user-defined bridge networks: https://docs.docker.com/engine/network/drivers/bridge/ ; Compose networking: https://docs.docker.com/compose/how-tos/networking/ . Local inspections, not documentation alone, establish Atlas's actual network membership.

### Final read-only review and corrections

- Correct branch phase-03/plan-01; no Git mutations. Source baseline and final acceptance evidence reviewed. Existing functional evidence remains241 packaged backend tests,431 client tests,169 actual HTTP assertions,36 production-browser assertions and12 normal-final-container checks. These were not rerun or represented as fresh application execution during documentation closure.
- Read-only Docker inspection confirmed the retained normal container/image/source acceptance identity, normal configuration/no mounts, all four original stopped lifecycle states, exact atlas network and equivalent default DNS serialization. DNS/DnsOptions/DnsSearch may serialize null versus[] without setting a DNS override; this equivalence was already recorded during Stage02.
- Complete `docker --context desktop-linux image ls -a --no-trunc` and direct image inspection confirm all five original image IDs retained, six current IDs. All five original full volume inspections equal, all82 original cache IDs retained,87 current IDs. Detailed private closure-resource-review.json records the result and bridge exception without credentials.
- Initial read-only Docker inspection was blocked by sandbox access to private Docker context metadata; rerun with the read-only escalation succeeded. No automatic approval review rejected an operation.
- One initial review assertion used image ls without -a and falsely reported the untagged original image sha256:27baf030759b5e88699997d073231d56293382c2dfd185fd6424144e0f2a75da missing. Direct inspect and complete -a inventory confirmed it exists; no image restoration was needed. Strict raw comparisons also failed for null/empty DNS serialization and the newly observed bridge identity. Corrected review accounts explicitly for those recorded differences; the literal bridge comparison remains FAILED.
- Earlier full PostgreSQL/schema/global-role and Qdrant/config/index/point/payload/vector/alias equality, exact fixture absence, native HTTP/browser/source parity reports were individually reread. No fresh database/provider call, Docker build/start/stop/recreate or fixture mutation was performed. The six-count/two-generation provider allowance remains consumed.

### Final A01–A25 disposition

This ledger supersedes the earlier unresolved gate disposition, preserving its chronology. PASS means the executed evidence covers the criterion within its recorded limitations. A23 is an accepted exception, not a passed literal network identity comparison.

| Gate | Final disposition                                             | Reviewed evidence                                                                                                                                                       |
| ---- | ------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A01  | PASS                                                          | Expected checkout/contracts, empty index and preserved baseline edits                                                                                                   |
| A02  | PASS                                                          | Exactly19 operations including public Folder Ask                                                                                                                        |
| A03  | PASS                                                          | Strict authenticated UUID/question-only request validation                                                                                                              |
| A04  | PASS                                                          | Two-owner privacy and authorization before downstream work                                                                                                              |
| A05  | PASS                                                          | Complete direct owned-ready canonical source snapshot                                                                                                                   |
| A06  | PASS                                                          | 100 accepted/101 safe409 without truncation                                                                                                                             |
| A07  | PASS                                                          | Authorized MatchAny/global12; one embedding covered by source/local tests                                                                                               |
| A08  | PASS                                                          | Canonical trusted eight-field cross-file citation attribution                                                                                                           |
| A09  | PASS                                                          | Exact empty/no-hit Folder fallback and provider bypass                                                                                                                  |
| A10  | PASS                                                          | Sanitized pre-stream dependency/validation/provenance failures                                                                                                          |
| A11  | PASS                                                          | Actual native SSE terminal order, error and disconnect cleanup                                                                                                          |
| A12  | PASS                                                          | Real request-start rename/deleting/point-removal snapshot races                                                                                                         |
| A13  | PASS                                                          | File exact filter/default5/range1–20 and lifecycle regressions                                                                                                          |
| A14  | PASS                                                          | Production canonical File deep link/reload/metadata/readiness/Ask                                                                                                       |
| A15  | PASS                                                          | Old File route absent; normal not-found/no alias/redirect                                                                                                               |
| A16  | PASS                                                          | Browser history/route/unmount/account/public same-tab logout isolation; no cross-tab synchronization claim                                                              |
| A17  | PASS                                                          | Exact model/string preflight; bounded live sample parity with recorded qualifications                                                                                   |
| A18  | PASS                                                          | Both scopes below/equal/above12000, invalid/failed counts, no generation on excess                                                                                      |
| A19  | PASS                                                          | Explicit12000 default/private.env and safe413 policy approval                                                                                                           |
| A20  | PASS                                                          | Local checks and human Stage01 review STOP honored                                                                                                                      |
| A21  | PASS                                                          | Separate Stage02/runtime/provider/fixture/browser authorization                                                                                                         |
| A22  | PASS                                                          | Rebuilt source-matched cached image, HTTP169/browser36/normal12                                                                                                         |
| A23  | Accepted exception; literal bridge identity comparison FAILED | Exact stores/fixtures/images/volumes/cache preserved; unchanged separate Atlas network; only built-in bridge ID/creation exception accepted under approved closure plan |
| A24  | PASS                                                          | Scoped code/docs, failures preserved, no future Folder UI/Project/migration/Git work                                                                                    |
| A25  | PASS                                                          | Eight-document current-state reconciliation and final consistency audit                                                                                                 |

### Closure documentation reconciliation

| Inspected/updated document | Closure changes and retained contracts                                                                                                                       |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Root AGENTS.md             | Current product/maturity/architecture/search/citation summaries now VERIFIED with accepted exception; historical Phase01/02 preserved                        |
| server/AGENTS.md           | Current server/Folder serialization and Amendment04 snapshot verified with exception; endpoint/strict question/global12/max100/File5/token12000 unchanged    |
| client/AGENTS.md           | Current File-route maturity/inventory verified with exception; nested canonical route/legacy removal/auth isolation retained; Folder UI deferred             |
| RAG SKILL.md               | Current maturity/filtering/grounding/SSE/decision/preflight summaries verified with exception; same trusted citations/exact input/sample-parity limitations  |
| PHASE_03_PLAN_01.md        | Current Amendment/workstreams/resource-policy summaries closed with exception; PLAN BUILDING;21 AC identifiers and remaining Folder UI/full closure retained |
| PHASE_03.md                | Current Amendment/API/File progress closed with exception; PHASE BUILDING;19 AC identifiers and Projects/Folder UI pending retained                          |
| CONTEXT                    | This appended authorization/assessment/read-only evidence/failure/25-gate/8-document closure ledger; prior failures and unresolved checkpoints preserved     |
| MANUAL                     | Appended final evidence review, accepted-exception scope and reproducible read-only review commands; prior execution procedures preserved                    |

No application/API/type/deployment configuration changed in this closure. No further runtime replay is warranted for documentation-only changes. The retained normal image/container and stopped states remain; only the current Amendment maturity changes. All original prompt bytes and unrelated user changes are preserved.

Final closure audit executed: client `bun run format:check` and root `git -c core.safecrlf=false diff --check` passed. All eight documentation updates reconciled;24 PASS gates plus A23 accepted exception recorded, original literal FAILED comparison retained. UTF-8/no-BOM/LF/final-newline checks passed, PLAN21/PHASE19 criterion identifiers and BUILDING statuses preserved, original Amendment04 bytes unchanged, all370 other Stage02 baseline files byte-preserved. Correct branch and empty index confirmed. Private closure-document-audit.json and closure-resource-review.json hold final review results. No application/runtime/provider re-execution or resource mutations occurred in this documentation closure.

## Amendment 04 — Authorized checklist reconciliation (2026-11-30)

User explicitly requested that all Amendment04 checklist items be checked and approved the focused plan with “Implement the plan.” Updated the Amendment document's status to VERIFIED with its documented default-bridge preservation exception, linked final verification evidence, and marked A01–A25 checked. A23 explicitly retains the accepted ID/creation-time exception, literal FAILED comparison and unestablished cause. All24 other gates retain their recorded PASS disposition. This independently authorized prompt revision supersedes prior instructions to preserve the amendment's status/checklist unchanged; historical execution entries remain untouched. Original planning-time instructions otherwise remain intact, with a note distinguishing them from final approved policy/evidence.

Documentation-only validation: exactly25 checked criteria, zero unchecked criteria and unchanged A01–A25 identifiers confirmed; UTF-8/LF/final-newline checks and root git diff --check passed. Only the Amendment, CONTEXT and MANUAL were edited for this revision. No new application tests, provider/runtime/Docker/datastore operations, commits, staging, pushes or branch operations. PLAN_01/PHASE_03 remain BUILDING; Amendment04 remains VERIFIED with its accepted preservation exception.

## Amendment 05 — 2026-11-30 — Stage 01

### Authorization, checkout and implementation boundary

- User approved the revised folder-based routing/client-conventions plan and explicitly authorized “Yes, implemenmt Stage 01”. Local implementation/checks/documentation only; Stage 02 remains unapproved/NOT RUN.
- Branch `phase-03/plan-01`; HEAD `e18042f40cf0ffdf9913b6fac0f33859b9aff770`; staged index empty. Initial worktree: only supplied untracked Amendment 05. Its instructions/criteria are preserved; only its execution-status sentence is aligned to BUILDING. No staging/commits/pushes/branch operations, subagents, Docker calls, persistent datastore changes, migrations, browser runs or live provider calls.
- Inspected Amendment first, PHASE/PLAN/latest CONTEXT/MANUAL, root/server/client AGENTS and RAG skill, Amendment04 final closure and actual routing/auth/Ask/folder source/tests. Backend contracts remain19 operations, strict Folder question-only, global12/max100/input12000, File default5/range1–20. No backend mismatch found.
- Source baseline:384 Git-listed tracked/nonignored files hashed privately before edits, in machine-temp `atlas-am05-stage01-3pnwxj4w/baseline.json`. An earlier slow filesystem enumeration was interrupted without mutation and replaced by Git-listed hashing. Private .env contents were not copied into evidence.
- Folder Chat capability IMPLEMENTED locally; Amendment05/PLAN_01/PHASE_03 BUILDING. Historical provider qualifications and Amendment04 literal FAILED bridge comparison/accepted exception remain untouched. Corrected active client wording that incorrectly called the completed File route migration pending.

### Contracts and ownership explain-back

1. DriveWorkspace renders the new composer after canonical folder contents only: no root/error/loading/invalid composer. RHF/Zod validates/trims; a synchronous form lock prevents duplicates. The browser page creates a handoff and navigates, never posts Ask. Failed/superseded navigation discards only its own entry and preserves the draft; failed chat submissions also retain drafts.
2. Drive's provider owns a factory-created single-slot memory-only broker, exact folder UUID and existing authenticated owner/session lease. No question enters URL/search/history state/storage/cookies/Zustand/Query caches. The expected folder-to-chat transition makes the entry available; identity-based consume is atomic and destructive.
3. `routes/drive/$id_/chat/route.tsx` follows the agreed directory-based File Chat pattern. TanStack's trailing underscore makes it an independent sibling, avoiding nested folder-browser rendering. Generated exclusively by Vite:8 canonical SPA routes; obsolete File route remains absent. Routes normalize parameters and compose components only.
4. Destination uses the canonical folder query, shows the transferred question before posting, and consumes after render in a cancellable activation microtask. Simulated setup/cleanup/setup cancels the first start; the surviving activation consumes once. Real departures/auth boundaries clear pending state, abort readers and cannot resurrect consumed text. Workspace keys include session, owner, folder and history-entry key.
5. Services own visit-local independent exchanges and transport subscription; hooks own React/form/navigation coordination. One active request; previous exchanges never enter later request bodies. Shared AskSession adds a typed File/Folder target; string scope remains the existing File-only compatibility form. Existing browser File body and backend optional-top-k semantics are unchanged.
6. Native fetch/ReadableStream/parser/citation validation/error semantics are reused. Trusted citations publish only after valid citations/done/exhaustion; partial/error/malformed/double-done fails safely. Each exchange owns its sources. Current-lease/version guards suppress late deltas/citations/denials; Ask404 hides cached metadata/exchanges. Same-owner credential refresh retains existing auth semantics without POST replay.
7. Existing aliases, named interfaces/literal types, component/hook declarations, named hook actions, PascalCase components/lowercase hook/service domains and Tailwind/shadcn presentation retained. No new dependency, lockfile, backend application/configuration, deployment or retrieval-policy changes.

### Exact changed/new inventory

The following inventory includes29 intended content changes (14 new client files,6 existing client edits,8 mandatory documentation edits and the supplied Amendment's status sentence). New client files were absent from the baseline; the Amendment was already untracked and is preserved except for that authorized status alignment.

- `.agents/skills/rag/SKILL.md`
- `AGENTS.md`
- `client/AGENTS.md`
- `client/src/components/Ask/FolderChat.tsx`
- `client/src/components/Ask/FolderComposer.tsx`
- `client/src/components/Ask/QuestionComposer.tsx`
- `client/src/components/Drive/DriveWorkspace.tsx`
- `client/src/components/Folder/FolderChatPanel.tsx`
- `client/src/hooks/ask/useFolderChat.ts`
- `client/src/hooks/ask/useFolderHandoff.ts`
- `client/src/hooks/ask/useFolderQuestion.ts`
- `client/src/hooks/ask/useQuestion.ts`
- `client/src/providers/ask/folderAskProvider.tsx`
- `client/src/routeTree.gen.ts`
- `client/src/routes/drive/$id_/chat/route.tsx`
- `client/src/routes/drive/route.tsx`
- `client/src/services/ask/askSession.ts`
- `client/src/services/ask/folderChat.ts`
- `client/src/services/ask/handoff.ts`
- `client/tests/unit/ask/folderChat.test.ts`
- `client/tests/unit/ask/folderForms.test.tsx`
- `client/tests/unit/folder/presentation.test.tsx`
- `client/tests/unit/router.test.tsx`
- `prompts/PHASE_03/PHASE_03.md`
- `prompts/PHASE_03/PLAN_01/AMENDMENTS/05_FOLDER_CHAT_AND_PLAN_ACCEPTANCE.md`
- `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01.md`
- `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01_CONTEXT.md`
- `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01_MANUAL.md`
- `server/AGENTS.md`

### Executed local commands, failures and corrections

| Command / boundary                                                                                                  | Actual result                                                                                                                                                                                                                  |
| ------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Root Git branch/HEAD/status/index and targeted instruction/source/test reads                                        | Expected branch/HEAD and empty index. Some guessed filenames/PowerShell globs failed and were corrected to actual names; no source decision relies on failed reads.                                                            |
| Initial client `bun run build`                                                                                      | PASS exit0; generated route via installed plugin,595modules/1.78s.                                                                                                                                                             |
| Initial `bun run typecheck`; `bun run lint`                                                                         | Typecheck PASS; lint FAIL exit1 on refs rule/RHF handler creation during render. Moved invocation behind a named event callback; no suppression.                                                                               |
| Scoped `bun --bun prettier --write` on changed/new client TS/TSX, excluding generated routing                       | PASS on each invocation; no unrelated sweep.                                                                                                                                                                                   |
| `bun test tests/unit/ask/folderChat.test.ts tests/unit/router.test.tsx tests/unit/folder/presentation.test.tsx`     | Initial88PASS/1FAIL: SSR navigate is intentionally inert. Fixed fixture to actual memory-history loading/resolved-location lifecycle; no browser globals or browser claim.                                                     |
| Intermediate focused retries                                                                                        | One Python edit had wrong client-relative cwd and made no changes; one client-mode memory-router attempt failed on missing window. Corrected to server-mode history loading. Focused service suite then29PASS/117expectations. |
| UTF-8 correction                                                                                                    | Windows default-encoding read mangled accented test text; restored it and used explicit UTF-8 thereafter. Fragmented UTF-8 test passes; final audit checks changed files.                                                      |
| `bun test tests/unit/ask/folderForms.test.tsx tests/unit/ask/folderChat.test.ts`                                    | PASS exit0;35tests/139expectations/436ms, including real RHF/Zod draft/duplicate and navigation-failure hooks.                                                                                                                 |
| Client `bun run test`                                                                                               | PASS exit0;475tests/0FAIL/2442expectations/24files/2.25s, including all File/Drive/auth regressions and new chat SSR checks.                                                                                                   |
| Client `bun run format:check`, `bun run lint`, `bun run typecheck`                                                  | Each PASS exit0 after corrections. Documentation formatting checked again at closure.                                                                                                                                          |
| Final application `bun run build`                                                                                   | PASS exit0;595modules/1.52s. Static dist exists; not production-browser acceptance.                                                                                                                                            |
| Server `.venv/Scripts/python.exe -m unittest tests.test_26_api tests.test_31_folder_ask tests.test_32_input_budget` | Initial import FAIL exit1: blank PG connection settings; no tests/datastore operations ran.                                                                                                                                    |
| Same three-module suite, process-only unused synthetic PG settings                                                  | PASS exit0;21tests/2.338s/OK. Isolated ASGI/SQLite/provider doubles, no real PG/Qdrant/provider. Installed httpx deprecation warning retained; no dependency changes. Exact bootstrap in MANUAL.                               |
| Protected RAG documentation                                                                                         | Initial sandbox write denied; explicitly authorized single-file escalation succeeded. No automatic-review rejection remains.                                                                                                   |
| First combined evidence-write command                                                                               | Windows process command-length limit rejected it before execution; split into smaller commands, no partial write from the rejected command.                                                                                    |

No mounted DOM/StrictMode effects, real refresh/history hosting, cross-tab synchronization, packaged-image parity, live-store/browser streaming, new model evaluation or Gemini count/generation is claimed. Effect replay is a deterministic service-lifetime simulation; actual browser acceptance remains Stage02.

### Amendment A01–A30 ledger

PASS means the stated executed local boundary only, never runtime verification. NOT RUN retains mandatory remaining coverage even when local seams pass.

| ID  | Stage01 disposition | Evidence / remaining boundary                                                                                                      |
| --- | ------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| A01 | PASS                | Actual branch/index/baseline, eight-document inspection, source/contracts/tests and preserved supplied instructions.               |
| A02 | PASS                | Actual generated-router tests:8 canonical paths/sibling chat/no legacy; freshly executed test_26_api:19 operations.                |
| A03 | PASS                | Presentation tests:bottom placement, absent root/error/loading/unavailable composers; production rendering A25 pending.            |
| A04 | PASS                | Full local folder/file/dialog/query/auth regressions; actual browser management A25 pending.                                       |
| A05 | PASS                | RHF/Zod blank/trim/draft/duplicate tests; native labels/buttons, no scope selectors.                                               |
| A06 | PASS                | Single-slot lease/folder/identity/transition tests; no history text. Runtime account journey A26 pending.                          |
| A07 | PASS                | Question snapshot before exactly one intercepted POST; click/paint/real HTTP observation A25 pending.                              |
| A08 | NOT RUN             | Simulated setup-cleanup-setup/concurrent/remount tests pass; actual mounted React StrictMode/browser pending.                      |
| A09 | NOT RUN             | Route/SSR idle and memory-history tests pass; real reload/Back/Forward/auth restoration pending.                                   |
| A10 | PASS                | Independent-question bodies and per-exchange sources tested; runtime follow-up flow A25 pending.                                   |
| A11 | PASS                | One File/Folder native transport; body/parser/cleanup regressions pass.                                                            |
| A12 | PASS                | Shared eight-field validation/colliding chunk indexes/escaped names and completion-only citations local; real API/browser pending. |
| A13 | PASS                | Exact Folder fallback/structured409/413 fixtures and isolated backend budget tests; real-store limits A23 pending.                 |
| A14 | PASS                | HTTP401/404/409/413/502/503 and malformed/terminal/EOF/double-done remain failures without citations.                              |
| A15 | NOT RUN             | Local route/logout/owner/session/read-cancel/late-denial checks pass; mounted production transitions pending.                      |
| A16 | PASS                | Full File/Drive/auth local suite and isolated test_26/31/32; runtime A24/A25 pending.                                              |
| A17 | PASS                | 475tests and format/lint/typecheck/build pass.                                                                                     |
| A18 | PASS                | Intended scope/generated routing plus final integrity review recorded below.                                                       |
| A19 | PASS                | Complete21-ID PLAN matrix and remaining Stage02 actions below.                                                                     |
| A20 | PASS                | Local implementation/evidence/approval package complete; delivery ends at mandatory review STOP.                                   |
| A21 | NOT RUN             | Stage02 permission/current Docker/store baseline absent.                                                                           |
| A22 | NOT RUN             | Retained immutable package/normal-container/source/config parity requires fresh check.                                             |
| A23 | NOT RUN             | Fresh two-owner realPG/Qdrant/authenticated HTTP direct scope/global12/100–101/12000 pending.                                      |
| A24 | NOT RUN             | Packaged File/grounding/disconnect/deletion/rename/cleanup-race reconciliation pending.                                            |
| A25 | NOT RUN             | Dist built; no static host/actual browser/real API integration started.                                                            |
| A26 | NOT RUN             | Production two-owner/account/logout/route isolation pending; cross-tab untested.                                                   |
| A27 | NOT RUN             | No live fixture/resource mutations; fresh full durable-store/resource comparisons belong to Stage02.                               |
| A28 | NOT RUN             | Matrix prepared; complete integrated21-criterion closure not inferred.                                                             |
| A29 | PASS                | All eight documents actually changed in named active sections; no no-op acknowledgement inferred. Final Stage02 alignment pending. |
| A30 | PASS                | Amendment05/PLAN/PHASE BUILDING; no unauthorized runtime/provider/Git/Projects work or Amendment06.                                |

### Complete PLAN AC-01–AC-21 evidence preparation

Historical evidence below refers to this CONTEXT's Amendment01/02/03/04 Stage02 entries and final accepted-exception closure. It is reuse, not fresh execution. All rows require combined PLAN reconciliation during separately approved Stage02.

| PLAN ID | Actual capability/source and new local evidence                                                         | Historical acceptance                                                             | Remaining Stage02 action                                                                            |
| ------- | ------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| AC-01   | Folder owner/privacy implemented; folders.py resolve/test_31/test_26 newly pass.                        | Amendment01 realPG; Amendment04 HTTP.                                             | Fresh two-owner privacy; missing/foreign indistinguishability.                                      |
| AC-02   | Exact direct-owned-ready set implemented; folders.py prepare/test_31.                                   | Amendments01/02/04 scope/retrieval.                                               | Fresh direct/descendant/sibling/root/foreign/nonready exclusions.                                   |
| AC-03   | Empty bypass/exact fallback implemented; test_31 and folderChat fallback test.                          | Amendment04 empty/no-hit HTTP/normal container.                                   | Normal API/browser empty/no-hit with no provider work.                                              |
| AC-04   | Complete pre-ranking MatchAny/global ranking unchanged; retrieve_scoped.                                | Amendment02 realQdrant/quality/capacity; Amendment04 instrumentation.             | Targeted fresh filter/global12 assertions; no unnecessary1440-sample rerun.                         |
| AC-05   | Payload/membership/dependency enforcement unchanged; local AskSession/test_31 errors.                   | Amendments02/03/04 integrity/error acceptance.                                    | Reconcile immutable evidence; cover remaining sanitization/integrity gaps.                          |
| AC-06   | Fixed12/max100/input12000; test_31/32 local; no policy changes.                                         | Amendment02 k5/8/12/capacity; Amendment04 approved count/default samples.         | Fresh100/101/global12/File5/12000 deterministic pre-stream checks; no new paid calls.               |
| AC-07   | Strict Folder endpoint; test_26/31 and Folder target-body test.                                         | Amendment04 packaged/HTTP API.                                                    | Fresh authenticated native HTTP validation/denials/SSE.                                             |
| AC-08   | Shared eight-field schema/AskSession/CitationList; citationSchema/citationList/folderChat local tests.  | Amendments03/04 unified API/browser.                                              | Actual API/browser canonical names, original chunk indexes, escaped excerpts.                       |
| AC-09   | Server mapping unchanged; local two-file chunk_index7/distinct indexes fixture.                         | Amendments03/04 multi-file attribution.                                           | Fresh collision/source association in real HTTP/browser.                                            |
| AC-10   | Grounding/marker safety unchanged; existing parser/AskSession local regressions.                        | Amendment03 packaged grounding/safe markers.                                      | Reconcile retained-source evidence and targeted malformed/unknown-marker coverage.                  |
| AC-11   | Exact File/Folder fallback/errors; shared parser/Folder fixtures/test_31/32.                            | Amendments03/04 real HTTP fallback/errors.                                        | Normal API fallback plus error/browser rendering; label injected faults.                            |
| AC-12   | Shared native SSE/reader cleanup retained; UTF-8/error/EOF/cancel local tests.                          | Amendments03/04 actual disconnect/cleanup.                                        | Fresh streaming/disconnect observations, injected malformed cases separate.                         |
| AC-13   | File endpoint/default5/range1–20/exact filter unchanged; full File suite/test_31/32.                    | Phase02 and Amendments03/04 File/ingestion/lifecycle.                             | Retained-package File continuity and affected browser regressions; avoid unrelated ingestion rerun. |
| AC-14   | Sole File Chat route unchanged; generated inventory/SSR local regressions.                              | Amendment04 production deep links/history/legacy404.                              | Current dist File links/reload/history/readiness and legacy not-found.                              |
| AC-15   | Folder composer/chat IMPLEMENTED locally; DriveWorkspace/FolderChatPanel/FolderChat/presentation tests. | No prior Folder Chat runtime.                                                     | Production bottom composer/immediate question/stream/citations/browsing journey.                    |
| AC-16   | Consume-once handoff IMPLEMENTED locally; handoff/folderChat/folderForms/router tests.                  | No prior Folder handoff runtime.                                                  | Actual click/onePOST/StrictMode/refresh/direct/remount/Back/Forward/auth-restoration no replay.     |
| AC-17   | Visit/folder/owner/session isolation IMPLEMENTED locally; cancellation/late-denial tests.               | Amendments03/04 File/account isolation only.                                      | Folder+File browser route/account/logout/late-publication checks.                                   |
| AC-18   | Request-start authorization unchanged; no new revalidation.                                             | Amendments01/03/04 rename/deleting/delete/point-cleanup races.                    | Reconcile prior evidence plus targeted fresh lifecycle race with exact ledger.                      |
| AC-19   | Server privacy/local account seams exist; no fresh real-store/browser evidence.                         | Prior two-owner PG/Qdrant/API/File browser.                                       | Fresh two-owner Folder/API/browser:zero foreign names/quotes/answers/citations.                     |
| AC-20   | Source/build/local checks complete; runtime/preservation NOT RUN.                                       | Prior package/exact-store evidence; Amendment04 narrow accepted bridge exception. | Fresh package/SPA/full cleanup/resource comparisons/restoration; new failures block closure.        |
| AC-21   | Eight docs and complete ledgers aligned; no unauthorized work.                                          | Prior approvals/failures/tuning evidence retained.                                | Fresh approvals/results/failures/cleanup and independent statuses; preserve21 PLAN/19 PHASE IDs.    |

### Mandatory eight-document alignment ledger

All eight files are actually edited; no unchanged-file claim or inferred reviewer acknowledgement.

| Path                          | Inspected active sections and actual changes                                                                                                                   |
| ----------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `AGENTS.md`                   | Sections1/2/4/7/11:current Amendment05/local UI maturity, outstanding integrated acceptance; backend/stage/Git contracts preserved.                            |
| `client/AGENTS.md`            | Sections1/2/4/5/6/7/11:stale File migration corrected, route ownership/maturity, new provider/hooks/services/lifetime/conventions boundary.                    |
| `server/AGENTS.md`            | Sections2/7/11:new client-consumption boundary, unchanged19 operations/numerics/API and retained-package gate; UI-pending summary corrected.                   |
| `.agents/skills/rag/SKILL.md` | Intro/Contract Map/citations/native transport/verification:local UI maturity/diagram and client consumption boundary; retrieval/provider/provenance unchanged. |
| `PHASE_03_PLAN_01.md`         | Header/architecture/workstreams/completion:local Folder UI maturity and outstanding integrated acceptance;21 AC IDs retained.                                  |
| `PHASE_03.md`                 | Header/evidence/product/diagram:local Folder Chat vs runtime/Projects boundary;19 PHASE AC IDs retained; PHASE BUILDING.                                       |
| `PHASE_03_PLAN_01_CONTEXT.md` | Appended authorization/source/command/failure/30-gate/21-criterion/8-document/proposal evidence; earlier chronology unchanged.                                 |
| `PHASE_03_PLAN_01_MANUAL.md`  | Appended Stage01 reproduction and numbered proposed Stage02 approval/fixture/runtime/preservation procedure; earlier history preserved.                        |

### Stage02 approval package — proposed only, unapproved/unexecuted

1. Proposed targets:root Compose project atlas/context desktop-linux, current normal server/postgres/qdrant. Freshly inspect actual identities/config/states first; historical stopped states/image IDs are references only. Preserve unrelated Mongo/resources. Start only inventoried retained services; no pull/build/recreate/prune/migration.
2. Establish accepted immutable image/app-hash/config/normal-command/mount/limit parity. Backend source/dependencies/deployment are unchanged locally. Any actual package mismatch stops acceptance for separately reviewed correction; never overlay workspace app on packaged source.
3. Before mutation save privately full relevant PG schema/data/global roles/canonical rows/revisions; Qdrant collections/config/indexes/aliases/point payloads/vectors; Docker images including untagged IDs, containers/config/mounts/states, volumes/networks and original cache IDs. Keep credentials/dumps off tracked files/tool output.
4. Proposed exact synthetic source fixture:2verified owners/8folders/212files/22points. OwnerA selected folder:3ready plus1ready lifecycle-race file,1processing,1deleting; child/sibling/empty/no-hit/100ready/101ready folders;1root ready file. OwnerB:1folder/1ready file. No-hit folder:1ready/no points. Selected ready files receive16points total (at least6 for one File5 test and at least14 collectively for Folder12); child/sibling/root/foreign/processing/deleting receive1point each. Boundary scopes need no points:100 permitted/no-hit,101 rejected before retrieval. Generate every ID anew; prove absence/owner/location before insert and ledger auth-created sessions/verification rows. Any extra fixture extension must remain specifically approved and individually ledgered.
5. Substantive deterministic HTTP/browser acceptance needs SDK instrumentation without changing the normal container. Proposed explicit permission:one disposable acceptance runner from the exact retained immutable server image on the existing Atlas network, loopback127.0.0.1:18005 to container8000, read-only external instrumentation/tests, no app-source overlay. This creates a temporary helper; it never rebuilds/recreates the retained normal server. It requires express Stage02 approval. If disallowed/incompatible, that integration portion stays BLOCKED until a permitted instrumentation path is approved; no silent normal-server replacement or paid-call fallback.
6. Independently check normal retained-server parity/package/privacy/empty/no-hit behavior. Run substantive real-store/nativeHTTP/browser scenarios against the same packaged app in the expressly approved deterministic runner; label process/instrumentation boundaries, never call deterministic output live Gemini. No new paid counting/generation/dependency downloads.
7. Build client for approved direct public API origin; serve dist on127.0.0.1:3000 with real history fallback/asset/API404. Use cached browser tooling only; no client Docker service/BFF/API proxy. Cover File/Folder links/reloads/legacy404/listing/composer, immediate question/onePOST/stream/citations/follow-ups, actual StrictMode/no-replay and two-owner route/account/logout/cancel isolation. Label fault injection and untested cross-tab behavior.
8. HTTP/store checks follow the matrix:pre-ranking direct-ready scope/exclusions/global12/File5/100–101/input11999–12000–12001/strict bodies/colliding sources/fallback/errors/disconnect/request-start rename/deleting/final-delete/point-cleanup. Reuse prior immutable semantic/capacity evidence as historical; target new gaps without unnecessary broad reruns.
9. Cleanup only individually ledgered points and owner-guarded rows/sessions; prove absence/full PG-global-role/Qdrant equality. Compare full relevant Docker/volume/network/image/cache inventories, allowing only expressly approved helper lifecycle and original state restoration. Preserve normal accepted image/container. New unexplained mismatches stay literal FAIL and block closure pending focused review; historical bridge exception grants no new waiver.
10. Remove only approved new temp host/helper artifacts after private evidence capture; restore authorized original service states and normal client API build configuration. Reconcile30 Amendment/21 PLAN gates and all8 documents independently. No commits/PRs/merges/PLAN advancement/Projects work.

Stage01 delivery status BUILDING; Folder Chat IMPLEMENTED locally; Amendment05/PLAN_01/PHASE_03 BUILDING. Final integrity evidence follows before mandatory review STOP; Stage02 has not begun.

### Final Stage 01 integrity and review STOP

- Final audit PASS:29 intended changed/new paths;369 of384 original Git-listed baseline files byte-preserved, plus14 new client files. All169 baseline server implementation/test/config files unchanged; only server/AGENTS.md changed in server. Compose, client package.json/bun.lock and server requirements are unchanged. All changed paths pass strict UTF-8/noBOM/LF/final-newline/NUL/trailing-whitespace checks and targeted sensitive-pattern review.
- All21 PLAN and19 PHASE criterion IDs retained in order; all30 Amendment dispositions and21 PLAN matrix rows present. The first audit incorrectly expected PHASE criteria to use bullet syntax; the actual numbered list was unchanged. Corrected the audit matcher, then PASS. Private `atlas-am05-stage01-3pnwxj4w/audit.py` and `stage01-source-audit.json` reproduce/report the source audit.
- Final client documentation-only scoped Prettier write and `bun run format:check` PASS, exit0; prior475-test/full lint/typecheck/build results remain the actual application execution, not rerun claims. Root `git -c core.safecrlf=false diff --check` PASS. Correct branch/HEAD and empty index confirmed; private server/.env remains ignored. No unintended lockfile/config/server application changes.
- A01–A30:19 PASS at explicitly stated local/governance boundaries,11 NOT RUN at remaining runtime boundaries (A08,A09,A15,A21–A28). All21 PLAN criteria have source/local/historical/remaining-runtime crosswalks; no integrated PLAN verification claimed. Eight required documents actually changed; no silent no-op/reviewer acknowledgement assumed.
- Amendment05, PLAN_01 and PHASE_03 remain BUILDING; Folder Chat is IMPLEMENTED locally. Stage02 is unapproved/NOT RUN. The retained-runtime/helper/fixture/browser/preservation proposal above is reviewable preparation, not execution permission. **STOP for user code review. No further code/test execution after this delivery without separately scoped authorization.**

## Amendment 05 — Stage 01 folder-layout review correction (2026-11-30)

### Authorization and implementation

- After the prior Stage 01 STOP, the user rejected the `$id_` directory, approved an Outlet-layout alternative and explicitly authorized “You can implement”. This separately scoped correction reopens local routing/tests/docs only; Stage 02 remains unapproved/NOT RUN.
- Confirmed branch `phase-03/plan-01`, HEAD `e18042f40cf0ffdf9913b6fac0f33859b9aff770`, empty index and all inherited Stage 01 changes. Saved a fresh Git-listed content baseline privately in machine-temp `atlas-am05-route-layout-0dcy9k39/baseline.json` before editing. Preserved all unrelated changes; no Git mutation/Docker/provider/datastore/browser operations.
- Moved `client/src/routes/drive/$id.tsx` to `$id/index.tsx`; its only behavior-level declaration change is the index route identifier `/drive/$id/`. Moved `$id_/chat/route.tsx` to `$id/chat/route.tsx`, changing its identifier to `/drive/$id/chat`. Added `$id/route.tsx` containing only the existing TanStack Outlet. Removed only the now-empty old directories after checked workspace-local moves.
- The folder layout has sibling browsing and chat children. It owns no HTTP, auth, canonical metadata or chat state; the Drive provider and all existing hooks/services remain byte-identical to the correction baseline. Public `/drive/:id` and `/drive/:id/chat` and existing typed navigation are unchanged; internal routing includes an index child, not a ninth canonical destination. No redirect or new alias.
- Vite regenerated `routeTree.gen.ts` normally. Updated actual-router tests for the parent/child inventory, exact matching with/without trailing slash, canonical typed browsing link, eight destinations, unchanged File route and no legacy File route. Existing SSR chat test confirms browsing controls/files do not render beneath chat. Client naming/import/formatting rules followed; no hook/service changes needed.
- Active client AGENTS and MANUAL source-path instructions now describe the Outlet layout. Earlier Stage 01 source inventory/design explanations above remain historical and are superseded by this correction, rather than rewritten.

### Executed correction verification

| Command                                                                               | Actual result                                                                                                                                                                        |
| ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Client `bun run build`                                                                | PASS exit 0; generated layout/index/chat routing, 597 modules, 1.56 s. Build output is static, not production-browser acceptance.                                                    |
| Scoped Bun Prettier writes for the three route entries, router test and client AGENTS | PASS exit 0; no unrelated formatting sweep.                                                                                                                                          |
| First client `bun run test`                                                           | PASS exit 0; 476 tests/2,447 expectations/24 files, 2.79 s.                                                                                                                          |
| Initial `bun run format:check`; `bun run lint`                                        | PASS exit 0.                                                                                                                                                                         |
| Initial `bun run typecheck`                                                           | FAIL exit 1: conditional expected-route array widened its literal to string. Preserved literal tuple inference with `as const`; no application type relaxation or validation bypass. |
| Corrected `bun run typecheck`                                                         | PASS exit 0.                                                                                                                                                                         |
| Final `bun run test`                                                                  | PASS exit 0; 476 tests, zero failures, 2,447 expectations/24 files, 2.62 s.                                                                                                          |
| Final `bun run format:check`; `bun run lint`                                          | Results confirmed at final closure below.                                                                                                                                            |

### Eight-document correction review

- `client/AGENTS.md`, Section 7 / Amendment 05 Local Client Ownership: changed active source tree to `$id/route.tsx`, `index.tsx`, `chat/route.tsx`; explicit Outlet-only parent and unchanged public destinations.
- CONTEXT: appended this separately authorized correction, exact commands/failure/correction and final audit. MANUAL: corrected the active source entry and appended the current reproduction tree/results below.
- Root AGENTS Sections 2/4/7, server AGENTS Section 2 / Amendment 05 Client Integration Boundary, RAG skill / Amendment 05 Client Consumption Boundary, PLAN Section 9 Browser Routes and PHASE Section 1 Product Capabilities: inspected against the correction; no source-directory spelling is prescribed there, public routes/contracts/statuses are unchanged, so no additional edits are needed. These precise unchanged-section dispositions are presented for the user's review acknowledgement; none is assumed. All five documents retain their prior Stage 01 alignment changes.
- A02/A04/A16/A17/A18 have fresh local route/regression/check evidence. All 30 Amendment and 21 PLAN dispositions retain their prior runtime qualifiers; browser/StrictMode/real-store/packaged-source/preservation gates remain NOT RUN. PLAN/PHASE criteria remain intact; no new VERIFIED status.

Final source/scope/encoding/whitespace audit and code-review STOP follow. No Stage 02 work is authorized by this correction.

### Folder-layout correction closure and review STOP

- Final format:check/lint/typecheck each PASS, exit 0; full476-test suite and597-module build results above are the executed evidence. No new backend test run is claimed for this client-only correction.
- Correction audit PASS:8 changed/new files and2 moved-from removals relative to the fresh398-file correction baseline; all391 other baseline files are byte-identical. Only the route entries, generated tree, router test, client AGENTS, CONTEXT and MANUAL changed. All existing hooks/services, backend/config/lockfiles and other prior edits remain preserved. Old underscore directory is absent.
- UTF-8/noBOM/LF/final-newline/NUL/trailing-whitespace and targeted sensitive-pattern checks PASS; all21 PLAN/19 PHASE criterion IDs retained; root `git -c core.safecrlf=false diff --check` PASS; branch/HEAD unchanged and index empty. Private correction-audit.json contains the exact inventory/preservation result.
- Stage 01 correction complete; STOP for user code review, including the explicit unchanged-document dispositions above. Amendment05/PLAN_01/PHASE_03 remain BUILDING; Folder Chat remains IMPLEMENTED locally. Stage 02 unapproved/NOT RUN. No further code/test execution after delivery without separate authorization.

## Amendment 05 — 2026-11-30 — Stage 02

### Authorization and independent result

**Amendment 05 VERIFIED; PLAN_01 VERIFIED; PHASE_03 BUILDING.** All 30 Amendment and 21 PLAN criteria are reconciled below. Projects remain PENDING. No application correction, Git mutation, PR, migration, new dependency, Docker build/pull/recreation or new server container was needed.

After Stage 01 review and the approved clean `$id/route.tsx` + `index.tsx` + `chat/route.tsx` correction, the user requested Stage 02 planning, explicitly permitted a few actual Gemini calls using the existing container, and approved the revised plan with **“Yes, implement Stage 02.”** This authorized retained-service lifecycle, fresh baselines, exact-ledger fixtures/cleanup, HTTP/browser and subprocess tests, with a hard allowance of **six generation attempts/eight count attempts including cancellations/failures**. This supersedes the earlier proposed disposable server and 8-folder distribution: none was created; the revised fixture has 10 folders. Future calls need fresh authorization.

Read Amendment first, root/server/client AGENTS and RAG skill, PHASE/PLAN/latest CONTEXT/MANUAL and targeted source/tests. Branch `phase-03/plan-01`, HEAD `e18042f40cf0ffdf9913b6fac0f33859b9aff770`, empty index; all inherited changes preserved. Fresh private evidence: `%TEMP%/atlas-am05-stage02-ewd6a0a_`. Before documentation, every existing Git-listed baseline file remained byte-identical, including generated routing. Historical entries above are preserved.

### Retained package, baseline and fixtures

- Normal container: `09733184b49a7c0a31a1fb1274232f07ecc4050f88f1af8f27860cb936cd8b7b`; immutable image: `sha256:1c7266126092325ef607ec32ec59f7a6114a6328f31a7db39f2900dd8c33e47c`. All **87** packaged app hashes match current source before/after. Writable-layer inspection found no app-source changes; normal Uvicorn command and zero mounts retained. All **32** overlapping nonblank private configuration keys match. Input/output limits remain 12,000/2,048; direct CORS/cookies work at production `127.0.0.1:3000`, development `:3001`, normal API `:8080`. No rebuild needed.
- Docker `desktop-linux`, Compose project `atlas`. All three Atlas services and unrelated Mongo were initially stopped. Saved Docker/image/container/config/mount/volume/network/cache inventories **before starting services**. Started retained stores first; saved full PostgreSQL schema/data **including ownership/privileges**, global roles, Qdrant collections/config/indexes/aliases/all payloads/vectors. Existing `0002_drive` revision and existing 1024-dimensional collection checked before server startup; no schema/collection creation. Original Qdrant had zero points, but preservation compares full state.
- Fresh exact ledger: **2 owners, 10 folders, 212 files, 22 points**. All UUIDs absent-before; constraints retained. Selected owner-A folder: 2 ready + 1 processing + 1 deleting; ready points 8+6. Child/sibling/root/foreign/processing/deleting each have an exclusion point; race/cleanup folders each have one ready file/point. Empty/no-hit folders, 100-ready and 101-ready folders without points, one root file, owner-B foreign folder/file. Controlled vector geometry with actual cached BGE-M3 query embeddings proves scope/ranking, not fresh semantic quality.
- Real UI login created refresh sessions. Before cleanup, ledgered the eight remaining session IDs/owners in `auth-session-cleanup-ledger.json`, then deleted each by exact ID/owner. Normal logout/rotation had already removed other sessions. No verification rows existed for these verified fixture owners. IDs/passwords/tokens/cookies/store dumps remain private. Cleanup validates no unledgered owner rows and removes only exact UUIDs, child before parent.

### Executed commands and results

Docker commands use `docker --context desktop-linux`; Compose uses `--env-file server/.env -f compose.yml` from root. Private scripts are acceptance harnesses outside application paths, not new product modules.

| Command / execution                                                                                          | Actual result and boundary                                                                                                                                                                                                                                                                                                                                                |
| ------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Read-only Git; `inventory.py`: ps/inspect/image/volume/network/buildx du/cp/diff                             | PASS; fresh baseline and retained package parity.                                                                                                                                                                                                                                                                                                                         |
| `compose ... start postgres qdrant`; `stores.py before`; `compose ... start server`                          | PASS; store baseline before fixture writes/app startup; existing infrastructure confirmed.                                                                                                                                                                                                                                                                                |
| Copy existing tests/resources to `/tmp/atlas-am05`; `fixtures.py seed`, `PYTHONPATH=/tmp/atlas-am05:/server` | PASS after missing-helper correction; fresh absent-before ledger/ownership guards. No source overlay.                                                                                                                                                                                                                                                                     |
| Container `python packaged.py`                                                                               | Final **321 tests / 11.701 s / OK**. Tests07–32 except historical evaluation29, with isolated SQLite/in-memory Qdrant/SDK MockTransport/loopback seams and external socket guard. Not 321 live-store cases; zero provider calls.                                                                                                                                          |
| Container `python asgi_runner.py`                                                                            | **167 assertions PASS**: packaged FastAPI TestClient, real PostgreSQL/Qdrant/cached BGE-M3, subprocess-only deterministic SDK count/output/faults. Exact scopes, full MatchAny/global12, File5/range, 100/101, input11999/12000/12001, citations/collisions, errors, rename/deleting/point-cleanup. **ASGI**, not native network HTTP/live Gemini.                        |
| Host `python native_http.py`                                                                                 | **26 native normal-server HTTP/config assertions PASS**: real stores, 19 operations, 32-key config parity, owner/missing privacy, 401/422/409, strict question-only input, empty/no-hit/100 and File fallback/readiness; zero provider calls.                                                                                                                             |
| Client process-only `VITE_ATLAS_API_BASE_URL=http://127.0.0.1:8080; bun run build`                           | **PASS**, 597 modules / 1.97 s. `serve.py` hosts static dist with history fallback at3000; API directly8080. No config file changed/proxy/client Docker service.                                                                                                                                                                                                          |
| `bun browser.cjs`, cached Playwright/local Chrome                                                            | Original production journey observed **40 passing assertions** through real normal API/live Gemini: login, controls/dialogs/listing/bottom composer, immediate question/one POST, independent follow-up, trusted escaped sources, reload/direct/history no replay, File/legacy route, owner-B own/foreign, live route cancellation. Detailed-report loss disclosed below. |
| `REPLAY=1; bun browser.cjs`                                                                                  | **45 assertions PASS** in detailed `browser-replay-result.json`: real production SPA/canonical metadata/auth plus real empty/no-hit/101 API; nonempty provider responses/faults **browser-injected**. Completes public route/logout/same-context account-switch and held stale-response checks with no additional Gemini calls.                                           |
| `bun browser_extra.cjs`                                                                                      | **8 assertions PASS**: real production metadata/auth/public routes/uppercase File UUID; injected Ask401/404 have no false success/replayed POST, 404 hides cached metadata/composer. Zero provider calls.                                                                                                                                                                 |
| Client development port3001; `STRICT_ONLY=1; bun browser.cjs`                                                | **4 mounted development StrictMode assertions PASS**: two synchronous DOM form submits → one actual empty-folder POST/one exchange, reload/auth restore → no replay. Zero provider work. Supplements production acceptance.                                                                                                                                               |
| Container `overflow_probe.py`; host `native_overflow.py`                                                     | Actual configured-model count-only probe rejects **16615** without generation; normal API trims question, counts **16614** and returns pre-stream **413**, exact code/message.                                                                                                                                                                                            |
| Client `bun run test`                                                                                        | **476 PASS / 0 FAIL / 2447 expectations / 24 files / 3.10 s**.                                                                                                                                                                                                                                                                                                            |
| Client `bun run lint`; `bun run typecheck`; `bun run format:check`                                           | **PASS**, exit0 each. Full File/Drive/auth/SSE regression suite included above.                                                                                                                                                                                                                                                                                           |
| Container `cleanup.py`; host `stores.py after`                                                               | PASS exact fixture/session absence; all canonical rows/revision and full PG/global-role/Qdrant equality. Only dump random restrict/unrestrict guards/timestamp comments normalized.                                                                                                                                                                                       |
| Guarded temp-directory removal; `compose ... stop server postgres qdrant`; stop hosts; `preserve.py`         | PASS original states and complete resource comparison, detailed below. Private host evidence retained.                                                                                                                                                                                                                                                                    |

Production dist manifest: 29 files; sorted-manifest SHA-256 `01dced8ea44ee4a04dbad19ef89a695ecf45440f3b5d2ae1ba885d7cdfd336fa`, saved in `production-dist-hashes.json`.

### Provider accounting, failed attempts and qualifications

**Exactly eight actual counts and six actual generations; allowance exhausted.** Predispatch reservations reject duplicate/unexpected paid Ask and include canceled calls; SDK retries stay zero. Normal logs reconcile seven counts `[631,631,630,381,242,634,16614]` plus count-only subprocess16615. Six generation finalizers: **canceled, completed, completed, completed, completed, canceled**. Four completed live answers: initial Folder, independent follow-up, File, owner-B Folder. Two actual canceled streams include the initial failed browser harness and route departure. Completed input usage matched631/630/381/242 on these samples; no universal parity/quality/cost guarantee or future-call permission. Output cap stayed2048.

All failed attempts below were acceptance-harness/setup issues; **no product code correction**:

1. Sandbox Docker-context access denied; elevated access succeeded under Stage02 authorization. Fresh temp files initially denied cross-account access; granted only host/sandbox SIDs on this run's private directory. No automatic approval-review rejection.
2. First fixture attempt failed on missing `tests` import before writes; copied existing helpers outside app paths and set PYTHONPATH. Initial synthetic geometry duplicated a per-file chunk index; trusted binding correctly rejected502. Corrected only the14 ledgered selected-point payloads to unique per-file indexes while preserving cross-file index7 collision; ASGI retry passed167.
3. First packaged run321: 1 failure/11 errors. SDK-client blanket guard blocked its own MockTransport tests; copied tests lacked example/migration resources. Switched to socket guard, supplied copied resources; two later runs each had6 config errors from intentionally blank example PORT, then LOG_LEVEL. Complete **synthetic** copied test settings resolved them; final321/OK. No tracked example/private runtime config changed; no migration executed. Stage01 bootstrap failure did not establish private `.env` was blank; current private settings are complete and matched.
4. Two UI login attempts rejected synthetic `.example.test` addresses under existing EmailStr policy. Updated only the two guarded fixture emails to reserved `example.com` and refreshed private synthetic access tokens; actual UI login passed.
5. First live browser call canceled after interception cleanup race (`Route is already handled`); its count/generation remain charged. Deferred handler removal until completion, then completed the live questions and route-cancel case within cap.
6. Original production journey passed40 but timed out looking for Logout within chat; existing public control is on folder browsing. Corrected test journey to **Back to folder → Logout**, no product change. Concurrent StrictMode runner overwrote its detailed JSON. The **40-count/last-check/budget observation was read directly before overwrite**, retained in tool output and `production-core-observation.json`; no intact detailed-report claim. Separate result filenames fixed the race. Detailed provider-injected replay initially used wrong synthetic done body; corrected to `{status:'completed'}`, then45PASS. Client correctly rejected that malformed fixture. Extra8 checks passed separately.
7. Temporary static host logged an aborted socket during browser navigation; hosts stopped deliberately and both ports confirmed closed. Final browser journeys had zero page errors. A long documentation shell command hit Windows error206 before execution; split edits then succeeded. No application/runtime change resulted.

Browser401/404/413/malformed/terminal faults are explicitly injected; native real API independently covers privacy/409/413. Exact11999/12000/12001 are deterministic ASGI, not three paid boundary measurements. Logout/account checks are **same-tab/context through public route navigation**, including held stale bytes released after logout; direct auth-boundary/late-denial service tests complement them. No cross-tab synchronization, new full ingestion/OCR, semantic/capacity rerun, Projects or generalized prompt-injection immunity is claimed. Historical immutable ingestion/quality/capacity evidence is identified below.

### Cleanup and preservation

`cleanup-result.json`, `store-preservation.json`, `docker-preservation.json`, `host-restoration.json`: **PASS**.

- All2 users/10 folders/212 files/22 points and8 remaining auth sessions absent by exact ID/owner guards. No unledgered owner rows removed. Full relevant PG schema/data/ownership/privileges/global roles and Qdrant collection/config/index/alias/payload/vectors equal before/after.
- **6/6 image inspections, 5/5 volume inspections, 5/5 network inspections identical**, including Atlas and default bridge IDs/config/creation. **87/87 original cache IDs retained;87 final**. Same4 original container IDs/config/mount/image; all original stopped states restored. Running/start/finish/health observations are expected lifecycle fields, not container replacement.
- Retained normal app87 hashes still match; only this run's `/tmp/atlas-am05` removed after resolved-path/run-UUID guard and evidence copy. Temporary3000/3001 hosts stopped/ports closed. Unrelated Mongo untouched. No rebuild, recreation, prune/reset or new exception.
- Amendment04's historical default-bridge comparison remains **FAILED**, cause unknown, with its narrowly accepted exception. **This fresh full network comparison passes independently**; no waiver reused.

### Amendment A01–A30 final ledger

PASS applies at the specified fresh/historical evidence boundary; resolved failed harness attempts remain above.

| ID  | Result | Evidence                                                                                                                                     |
| --- | ------ | -------------------------------------------------------------------------------------------------------------------------------------------- |
| A01 | PASS   | Instruction/source/Git inventory, fresh baselines, eight-doc audit.                                                                          |
| A02 | PASS   | Actual generated router/full tests, production routes, normal OpenAPI19; backend unchanged.                                                  |
| A03 | PASS   | Real folder/root/missing/foreign screens; bottom composer only on canonical folder.                                                          |
| A04 | PASS   | Real listing/links/dialog open-close; full folder/cache/Drive regressions.                                                                   |
| A05 | PASS   | Real blank-form no POST, RHF/Zod tests, normal question-only bodies.                                                                         |
| A06 | PASS   | Lease/consume-once tests; real handoff/storage/history checks, one POST.                                                                     |
| A07 | PASS   | Question visibly present before held real dispatch, exactly one successful live POST.                                                        |
| A08 | PASS   | Mounted StrictMode + two DOM submits → one actual empty-folder POST; repeat-effect tests.                                                    |
| A09 | PASS   | Production direct/reload/history/auth restore unchanged POST counts; StrictMode reload.                                                      |
| A10 | PASS   | Two independent completed live Folder answers/visit exchanges; second body question-only; refresh clears.                                    |
| A11 | PASS   | One unchanged parser/target transport, full tests, actual normal File/Folder streams.                                                        |
| A12 | PASS   | Real-store ASGI8-field canonical binding/collision; live trusted sources, escaped markup; schema/marker tests.                               |
| A13 | PASS   | Normal exact fallback/100–101, actual pre-stream413; injected browser413 labeled.                                                            |
| A14 | PASS   | Native denials/limits, deterministic provider/marker errors, injected browser failures no false success.                                     |
| A15 | PASS   | Two real canceled-provider finalizers; route/late/logout/account retirement; direct auth-boundary service tests.                             |
| A16 | PASS   | Live File Ask, canonical/uppercase/deep/reload/legacy404/readiness, normal fallback, File/Drive/auth suite; historical lifecycle.            |
| A17 | PASS   | Fresh476/full lint/typecheck/format/build, exit0.                                                                                            |
| A18 | PASS   | Implementation/config/dependency bytes preserved; generated tree unchanged; final audit below.                                               |
| A19 | PASS   | Stage01 matrix retained; independent final21-row reconciliation below.                                                                       |
| A20 | PASS   | Historical review STOP/corrections, user reviewed and separately approved Stage02.                                                           |
| A21 | PASS   | Explicit revised resource/fixture/call approval; baseline before lifecycle/writes; fresh ledger.                                             |
| A22 | PASS   | Same accepted image/container, app87/config32 parity, zero mounts/build/recreation.                                                          |
| A23 | PASS   | Real-store ASGI167/native26/live two-owner Folder; direct filters/global12/100–101/actual413, injection boundaries explicit.                 |
| A24 | PASS   | Fresh File/grounding/package/live/disconnect and real-store rename/deleting/cleanup; historical unchanged final-delete/ingestion reconciled. |
| A25 | PASS   | Original live production40 observation disclosed; detailed injected45 +extra8 production journeys, actual normal fallbacks/metadata/auth.    |
| A26 | PASS   | Two real UI owners/native privacy/live ownerB source; foreign denials, same-context switch, zero foreign stale state.                        |
| A27 | PASS   | Exact fixture/session absence; full PG/global-role/Qdrant and Docker/cache equality; original states restored.                               |
| A28 | PASS   | All21 PLAN rows below; actual and historical attribution, no mandatory open criterion.                                                       |
| A29 | PASS   | All8 required docs actually updated; no no-op acknowledgement inferred;21PLAN/19PHASE IDs retained.                                          |
| A30 | PASS   | Amendment/PLAN independently VERIFIED, PHASE BUILDING, Projects PENDING, cap honored; no Git/PR/Amendment06.                                 |

### PLAN AC-01–AC-21 independent closure

| ID    | Result | Fresh evidence; retained historical boundary                                                                                                                                                                                                                                                     |
| ----- | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| AC-01 | PASS   | Normal native identical missing/foreign404; two-owner browser metadata/Ask denial; resolver regressions.                                                                                                                                                                                         |
| AC-02 | PASS   | Actual PG/Qdrant ASGI allowed first/second ready IDs only; child/sibling/root/foreign/nonready excluded.                                                                                                                                                                                         |
| AC-03 | PASS   | Instrumented empty downstream bypass; normal native/browser exact fallback/no citations.                                                                                                                                                                                                         |
| AC-04 | PASS   | Persistent Qdrant query observation: complete authorized MatchAny before one global12 ranking.                                                                                                                                                                                                   |
| AC-05 | PASS   | Fresh packaged membership/payload/vector/dependency tests and real-store injected scope/dependency errors; Amendment02/03 historical integrity.                                                                                                                                                  |
| AC-06 | PASS   | Fresh global12/File5/100–101/deterministic11999–12000–12001; actual configured-model oversize16615/16614 rejection. **Historical Amendment02** cached BGE90 semantic queries/k5–8–12 and1440 capacity samples underpin already-approved policy; not rerun. Amendment04 sample parity historical. |
| AC-07 | PASS   | Normal authenticated native strict API/privacy/errors/fallback and live Folder SSE;19 operations.                                                                                                                                                                                                |
| AC-08 | PASS   | Real-store canonical8-field binding/index/excerpt; actual live File/Folder browser sources; one DTO.                                                                                                                                                                                             |
| AC-09 | PASS   | Different real-store files retain chunk7 with unique request indexes; packaged collision tests.                                                                                                                                                                                                  |
| AC-10 | PASS   | Packaged malformed/unknown/split marker tests, deterministic same-app errors; live substantive success with trusted citations.                                                                                                                                                                   |
| AC-11 | PASS   | Native exact File/Folder fallback; deterministic precommit/provider/count/dependency faults and production error UX.                                                                                                                                                                             |
| AC-12 | PASS   | Native/live success lifecycle, two real canceled streams close, deterministic terminal/EOF/browser faults and reader-release tests.                                                                                                                                                              |
| AC-13 | PASS   | Fresh File package/native/live exact scope/default5/range/ready/fallback/SSE. **Historical** Phase02/Amendment03/04 ingestion/final-delete compensation retained with unchanged source and fresh packaged lifecycle regressions; no OCR rerun.                                                   |
| AC-14 | PASS   | Production File deep/uppercase/reload/link/history; legacy ordinary404/no redirect.                                                                                                                                                                                                              |
| AC-15 | PASS   | Real folder controls/listing/bottom composer/immediate question/live stream; chat has no nested browsing controls.                                                                                                                                                                               |
| AC-16 | PASS   | One real handoff POST, actual StrictMode/double-submit, direct/reload/history/auth restore no replay; storage checks.                                                                                                                                                                            |
| AC-17 | PASS   | Live route abort; held stale bytes through public route/logout/account switch; File/Folder auth/lease/late-denial regressions. No cross-tab claim.                                                                                                                                               |
| AC-18 | PASS   | Fresh real-store deterministic request-start rename/deleting/point-cleanup/new-scope exclusion. **Historical** Amendment03/04 final-delete snapshots retained; fresh unchanged packaged lifecycle tests.                                                                                         |
| AC-19 | PASS   | Two real owners/PG/Qdrant/native privacy/UI login/own and foreign metadata/live ownerB answer; zero cross-owner publication in executed flows.                                                                                                                                                   |
| AC-20 | PASS   | Same package, real native API/stores, built SPA +StrictMode, exact cleanup/full datastore/Docker/cache preservation; original states restored.                                                                                                                                                   |
| AC-21 | PASS   | Actual approval/commands/failures/provider boundaries/preservation and all8 docs recorded; historical evaluation/exception attributed; no scope expansion.                                                                                                                                       |

### Eight-document reconciliation

All eight actually changed at Stage02; no unchanged-section acknowledgement required. Earlier Stage01 review statements remain historical.

| Path                          | Inspected active sections / actual diff                                                                                               |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| `AGENTS.md`                   | Sections2/7 PLAN/Folder maturity and integrated evidence VERIFIED; PHASE BUILDING, prior literal bridge failure retained.             |
| `client/AGENTS.md`            | Sections2/5/7 client/route/session/citation maturity VERIFIED, runtime qualifications; permanent folder/layout/index rules preserved. |
| `server/AGENTS.md`            | Sections2/7 current PLAN/client boundary and retained-package evidence;19 operations/API/policy unchanged.                            |
| `.agents/skills/rag/SKILL.md` | Intro/client boundary/diagram/verification matrix VERIFIED; exhausted bounded live allowance and historical evidence distinction.     |
| `PHASE_03_PLAN_01.md`         | Header/Amendment05/diagram/workstream/completion VERIFIED; all21AC contracts preserved.                                               |
| `PHASE_03.md`                 | First PLAN/table/Folder capability/diagram/evidence VERIFIED; PHASE BUILDING and19criteria/Projects boundary preserved.               |
| `PHASE_03_PLAN_01_CONTEXT.md` | Appended actual execution/failures/30+21+8 ledgers; prior chronology untouched.                                                       |
| `PHASE_03_PLAN_01_MANUAL.md`  | Appended actual retained-container reproduction/cap/fixtures/cleanup and evidence limits; old helper proposal superseded.             |

Amendment05 status/checklist reconciled separately from actual gate evidence. No Amendment06, automatic PLAN PR, next PLAN or PHASE closure. Final source/document checks follow.

### Final Stage 02 source/document closure

- Final source audit PASS: exactly the eight required documents plus Amendment05 changed during Stage02; **390 of399 baseline files byte-preserved**, no new repository files, all application source/generated routing/dependency/config/lockfiles unchanged. All inherited Stage01 work preserved. Private `final-source-audit.json` records the exact nine paths.
- All30 Amendment checklist items checked with matching30 PASS evidence rows; all21 PLAN criteria and19 PHASE criterion identifiers retained in order, final21-row PLAN ledger complete. Root/client/server/RAG/PLAN/PHASE current statuses align: Amendment05/PLAN01 VERIFIED, PHASE03 BUILDING, Projects PENDING. No required no-op acknowledgement remains.
- Strict UTF-8/noBOM/LF/final-newline/NUL/trailing-whitespace and actual-private-secret/new-fixture-ID leakage scans PASS. Scoped client AGENTS Prettier write and final client `bun run format:check` PASS; root `git -c core.safecrlf=false diff --check` PASS. Final diffs reviewed, correct branch/HEAD and empty index retained. No additional application/provider/runtime tests are inferred from documentation checks.
- Fresh exact store/resource/restoration reports remain PASS, actual6-generation/8-count allowance exhausted. All setup/harness failures and evidence limits remain disclosed above; no unresolved mandatory acceptance failure or new preservation exception. No commits, pushes, staging, PR, branch operations or automatic transition to PLAN02.

## Amendment 05 — Final documentation consistency correction (2026-11-30)

- The user requested a final documentation review. That read-only review found one remaining active contradiction in client AGENTS Section4: Folder Chat was VERIFIED while the same sentence said runtime acceptance remained pending. The earlier blanket documentation-alignment claim was premature; the executed runtime evidence was unaffected. The user approved the focused correction plan with “Implement the plan.”
- Corrected only that sentence to state completed Stage02 runtime acceptance and exact preservation. Appended this record and the corresponding MANUAL note; all other inherited changes remain preserved. No application/generated-route/configuration changes, runtime/store/Docker operations, provider calls or Git mutations.
- Scoped client AGENTS Prettier check and full client `bun run format:check` PASS. Final eight-document status review finds no remaining active local-only/runtime-pending claims for Folder Chat. All30 checked Amendment gates and30 PASS rows, all21 PLAN PASS rows/criterion IDs and19 PHASE IDs remain intact; root diff --check PASS.
- This correction completes the documentation-consistency requirement using the already recorded acceptance evidence: Amendment05 and PLAN01 remain independently VERIFIED; PHASE03 remains BUILDING and Projects PENDING. Historical failed attempts, the overwritten browser-report qualification and Amendment04's accepted literal bridge failure remain unchanged. No new runtime verification is claimed, and the6-generation/8-count allowance remains exhausted.

## Documentation cleanup — 2026-12-10 — Relocated historical excerpts

These excerpts were removed from governing documents to separate execution history from contracts and current status. They preserve their original wording, including superseded states, approvals and literal failures; they are not new execution results or reusable authority. The final acceptance entries above remain authoritative for their respective scopes. Identical paragraphs are stored once with their source documents; excerpts already present in this CONTEXT were not duplicated.

Source: `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01.md`

```text
- **Later PLANS:** Project entities/membership, recursive Project RAG and Projects UI remain `PENDING`; this PLAN provides only a reusable multi-file RAG foundation.
```

Source: `prompts/PHASE_03/PHASE_03.md`, `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01.md`

```text
- Cached SDK 3.4.0/configured `gemini-3.8-flash`: six stable counts (248, 4,628, 11,578 twice each); two bounded Interactions calls reported exactly matching input usage on the small/large samples. Sample parity is observed evidence, not a universal future guarantee. No further provider calls were made.
```

Source: `prompts/PHASE_03/PHASE_03.md`, `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01.md`

```text
- Stage 02: 241 packaged backend tests, 431 client tests, 169 instrumented actual HTTP assertions, 36 production-browser assertions and 12 normal-container checks passed. Normal rebuilt server image/container retained; original stopped states restored. PostgreSQL/Qdrant exact cleanup, original images/cache and application resources preserved. **Literal default Docker bridge identity comparison remains FAILED (ID/creation time only), cause unestablished. The exception is accepted under user-delegated judgment and the approved closure plan: Atlas uses its unchanged separate network. A23 is accepted with this exception; Amendment 04 is VERIFIED.** CONTEXT/MANUAL contain exact evidence, qualifiers and failures.
```

Source: `prompts/PHASE_03/PHASE_03.md`, `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01.md`, `server/AGENTS.md`

```text
- Amendment 05 and PLAN_01 are VERIFIED after approved Stage 02: 321 packaged tests, 476 client tests, 167 deterministic real-store ASGI assertions, 26 normal native HTTP checks, live production-browser Folder/File/two-owner acceptance, 45 provider-injected production replay assertions, 8 additional browser checks and 4 actual development StrictMode assertions. Exact datastore and Docker preservation passed; PHASE_03 remains BUILDING for Projects. See PLAN_01 CONTEXT/MANUAL for evidence boundaries and harness failures.
```

Source: `prompts/PHASE_03/PHASE_03.md`, `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01.md`

```text
- Amendment 05 and PLAN_01 are independently VERIFIED after all 30 Amendment and 21 PLAN criteria passed at their stated evidence boundaries. PHASE_03 remains BUILDING for Project PLANS. Earlier Amendment 04 literal bridge failure and accepted exception remain historical; this run needed no new exception.
```

Source: `prompts/PHASE_03/PHASE_03.md`, `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01.md`

```text
- Bottom-of-folder composer and `/drive/:id/chat` are VERIFIED; consume-once memory handoff, visit/session isolation and independent exchanges reuse authenticated File/Folder POST-SSE. Eight canonical SPA routes; 19 backend operations unchanged.
```

Source: `prompts/PHASE_03/PHASE_03.md`, `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01.md`

```text
### Amendment 04 — `VERIFIED`, Stage 02 accepted preservation exception (2026-11-29)
```

Source: `prompts/PHASE_03/PHASE_03.md`, `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01.md`

```text
### Amendment 05 — `VERIFIED`, approved Stage 02 (2026-11-30)
```

Source: `AGENTS.md`

```text
- **Amendment 05 — `VERIFIED`, Stage 02:** Amendment 05 and PLAN_01 are VERIFIED after approved Stage 02: 321 packaged tests, 476 client tests, 167 deterministic real-store ASGI assertions, 26 normal native HTTP checks, live production-browser Folder/File/two-owner acceptance, 45 provider-injected production replay assertions, 8 additional browser checks and 4 actual development StrictMode assertions. Exact datastore and Docker preservation passed; PHASE_03 remains BUILDING for Projects. See PLAN_01 CONTEXT/MANUAL for evidence boundaries and harness failures.
```

Source: `server/AGENTS.md`

```text
- No backend application, request/response schema, configuration, migration or dependency changed. Application operation count remains 19; Folder question-only/global 12/max 100, File default 5/range 1–20 and exact-input 12,000-token ceiling remain authoritative.
```

Source: `server/AGENTS.md`

```text
- Approved Stage 02 established retained image/container/source/configuration parity: all 87 app files match before/after; normal container unchanged, no rebuild/recreation or app mounts. Full PG/global-role/Qdrant and Docker preservation passed; no new preservation exception.
```

Source: `server/AGENTS.md`

```text
- Cached SDK 3.4.0/configured model live sample counts matched Interactions usage (248/11,578). Runtime checks passed: 241 packaged tests, 169 actual HTTP, 36 production-browser, 12 normal-container checks. Normal accepted image/container retained; Amendment 04 is VERIFIED with an accepted default-bridge preservation exception; the literal identity comparison remains FAILED. Folder UI/chat and PLAN_01 are VERIFIED under Amendment 05 with fresh exact preservation; Projects PENDING; PHASE_03 BUILDING.
```

Source: `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01.md`

```text
- The last inspected remote reference was `phase-02/plan-04`. Local worktree, `master` integration, branches and runtime state require fresh read-only inspection before implementation.
```

Source: `prompts/PHASE_03/PLAN_02/PHASE_03_PLAN_02.md`

```text
- PLAN_01 Amendment 05 recorded 321 packaged backend tests, 476 client tests, 167 deterministic real-store ASGI assertions, 26 native HTTP checks and production-browser acceptance.
```

Source: `prompts/PHASE_03/PLAN_01/AMENDMENTS/03_UNIFIED_CITATIONS_GROUNDING.md`

```text
- Amendment 02 Stage 02 used a cached local-digest source-copy server rebuild (NOT a clean dependency/model rebuild), passed 108 packaged backend tests and real PostgreSQL/Qdrant retrieval. Its persistent harness initially failed on detached ORM cleanup objects, then succeeded via immutable-UUID exact-ledger recovery. Both failure and full after-state preservation remain recorded. No live Gemini, public Folder Ask, multi-file answer accuracy or browser acceptance was claimed.
```

Source: `prompts/PHASE_03/PLAN_01/AMENDMENTS/04_FOLDER_ASK_API_FILE_CHAT_ROUTING.md`

```text
- **Verified prerequisites:** Amendments 01 (`Folder Scope`), 02 (`Authorized Multi-File Retrieval`), and 03 (`Unified Citations & Grounding`) are `VERIFIED` in the latest uploaded PLAN_01 CONTEXT/MANUAL. Amendment 03's approved Stage 02 passed a cached server-image rebuild, 178 packaged backend tests, real two-owner PostgreSQL/Qdrant/internal grounding, File Ask HTTP, production-SPA citation smoke, exact cleanup and preservation. These are inherited **recorded** checks; revalidate the actual checkout and targeted regressions.
```

### Additional relocated excerpts

Source: `AGENTS.md`

```text
- **Amendment 02:** `VERIFIED`; internal authorized multi-file retrieval has local, packaged, real PostgreSQL/Qdrant, cached BGE-M3 semantic/capacity and exact cleanup/preservation evidence. Numeric policy was outstanding at that completion; Amendment 04 now has the user-approved 12,000-token default. At that completion public Folder Ask was pending; Amendment 04 runtime API checks passed; the default-bridge preservation exception is accepted and documented.
```

Source: `AGENTS.md`

```text
- **Amendment 03:** `VERIFIED`; canonical source binding, request-local indexes, shared internal multi-file grounding, unified eight-field File Ask citations and client compatibility passed applicable local, packaged, real-store/HTTP/browser acceptance. Generation was deterministic; Folder API and File route passed Amendment 04 runtime checks; Amendment 04 is VERIFIED with an accepted default-bridge preservation exception. Folder UI/chat and PLAN_01 are VERIFIED under Amendment 05; Project RAG and Projects UI remain PENDING and PHASE_03 BUILDING. See [PLAN_01 CONTEXT](prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01_CONTEXT.md#amendment-03---2026-11-27---stage-02).
```

Source: `prompts/PHASE_03/PHASE_03.md`

```text
- **Amendment 02:** `VERIFIED` at the internal retrieval/evaluation boundary. Numeric policy was outstanding at that completion; Amendment 04 now has the user-approved 12,000-token default. No public Folder Ask was delivered by Amendment 02. PLAN_01 is now VERIFIED under Amendment 05; PHASE_03 remains BUILDING.
```

Source: `prompts/PHASE_03/PHASE_03.md`

```text
- **Amendment 03:** `VERIFIED`; canonical source binding, request-local grounding, unified eight-field File Ask citations and client compatibility passed applicable local, packaged, real-store/HTTP/browser and preservation acceptance. Generation was deterministic; at that completion public Folder Ask/new routes were pending; Amendment 04 runtime checks passed for the Folder API and File route; Amendment 04 is VERIFIED with an accepted default-bridge preservation exception. See [CONTEXT](PLAN_01/PHASE_03_PLAN_01_CONTEXT.md#amendment-03---2026-11-27---stage-02).
```

Source: `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01.md`

```text
- **Amendment 02:** `VERIFIED`; internal authorized multi-file retrieval has local, packaged, real-store, cached BGE-M3 semantic/capacity and exact cleanup/preservation evidence. At that completion public Folder Ask/new routes remained pending. Amendment 04 API/File route/token policy passed runtime checks; the preservation exception is accepted; Amendment 05 completed integrated PLAN acceptance; PLAN_01 is VERIFIED and PHASE_03 remains BUILDING.
```

Source: `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01.md`

```text
- **Amendment 03:** `VERIFIED`; canonical source binding, request-local grounding, unified eight-field File Ask citations and client compatibility passed applicable local, packaged, real-store/HTTP/browser and preservation acceptance. Generation was deterministic; at that completion public Folder Ask/new routes were pending; Amendment 04 runtime checks passed for the Folder API and File route; Amendment 04 is VERIFIED with an accepted default-bridge preservation exception. See [CONTEXT](PHASE_03_PLAN_01_CONTEXT.md#amendment-03---2026-11-27---stage-02).
```

Source: `AGENTS.md`

```text
- **Amendment 04 — `VERIFIED` with a documented preservation exception:** Folder API and sole `/drive/file/:id/chat` route passed packaged, real-store/HTTP and production-browser checks. Approved exact-input ceiling defaults to 12,000 (schema/Compose/private `.env`); sample live provider parity passed. Normal new image/container retained, original stopped states restored. Exact datastore cleanup and original images/cache passed; literal default Docker bridge identity changed, cause unestablished; the exception is accepted under the user-delegated assessment and approved closure plan. The literal comparison remains FAILED. Folder UI/chat and PLAN_01 are VERIFIED under Amendment 05 with fresh exact preservation; Project RAG and Projects UI remain PENDING and PHASE_03 BUILDING.
```

Source: `server/AGENTS.md`

```text
- **Current boundary:** Amendments 01–03 are `VERIFIED` for internal direct-folder resolution, authorized multi-file retrieval/evaluation, immutable source binding and shared grounding, unified eight-field File Ask citations and client compatibility. Local, packaged, separately approved real-store/HTTP/browser and exact preservation evidence is in [CONTEXT](../prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01_CONTEXT.md). Earlier generation was deterministic; Amendment 05 separately verified bounded live generation. PLAN_01 is VERIFIED; PHASE_03 remains BUILDING. 12,000 input-token default is approved and runtime checks passed; Amendment 04 is VERIFIED with an accepted default-bridge preservation exception. Project CRUD passed packaged/native acceptance and is deployed under PLAN_02 Amendment 02; Amendment 02 is VERIFIED with the accepted bridge-ID preservation exception.
```

Source: `client/AGENTS.md`

```text
- **Verified client boundary:** Amendment 03 unified eight-field File Ask validation/rendering, escaped canonical filename/original chunk details and focused production-browser/session isolation acceptance; see [CONTEXT](../prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01_CONTEXT.md#amendment-03---2026-11-27---stage-02). Amendment 04 sole File chat route passed 36 production-browser checks; the default-bridge preservation exception is accepted and documented. Folder UI/chat and PLAN_01 are VERIFIED after Amendment 05 production-browser/runtime acceptance and exact preservation.
```

Source: `client/AGENTS.md`

```text
- **File route runtime checks passed:** Sole nested source route `drive/file/$id/chat/route.tsx`, generated links, deep-link/reload/history, readiness, streamed citations, account switching and public logout flow passed production-SPA acceptance. No automatic Ask replay; Folder composer/chat is VERIFIED under Amendment 05 after completed Stage 02 runtime acceptance and exact preservation checks. Amendment 04 is VERIFIED with an accepted default-bridge preservation exception.
```

Source: `server/AGENTS.md`

```text
- `GeminiFlashProvider.preflight` counts the exact assembled Unicode input/model before SSE/generation. Default 12,000 is approved and forwarded through Compose/private `.env`; 11,999/12,000/12,001 boundaries passed actual HTTP with deterministic SDK instrumentation. Excess => approved 413 GENERATION_INPUT_LIMIT_EXCEEDED; count failure => sanitized 502. No clipping or heuristic.
```

Source: `prompts/PHASE_03/PHASE_03.md`

```text
- **Evidence:** PHASE_01/02 results are historical. [PLAN_01 CONTEXT](PLAN_01/PHASE_03_PLAN_01_CONTEXT.md) records verified internal resolution/retrieval, local/packaged/real-store acceptance, BGE-M3 semantic/capacity measurements and exact preservation. Folder API/File route runtime checks passed; Amendment 04 is VERIFIED with an accepted default-bridge preservation exception; Folder UI/chat and PLAN_01 are VERIFIED under Amendment 05; Projects and PHASE-wide product acceptance remain outstanding; Amendment 03 verified shared grounding, File Ask citation migration and focused browser compatibility.
```

Source: `.agents/skills/rag/SKILL.md`

```text
- Deterministic guard tests and actual HTTP cover below/equal/above 12,000. Cached SDK 3.4.0/configured gemini-3.8-flash counts matched actual Interactions input usage on two measured synthetic samples (248 and 11,578), not a universal parity guarantee. Six counts/two capped generations consumed the provider allowance. Amendment is VERIFIED with an accepted default-bridge preservation exception.
```

Source: `.agents/skills/rag/SKILL.md`

```text
Project endpoints remain pending.
```

### Status alignment excerpts

Source: `prompts/PHASE_03/PHASE_03.md`, `prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01.md`

```text
- Public `POST /folders/{folder_id}/ask` and sole File browser route `/drive/file/:id/chat` passed packaged, actual HTTP and production-SPA acceptance. Old File route is removed without alias/redirect. At Amendment 04 completion, Folder composer/chat and Projects were PENDING; Amendment 05 has now VERIFIED Folder Chat and integrated PLAN_01 acceptance; PHASE_03 remains BUILDING.
```

Source: `AGENTS.md`

```text
**Verified foundation; Folder API and UI `VERIFIED`, Project integration `PENDING`:**
```

### Original wording for revised summaries

The following original lines complete the exact archive where a summary was revised in multiple steps. Their superseded status and scope statements are historical.

Source: `AGENTS.md`

```text
- **Amendment 03:** `VERIFIED`; canonical source binding, request-local indexes, shared internal multi-file grounding, unified eight-field File Ask citations and client compatibility passed applicable local, packaged, real-store/HTTP/browser acceptance. Generation was deterministic; Folder API and File route passed Amendment 04 runtime checks; Amendment 04 is VERIFIED with an accepted default-bridge preservation exception. Folder UI/chat and PLAN_01 are VERIFIED under Amendment 05; Projects remain PENDING and PHASE_03 BUILDING. See [PLAN_01 CONTEXT](prompts/PHASE_03/PLAN_01/PHASE_03_PLAN_01_CONTEXT.md#amendment-03---2026-11-27---stage-02).
```

Source: `AGENTS.md`

```text
- **Amendment 04 — `VERIFIED` with a documented preservation exception:** Folder API and sole `/drive/file/:id/chat` route passed packaged, real-store/HTTP and production-browser checks. Approved exact-input ceiling defaults to 12,000 (schema/Compose/private `.env`); sample live provider parity passed. Normal new image/container retained, original stopped states restored. Exact datastore cleanup and original images/cache passed; literal default Docker bridge identity changed, cause unestablished; the exception is accepted under the user-delegated assessment and approved closure plan. The literal comparison remains FAILED. Folder UI/chat and PLAN_01 are VERIFIED under Amendment 05 with fresh exact preservation; Projects remain PENDING and PHASE_03 BUILDING.
```

Source: `AGENTS.md`

```text
**Verified foundation; Folder API and UI `VERIFIED`, Project integration `PENDING`:** File Ask and internal resolution/retrieval/grounding are VERIFIED. Public Folder API passed runtime checks under Amendment 04; Amendment 04 is VERIFIED with an accepted default-bridge preservation exception. PLAN_01 integrated acceptance verified Folder UI/chat under Amendment 05. Project membership belongs to PLAN_02; Project Ask scope resolution belongs to PLAN_03.
```

Source: `.agents/skills/rag/SKILL.md`

```text
_The values are synthetic; the eight-field response is implemented and verified for File Ask. Folder endpoint is VERIFIED; runtime checks passed, with an accepted Amendment 04 default-bridge preservation exception. Project endpoints remain pending._
```
