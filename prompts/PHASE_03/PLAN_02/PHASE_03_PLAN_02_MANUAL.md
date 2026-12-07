# PHASE_03_PLAN_02 — Manual

## 1. Stage 01 prerequisites

1. Confirm the approved Amendment, checkout `phase-03/plan-02`, existing edits and Stage 01 permission.
   Expected: preserve all prior edits and migration history; no Git mutation.
2. Obtain separate installed-schema inspection permission. If starting PostgreSQL is necessary, obtain that scope and preserve its original state. Read revision and File/Folder catalog constraints/indexes in a read-only transaction; never use a live Alembic command for this preflight.
   Expected: `0002_drive`, qualifying Folder target and no File target, consistent with predecessor source. Unexpected drift blocks coding. The approved correction belongs to `0003_projects`.

## 2. Local deterministic checks

1. From `server/`, use the existing `.venv\Scripts\python.exe` and local ignored `.env.test`. On another checkout, provision `.env.test` from `.env.example`, preserving every heading, key and blank line, and populate every key with schema/Compose defaults and fake credentials. Use PostgreSQL host `127.0.0.1`, port `5432`, database/user `atlas_test`, password `fake-test-password`; Qdrant URL `http://qdrant:6333`; application port `8000`, logging `INFO`, origin `http://localhost:5173`; cookie Secure `false`, a fixed fake signing secret of at least 32 UTF-8 bytes, Gemini model `test-gemini-model` and key `replace-with-your-gemini-api-key`.
   Expected: 44 nonblank values, complete template layout preserved and `git check-ignore server/.env.test` succeeds from repository root. The fixture is intentionally absent from Git; configuration tests require its local provisioning. Private `.env`, blank `.env.example` and production loading remain unchanged.
2. Avoid `python -m tests.run` until its real-model upload probes have an approved offline/package environment.
   Expected: no model download, live-store access or provider invocation in Stage 01.

Sections 1–9 retain historical Amendment 01/02 local evidence and pre-execution proposals. Section 10 records executed Amendment 02 Stage 02 native acceptance, normal migration/deployment/consolidation and the initial pending preservation disposition. Section 11 records the subsequent owner-approved exception and VERIFIED closure. Do not rerun predecessor expectations against the now-upgraded normal database.

## 3. Reproduce the implemented local checks

1. From `server/`, disable model network fallback:

   ```powershell
   $env:HF_HUB_OFFLINE='1'
   $env:TRANSFORMERS_OFFLINE='1'
   ```

   Expected: no change to private `.env`. The command below loads only fake fixture settings into this Python process; tests inject their own stores/credentials. Offline flags prevent model download fallback; they are not a substitute for inspecting a test's side effects.

2. Run the deterministic regression selection, including configuration tests:

   ```powershell
   @'
   import os
   import sys
   import unittest
   from pathlib import Path
   from dotenv import dotenv_values

   for name, value in dotenv_values('.env.test').items():
       if value is not None:
           os.environ[name] = value
   names = ['tests.' + path.stem for path in sorted(Path('tests').glob('test_*.py')) if int(path.name.split('_')[1]) == 1 or int(path.name.split('_')[1]) >= 6]
   suite = unittest.defaultTestLoader.loadTestsFromNames(names)
   result = unittest.TextTestRunner(verbosity=1).run(suite)
   sys.exit(0 if result.wasSuccessful() else 1)
   '@ | .\.venv\Scripts\python.exe -
   ```

   Expected: 367 tests pass (12 Project tests included), without configuration-class exclusions. Evidence is local, mocked/SQLite/in-memory; no native PostgreSQL Project integrity, live HTTP, packaging or provider claim. Tests 02–05 and `tests.run` retain their real-model/extraction boundaries and were not run.

3. Review the configuration correction and historical failures in CONTEXT.
   Expected: populated-fixture readers now use `.env.test`; template-presence/inventory/layout checks retain their original purpose. The earlier 364-test failure and 342-test qualified pass remain historical evidence. The new 367-test pass resolves A06 for applicable local checks; native/package acceptance remains pending.

4. Inspect the graph and render PostgreSQL SQL offline:

   ```powershell
   .\.venv\Scripts\python.exe -m alembic heads
   .\.venv\Scripts\python.exe -m alembic history
   .\.venv\Scripts\python.exe -m alembic upgrade head --sql
   .\.venv\Scripts\python.exe -m alembic upgrade 0002_drive:0003_projects --sql
   .\.venv\Scripts\python.exe -m alembic downgrade 0003_projects:0002_drive --sql
   ```

   Expected: one head `0003_projects`; old revisions unchanged. Upgrade establishes `uq_files_id_owner_id` before dependent memberships and creates exactly three Project tables/two reverse indexes. Downgrade removes associations before Project/File targets, preserving old tables/enum/rows. These commands render SQL only; omitting `--sql` is not authorized in Stage 01.

5. Check syntax and documentation:

   ```powershell
   .\.venv\Scripts\python.exe -m compileall -q app/models/postgres migrations/versions tests
   ```

   For the supplied Project-test diagnostics, the existing cached Pyright was run with the project interpreter and installed Pylance typeshed:

   ```powershell
   node "$env:LOCALAPPDATA/Temp/atlas-pyright-verification-20261009/_npx/110e52990071af13/node_modules/pyright/dist/pyright.js" --pythonpath .venv/Scripts/python.exe --typeshedpath "$env:USERPROFILE/.vscode/extensions/ms-python.vscode-pylance-2026.4.1/dist/typeshed-fallback" tests/test_33_projects.py
   ```

   Expected: zero errors, warnings and information diagnostics. These are machine-local existing tool paths; no tool/dependency installation is required by this change. Runtime tests/compilation alone do not establish type-check success.

   From `client/`, run:

   ```powershell
   bun run format:check
   ```

   From repository root, run:

   ```powershell
   git -c core.safecrlf=false diff --check
   ```

   Expected: syntax and format checks pass; current application OpenAPI remains 19 operations with no Project path, metadata registers eight tables. No Python typing/lint configuration or new tool installation is implied. Client application source remains unchanged; only its milestone documentation changed.

## 4. Installed predecessor preflight — executed with separate approval

1. Identify the active context and Atlas container states using approved read-only Docker access. Inspect only identity/state/image/Compose labels, not complete environment output.
   Expected for the recorded run: `desktop-linux`; original Atlas services stopped; `atlas-postgres-1` identity begins `13d42b7c02d1`, image `postgres:18.6`.
2. Only under the separately granted start/stop scope, start that PostgreSQL container and pipe catalog SQL into `docker exec -i atlas-postgres-1` using `psql -X -v ON_ERROR_STOP=1` and existing container credentials without printing them. Begin with `BEGIN TRANSACTION READ ONLY`; read `alembic_version`, `pg_constraint`, `pg_index`/`pg_class`/`pg_namespace`, and public table names; finish with `ROLLBACK`.
   Expected: installed `0002_drive`; five application tables; `uq_folders_id_owner_id` validated/non-deferrable with valid, ready, immediate, non-partial index over `(id, owner_id)`; no equivalent File composite target. A UUID-only PK is not the required target. Do not query canonical row contents or execute migration DDL.
3. Stop the same container if its approved original state was stopped and confirm its identity/state.
   Expected: original stopped state restored; no source-schema or data mutation. This preflight is not native Project acceptance or an exact Stage 02 datastore/Docker preservation run.

## 5. Stage 01 proposal — historical, before Stage 02 approval

The following proposal and unrun qualifications describe the Stage 01 checkpoint. Stage 02 was subsequently approved and completed; Section 7 supersedes these qualifications for the recorded run. New runs and normal deployment still require their own authorization.

1. Review Stage 01 source, the configuration-test correction and actual results, A01–A22 and all eight documentation rows before granting any Stage 02 operations.
   Expected: Amendment 01/PLAN_02/PHASE_03 remain BUILDING. Reviewer acknowledgement of the RAG document no-op is still pending; no blanket permission or historical preservation waiver applies.
2. Agree the exact `desktop-linux` Atlas services, package build, disposable database name, private ledger/baseline location, synthetic SQL writes, cleanup and start/stop restoration. Capture fresh full relevant PostgreSQL/global-role, Qdrant and Docker inventories before mutations; establish fixture/database absence.
   Expected: authorize only named resources; no prune, FORCE database drop, shared reset, collection/index mutation, provider call or unrelated service change. Normal database migration/server promotion is excluded by default and needs its own explicit target-specific approval if later required.
3. After affected-image build permission, build the server with root `docker compose --env-file server/.env -f compose.yml build server`. Compare packaged models/migration/Alembic/application/config inputs with the reviewed checkout and run the approved deterministic tests in that image.
   Expected: package parity with no application-source overlay; preserve existing images/cache/model layers. Do not recreate/promote the normal server automatically.
4. With the exact disposable name agreed, run the reviewed packaged helper using its configured approved PostgreSQL connection and a fresh private ledger path:

   ```text
   python -m tests.projects_live --database atlas_projects_verify_<approved_32_lowercase_uuid_hex> --ledger <approved_private_ledger.json> --execute
   ```

   Expected: name is absent, is not configured normal DB, ledger is newly created exclusively, every fixture UUID is recorded before insertion. Existing DB/ledger reuse fails closed. This command has NOT been executed; replace placeholders only within fresh explicit Stage 02 scope.

5. Verify the native matrix: fresh 0003 schema; disposable downgrade to exact 0002; seeded predecessor preservation on upgrade; committed direct SQL ownership/dangling/null/duplicate rejection and rollback; independent overlaps/empty/duplicate-name Projects; association/Project/source deletion direction; retained status-only links and unchanged Project timestamps; downgrade/re-upgrade preservation.
   Expected: native catalog/ORM comparison is empty at each revision. The helper never migrates/downgrades the normal DB or invokes Qdrant, application HTTP, providers, ingestion or full Drive deletion. Normal pipeline compensation/concurrency remains later workstream acceptance.
6. Confirm only the helper-owned, successfully created disposable DB is dropped without FORCE; confirm absence and independently compare fresh full datastore/Docker inventories, accounting only for approved additive package/schema differences. Restore approved original service states.
   Expected: literal comparisons recorded; failures/blocked cleanup remain failures. The private ledger remains available for recovery. No automatic VERIFIED status from stdout, helper code, unit tests or historical exceptions.
7. Record actual commands/results and independently reconcile A01–A22, affected PLAN criteria and all eight documents.
   Expected: native/package checks and human dispositions resolve required gates before Amendment verification. PLAN_02 and PHASE_03 remain BUILDING; no next Amendment, Git operation or provider invocation is authorized automatically.

## 6. Stage 01 human review checkpoint — historical

1. Review source, local results, the resolved A06 correction and unrun native/package gates in CONTEXT.
   Expected: Stage 01 persistence coding and applicable local checks are complete; deployment/native integrity remain unverified, and human documentation review is pending.
2. Observe the required boundary:
   Expected: **STOP — awaiting human code review and separate Stage 02 GO.**

## 7. Stage 02 — executed packaged and disposable native acceptance

1. Confirm the reviewed scope and privately retained execution artifacts.
   Expected: `desktop-linux`, branch `phase-03/plan-02`; existing Atlas server/PostgreSQL/Qdrant and unrelated MongoDB containers originally stopped. Evidence directory: `server/.venv/phase03-plan02-am01-stage02-2e648186a312428e9ee1929e963b7b0e/`. It contains private baselines, the execution-only `audit.py`, logs and exclusive ledgers. Do not overwrite or blindly replay this directory; another run needs a fresh authorized target/evidence directory and absence checks.
2. Capture Docker identities/images/layers/networks/volumes/cache and source hashes; start only the existing PostgreSQL/Qdrant containers. Confirm installed `0002_drive`, the qualifying Folder composite target and absent File target. Capture a full normal-database dump, global roles/privileges, database inventory, and complete Qdrant configurations/indexes/aliases/payloads/vectors.
   Expected: normal database inspected only; 84 original cache records ledgered. Normalize only dump-generated restriction tokens and optional dump timing comments for logical comparison, retaining schema, rows, ownership and privileges. Private data/credentials never enter tracked evidence.
3. Build only the server candidate. The normal Compose build missed the old cache and was canceled before model-download stages. The successful build uses the retained `atlas-server:am04-candidate` image, first verified to equal original image `sha256:1c7266126092325ef607ec32ec59f7a6114a6328f31a7db39f2900dd8c33e47c` and to contain identical requirements. The execution-only Dockerfile copies reviewed `app`, `alembic.ini` and `migrations` and retains the configured PORT.

   ```powershell
   $python = 'server/.venv/Scripts/python.exe'
   $audit = 'server/.venv/phase03-plan02-am01-stage02-2e648186a312428e9ee1929e963b7b0e/audit.py'
   & $python $audit derive
   & $python $audit package
   ```

   Expected for the recorded run: candidate tag `atlas-server:projects-am01-stage02`, image `sha256:44fdee8cebd3b47597790809c2a49504b1340cfab21aa211eeedcdaf2e98aa95`; original 19 layers retained as an exact prefix of 23 layers, and all 96 packaged application/migration/dependency/configuration files match the checkout. Build uses `--pull=false --network=none`; no dependency or model download in this successful build. Production Dockerfile/Compose/dependencies remain unchanged. Normal image tags and normal server container are not promoted.

4. Run the packaged deterministic selection with no network, fake fixture settings and read-only test/reference mounts. Mount no application or migration source. The fake `.env.test` also supplies the test `.env`; no private credentials are exposed to isolated regressions.

   ```powershell
   & $python $audit regression complete
   ```

   Expected: 367 tests pass, 19 API operations and no Project route. Tests 02–05/real-model upload runner are outside this selection. Actual HTTP/browser/provider acceptance is not claimed; normal deployment was excluded and no public Project operation exists.

5. Execute the native helper inside that immutable candidate on the existing `atlas` network, with PostgreSQL credentials passed privately by environment variable name and unrelated settings from the fake fixture. Use only database `atlas_projects_verify_2e648186a312428e9ee1929e963b7b0e` and a fresh exclusive ledger. The final run used:

   ```text
   python -m tests.projects_live --database atlas_projects_verify_2e648186a312428e9ee1929e963b7b0e --ledger /verification/ledger-retry2.json --execute
   ```

   Expected: direct fresh upgrade to 0003; dispose/drop only that successfully created empty test database, prove absence and recreate the same owned target; independent fresh upgrade to 0002; seed ledgered predecessor rows; upgrade to 0003; exact schema/data checks, committed native rejection/cascades, downgrade to 0002 and re-upgrade with predecessor preservation. Cleanup disposes connections, drops only the successfully created test target without FORCE and verifies absence. The first failure log/ledger and all later run artifacts remain preserved.

6. Compare fresh full logical datastore baselines, restore the same two datastore containers to stopped, and compare Docker resources/source after temporary test containers are removed. The recorded final audit commands were:

   ```powershell
   & $python $audit compare complete
   & $python $audit restore
   & $python $audit final complete
   git -c core.safecrlf=false diff --check
   ```

   Expected: normal PostgreSQL dump, globals and database inventory match; complete Qdrant state matches; original containers/configuration/states, networks, volumes, images/tags and all 84 original cache records are retained. Ten additive cache records and one candidate image are allowed. No historical preservation exception is reused.

7. Review CONTEXT's actual native failures/corrections, A01–A22 ledger and eight-document reconciliation.
   Expected: Amendment 01 is VERIFIED for packaged/disposable-native persistence. Normal database remains at 0002 and original server container remains stopped/unpromoted. PLAN_02/PHASE_03 stay BUILDING; no Git operation, normal migration, Project API implementation or next workstream starts automatically.

## 8. Amendment 02 Stage 01 — executed local procedure (2026-12-06)

- Explicit owner authorization: “Yes, implement Stage 01”. Checkout `phase-03/plan-02`, HEAD `3d461338330a98bbc4dfda8f9afad2eab031ba13`, index empty. No Docker access or live-store operation in this stage.
- Use the existing fake `.env.test` and offline flags from Section 3. Keep private `.env`, blank `.env.example`, build/dependency inputs and all models/migrations unchanged. Earlier counts and runtime results in Sections 1–7 remain historical Amendment 01 evidence.
- Focused command: run the Section 3 Python loader with names `['tests.test_34_projects_crud', 'tests.test_26_api']`. Initial focused execution passed 27 tests in 2.424 seconds (before the additional inherited-OpenAPI comparison test). Final full selection below includes that comparison.
- Full command: use the exact Section 3 deterministic loader (`test_01` and `test_06` onward), including configuration classes and new Project tests. Observed: **392 tests PASS**, 38.039 seconds suite time, exit 0. Exclude tests 02–05 and `tests.run`; no extraction/real-model/provider/live-store acceptance is inferred. Private log and module/count summary: `server/.venv/am02-stage01/regression.log` and `regression.json`.
- Replace Section 3's historical Pyright file arguments with `app/schemas/projects app/pipeline/projects.py app/routers/projects.py app/errors/project.py app/errors/api.py app/main.py tests/test_34_projects_crud.py tests/test_26_api.py tests/projects_crud_http.py`. Use the same cached CLI/interpreter/typeshed. Final result: **0 errors, 0 warnings, 0 informations**, exit 0. Initial test typing diagnostics were corrected using `model_validate` for deliberately invalid inputs, explicit request kwargs, optional config lookup and conventional `self` names; no production type suppression.
- Syntax command from root: `server/.venv/Scripts/python.exe -m compileall -q server/app/schemas/projects server/app/pipeline/projects.py server/app/routers/projects.py server/app/errors/project.py server/app/errors/api.py server/app/main.py server/tests/test_34_projects_crud.py server/tests/test_26_api.py server/tests/projects_crud_http.py`. Exit 0. Run `git -c core.safecrlf=false diff --check` from root; exit 0.
- Source/document audit: `server/.venv/Scripts/python.exe server/.venv/am02-stage01/audit.py` from root (private retained verification script), followed by `git -c core.safecrlf=false diff --check`: PASS. Scoped client documentation formatting: `.\node_modules\.bin\prettier.exe --check AGENTS.md` from client, PASS. Prepared native helper import/invalid normal-target and method guards PASS before engine.connect; no live execution.
- The API inventory is **24 source operations**, including exactly five Projects and the unchanged inherited 19 operation/component documents. Only POST/PATCH define Project JSON bodies. New error: `404 PROJECT_NOT_FOUND` / `Project not found`. Shared `current()` remains unchanged; missing/unverified users yield `401 INVALID_ACCESS_TOKEN` before validation. Authentication-flow 403 is preserved.
- Local proof covers metadata DTOs, complete owner lists, two-owner privacy, immutable identity/creation, omitted/cleared description, same-value timestamp updates, Project-only DELETE, repeated 404, SQL owner predicates/compiled PostgreSQL FOR UPDATE, no explicit read locks, one authentication call per route and rollback on flush/commit failures. SQLite does not prove native association cascade or lock waits.
- `tests/projects_crud_http.py` is prepared verification-only tooling, not a discovered test or production dependency. `serialization(...)` accepts an approved isolated database name, engine, native HTTP origin, real synthetic owner credential, distinct ledger-owned Project for PATCH/DELETE and private checkpoint callback. It validates the actual DB, acquires an independent row lock, observes `pg_stat_activity` plus `pg_blocking_pids` with a bounded deadline, commits the lock holder, then checks HTTP and committed-row ordering. Import/type/syntax checks only; **native execution NOT RUN**.

## 9. Amendment 02 Stage 02 — historical pre-execution proposal

At the Stage 01 STOP these names were reserved only, and the following proposal was NOT AUTHORIZED / NOT RUN. The owner subsequently approved the plan and instructed execution; Section 10 records actual absence checks, operations, results and failures. Preserve this proposal as history; its names are no longer unused resources. Prior approvals never authorize a future rerun.

| Surface               | Proposed action / approval boundary                                                                                                                                                                                                                                                     |
| --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Candidate             | `atlas-server:projects-am02-stage02`; build only server from retained AM01 base `sha256:44fdee8cebd3b47597790809c2a49504b1340cfab21aa211eeedcdaf2e98aa95`, after exact identity/dependency/input compatibility check; offline `--pull=false --network=none`, no app/migration overlay   |
| Isolated DB           | `atlas_projects_verify_7636c326f9e3480cab70977189463914`; prove absent before create, apply only existing `0003_projects`; ledger fixtures before writes; exact drop without FORCE after disposing connections and independent absence check                                            |
| Recovery rehearsal DB | `atlas_projects_verify_f1873a5cdca64ef19cc3b2cce2d16117`; prove absent, restore private backup here only, verify schema/data/roles/privileges recovery, then exact owned cleanup; no normal restore/downgrade                                                                           |
| Temporary server      | `atlas-projects-am02-7636c326f9e3480cab70977189463914`, normal production entrypoint, explicit isolated DB configuration, existing Atlas network after identity check; native HTTP bound only `127.0.0.1:18002` after availability check; remove exact run-owned container after Gate 1 |
| Evidence/backup       | `server/.venv/am02-stage02-7636c326f9e3480cab70977189463914` (private ignored directory); full logical PG backup plus globals, complete Qdrant and Docker baseline, source/package hashes and exclusive ledgers; retain recoverable backup after deployment                             |
| Retained services     | Start only existing `atlas-postgres-1` and `atlas-qdrant-1` as needed; no rebuild/recreate/pull/datastore mutation beyond approved PG schema/fixtures; original states restored unless owner changes disposition                                                                        |
| Normal target         | Existing configured Atlas database on retained PG service, exact name/identity resolved privately from effective config; require actual predecessor `0002_drive` and catalog match before DDL; never use `atlas_test` as a substitute                                                   |
| Normal server         | Retain old image/rollback refs; approved maintenance window prevents writes, stop only normal server if running, tag accepted candidate `atlas-server:latest`, recreate only `atlas-server-1` with no build/pull and existing configuration/network/datastores                          |

### Required order and approvals

1. **Fresh baseline/build authority:** Approve scoped Docker inspect, retained service start/stop, source-matched candidate build, offline packaged deterministic tests, temporary server/network/HTTP binding, both exact disposable DBs and synthetic fixture writes/cleanup. Capture full PG dump/globals/database inventory, complete Qdrant content/config/aliases and Docker images/tags/containers/networks/volumes/cache IDs; record every old server image/container reference and original state. No Qdrant writes, provider calls, model downloads or datastore replacement. If cached startup assets/collection are incompatible, STOP.
2. **Gate 1 — isolated acceptance:** Apply the existing migration explicitly to the approved absent-before isolated DB. Run immutable candidate with normal production startup and actual native HTTP; verify its connection target before writes. Seed two verified owners plus unverified/missing-user auth cases; record dedicated fixture IDs/emails/names before insertion. Prove all five statuses/DTOs, duplicates/empty lists, same-value PATCH, description clearing, missing/foreign equivalence, invalid-token/user auth before invalid JSON/path/query and no unauthorized mutations. Seed same-owner typed memberships directly in SQL (no membership endpoint), overlapping/shared sources, unrelated Projects and links; PATCH preserves exact rows and DELETE cascades only selected associations. Invoke the prepared lock probe for separate ledger-owned PATCH and DELETE Projects with independent PG sessions and bounded observed wait checkpoints. Clean exact fixtures/temp container/DB, prove absence and unchanged normal PG/Qdrant. Gate 1 must PASS.
3. **Normal backup/migration authority:** Approve maintenance window, private full backup and recovery rehearsal on the exact recovery DB before normal DDL. Preserve old image/rollback refs. Restore only the database backup into the isolated recovery target using existing roles; verify restored data/schema/privileges and compare the retained global-role definitions read-only. Do not replay globals into the shared service or alter roles. Verify cleanup. Confirm actual normal predecessor/catalog again; use accepted package's `python -m alembic upgrade 0003_projects` against only the privately identified normal DB. No ad hoc SQL changes, normal downgrade/restore or retries through drift. Compare exact canonical rows/globals/unrelated schema, allowing only the approved File composite uniqueness, three Project tables/constraints/two indexes and revision transition. **Gate 2 must PASS.**
4. **Promotion/normal HTTP authority:** Approve tagging accepted immutable image as latest and recreating only normal server. Verify its image/config/connection and 24 native HTTP operations. Create exclusively ledgered synthetic owners and Project/source/link fixtures; repeat all five CRUD, privacy, validation, auth, metadata and cascade checks; run applicable inherited regressions. Clean only exact fixture IDs, preserving canonical rows and full Qdrant content/config. Verify package/deployment/preservation and retained backup before **Gate 3 PASS**. If baseline was stopped, stop the verified replacement and retain it for next normal start.
5. **Exact obsolete-server cleanup authority:** Only after Gate 3, remove the exact inspected old normal container if still present and obsolete Atlas tags/images listed below, plus run-owned temporary server resources. First inspect all dependent containers/tags/shared references. No force, broad prune, volume/network/cache/datastore deletion. Retag candidate to latest and remove its temporary candidate tag only after immutable parity verification. Final state must have exactly one Atlas server image/tag (`atlas-server:latest`) and one normal server container referencing it. Any shared reference that prevents safe cleanup is a blocker; retain/report it and seek changed approval.
6. **Final audit:** Exact allowed-delta PG and complete Qdrant comparisons, all datastore/container/volume/network identities, original cache IDs/unrelated resources and approved service states. Record exact removed resources, backup location, fixture absence and literal failures; reconcile A01–A27 and eight docs. Only complete acceptance can mark Amendment VERIFIED; PLAN/PHASE remain BUILDING.

### Historical server cleanup allow-list — revalidate, never infer current state

| Recorded obsolete image                                                   | Recorded tags / disposition after Gate 3                                                                                                                                                     |
| ------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `sha256:1c7266126092325ef607ec32ec59f7a6114a6328f31a7db39f2900dd8c33e47c` | Old `atlas-server:latest` (tag moves only during approved promotion), `atlas-server:am04-candidate`; old normal container `09733184b49a7c0a31a1fb1274232f07ecc4050f88f1af8f27860cb936cd8b7b` |
| `sha256:a05ec21590838e1893278a1105f672c79298ddb1372684b0f82a4139ac90f343` | `atlas-server:am03-candidate`, `atlas-server:am04-cached-base`                                                                                                                               |
| `sha256:44fdee8cebd3b47597790809c2a49504b1340cfab21aa211eeedcdaf2e98aa95` | `atlas-server:projects-am01-stage02`, retained build base until replacement accepted                                                                                                         |

These IDs/tags come from Amendment 01's private final resource artifact, not a fresh Docker observation. Remove only if separately approved, freshly matched and free of unrelated references. PG `postgres:18.6`, Qdrant and MongoDB images/containers, datastore volumes, all networks, original cache and unrelated resources are outside the removal allow-list. The only image needing build is the server; no client or datastore image rebuild.

**STOP — awaiting human code review and separate Stage 02 GO.**

## 10. Amendment 02 Stage 02 — executed procedure (2026-12-07)

**Historical completion checkpoint:** The pending/IMPLEMENTED dispositions below record the original stop before the owner accepted the exception. Section 11 is the current closure disposition; preserve the measured FAIL and prior chronology.

This section supersedes Section 9's pre-execution status. The owner approved the plan and instructed “Yes, implement Stage 02”. Deployment, native acceptance and consolidation passed; final default-bridge ID preservation comparison FAILED and owner disposition is pending. Amendment 02 is **IMPLEMENTED**, PLAN_02/PHASE_03 **BUILDING**. Historical predecessor commands and old candidate tags are not a current rerun recipe.

1. **Establish fresh authority and baseline before any writes.** Read root/server/client instructions and current Amendment/PLAN/CONTEXT. Confirm `phase-03/plan-02`, expected HEAD, empty index and preservation of every existing edit. Capture current source hashes, full private Docker inventory/configuration, original service states, complete normal PostgreSQL dump/globals/database inventory, and every Qdrant collection/config/index/alias/point/payload/vector. Inspect only required settings privately.
   Expected: exact approved retained identities; original three Atlas services stopped; compatible pre-existing Qdrant collection; actual normal predecessor `0002_drive` at the original run. Both approved disposable DB names and temporary server absent. Current installed normal revision is now **`0003_projects`**; never force a future run through the old predecessor expectation.

2. **Use fresh, exclusive run-owned verification resources.** This run used evidence root `server/.venv/am02-stage02-7636c326f9e3480cab70977189463914/`, isolated DB `atlas_projects_verify_7636c326f9e3480cab70977189463914`, recovery DB `atlas_projects_verify_f1873a5cdca64ef19cc3b2cce2d16117`, temporary server `atlas-projects-am02-7636c326f9e3480cab70977189463914` and `127.0.0.1:18002` → container 8080. Write ledgers before database/fixture creation; reserve synthetic owner IDs/email/name namespace before HTTP creation and register returned Project IDs immediately. Always verify actual database identity before fixture writes.
   Expected: no namespace reuse, fake `atlas_test` substitution, broad cleanup, unrelated deletion or secret output. Retain every failed-run ledger; cleanup only exact known IDs/owners. Final evidence shows all fixtures and both disposable DBs absent.

3. **Build only the server, preserving dependency/model layers.** Verified retained AM01 base was `sha256:44fdee8cebd3b47597790809c2a49504b1340cfab21aa211eeedcdaf2e98aa95`, then tagged `atlas-server:projects-am01-stage02`. Match requirements/constants/build inputs. The initial bare image-ID `FROM` failed registry resolution; successful private Dockerfile used the retained local tag with its exact immutable ID checked before and after:

   ```dockerfile
   FROM atlas-server:projects-am01-stage02
   WORKDIR /server
   COPY app ./app
   COPY alembic.ini .
   COPY migrations ./migrations
   ```

   ```powershell
   docker build --pull=false --network=none --progress=plain -f server/.venv/am02-stage02-7636c326f9e3480cab70977189463914/Candidate.local.Dockerfile -t atlas-server:projects-am02-stage02 server
   ```

   Expected / observed: exit 0; accepted image `sha256:962f21851046ec42d887cb955b0414fa750680bad6c38bcbe088d67f33b2322c`; all 104 app/migration/Alembic/requirements files exactly match current source; original 23 layers preserved as candidate's 27-layer prefix; production config unchanged. No dependency installation/model download, client/datastore rebuild or app-source overlay. **The AM01 and temporary AM02 tags were subsequently removed as approved**; do not rerun this historical build command against absent tags. Future revalidation must select a freshly inspected authorized base/current image.

4. **Run packaged deterministic regression with fake settings and no network.** The retained private runner's `regression` action used the immutable candidate with `--network none`, read-only tests/fake/template/build-source mounts, fake `.env.test` loaded process-locally, `HF_HUB_OFFLINE=1` and `TRANSFORMERS_OFFLINE=1`. Select `test_01` and every `test_06` onward, including configuration classes; exclude tests 02–05 and `tests.run` for their real-model/extraction boundaries.
   Expected / observed: **392 tests pass**, 14.803 seconds suite time, exit 0; exact 24 application operations, five Projects and all 19 inherited contracts. No app/migration mount or live dependency. Evidence: `packaged-regressions.log/json`, `package-parity.json` and `candidate-build.json`.

5. **Gate 1: isolated production startup and real HTTP/PG acceptance.** Create only the approved absent-before isolated DB; run packaged `python -m alembic upgrade 0003_projects` explicitly against it and `tests.postgres_live.schema(engine, '0003_projects')`. Confirm exact native eight-table catalog. Start immutable candidate using production command/lifespan, existing network, no mounts, private production settings with only DB override and offline flags, loopback 18002 binding. First verify existing compatible Qdrant collection so startup cannot create it; verify native host health and actual DB connection from the candidate before writes.
   Expected / observed: **162 assertions pass**, including complete 105-row owner list, duplicates/empty collections, exact DTOs/committed rows, auth-before-invalid-JSON/path/query, strict 422, foreign/missing 404 equivalence, no unauthorized mutation, supplied/omitted/null/same-value metadata, native association-only cascade and two independent observed lock waits. `tests.projects_crud_http.serialization` uses separate blocker/observer connections, real HTTP worker, bounded `pg_stat_activity`/`pg_blocking_pids` wait observation, then controlled commit and final-row assertions; elapsed sleep alone never passes. No membership API is invoked.

6. **Run applicable inherited native smoke and exact Gate 1 cleanup.** Verify health, identity, Folder root/nested reads and metadata, File read/metadata, ownership/readiness/validation, empty-Folder and zero-point-ready-File exact fallback/citations/done. Count synthetic File points before Ask; no evidence means no generation/provider call. Explicitly close Qdrant clients; they do not support the context-manager protocol in the installed version. Finally delete only pre-ledgered/returned synthetic IDs, compare every canonical row to entry, stop/remove only temporary server, dispose connections and drop exact isolated DB without FORCE; independently confirm absence.
   Expected / observed: isolated matrix and cleanup exit 0; complete normal PG/globals/DB inventory and Qdrant comparison PASS before normal DDL. Gate 1 native/data acceptance passes; overall Docker resource qualification is subject to step 12's literal network failure. Failed import/context-manager harness attempts and their cleanup are retained in CONTEXT/private logs, not hidden as successful runs.

7. **Prove recovery before normal DDL.** Keep normal server stopped, confirm actual normal identity/predecessor and no other client sessions; check local/PG storage capacity. Use retained PostgreSQL's `pg_dump -Fc` for the full normal database and `pg_dumpall --globals-only` for private role metadata. Store protected ignored backup with checksum. Prove recovery DB absent, create it using existing roles, feed the retained custom dump into `pg_restore --exit-on-error`, and compare complete normalized restored dump plus database ownership/encoding/locale/ACL to baseline. Compare globals read-only; **never replay globals or change shared roles**. Dispose/drop only exact recovery DB; prove absence and unchanged normal/Qdrant baseline.
   Expected / observed: PASS. Retained `normal-before-0003.dump` is 12,294 bytes, SHA-256 `797feab8e3442a66d28ad050f4aada82932b98b46641ce2d5fbeae933231a189`; `globals-before.sql`, inventory, private before/after evidence and recovery result retained. Never print or commit backup contents. This backup remains the pre-migration recovery artifact; no normal restore/downgrade was attempted or approved.

8. **Gate 2: explicit normal migration using the accepted package.** Reconfirm actual normal `0002_drive`, stopped normal server, checksum and exact pre-DDL baseline. Run accepted image's `python -m alembic upgrade 0003_projects` against only the privately configured normal target. Recheck exact eight-table ORM/native schema, approved composite constraints/indexes and empty new Project tables.
   Expected / observed: exit 0; normal revision **`0003_projects`**. Existing canonical data/schema/ownership/privileges/globals/DB inventory and full Qdrant preserved. Only File composite UNIQUE, three Project tables/their constraints, two reverse indexes and Alembic revision transition differ. The protected dump comparison excludes precisely those additions and normalizes nonsemantic dump markers/blank lines. Gate 2 PASS; no new migration/ad hoc DDL, retry through drift, downgrade or normal restore.

9. **Promote only after Gates 1–2.** Keep historical images and rollback tags; tag accepted image as latest. This run executed from root:

   ```powershell
   docker compose --env-file server/.env -f compose.yml up -d --no-build --pull never --no-deps --force-recreate server
   ```

   Expected / observed: exit 0; only normal server replaced. Accepted image and unchanged effective normal environment/ports/command/target, no app mount; original PG/Qdrant containers/images/volumes retained. New normal container `f7212556cac818cabb1c2c3a7364434ea73e74d7f0875aa0ae52637cea4546bb`; native startup/dependency health and connection target passed. Normal matrix **148 assertions PASS**, exit 0, exact cleanup; 24 native operations and inherited smoke pass. Locks were proved in isolation, not rerun against normal.

10. **Gate 3 before cleanup.** Compare source/package/latest/container identity, backup checksum, complete allowed-delta normal PG and unchanged Qdrant; confirm every historical image and all original cache records still present. Retain chronological inventory before image removal.
    Expected / observed: Gate 3 deployment/data PASS; `gate3.json` and `resources-gate3.json` retained. Overall resource qualification still records step 12's network failure. No historical image was removed before this gate.

11. **Consolidate only exact approved server resources.** Inspect all tag/digest/container references first; permit same-image Atlas digest aliases only, reject unrelated/shared workload references. Remove AM01, am04-candidate, am03-candidate and am04-cached-base tags and their exact three approved old image IDs; prove absence. Old normal container is removed through server-only replacement. Remove temporary candidate tag after latest parity. No force, prune, network/volume/cache deletion or datastore recreation.
    Expected / observed: PASS; only one Atlas server image/tag `atlas-server:latest`, image `962f21851046ec42d887cb955b0414fa750680bad6c38bcbe088d67f33b2322c`, and one normal server container referencing it. Four total images/containers including untouched datastores/MongoDB; exact removed resources in CONTEXT and `cleanup-result.json`. Original immediate image rollback options are intentionally removed; retain verified database backup/recovery evidence.

12. **Final preservation and state audit; retain literal failures.** Repeat complete allowed-delta PG/Qdrant comparison after consolidation, then gracefully stop only replacement server/retained PG/Qdrant to restore original stopped states. Inspect final complete Docker inventory, unrelated resources, datastore/volume identities, networks and original cache IDs; verify source and backup hashes, Git HEAD/index and fixture absence.
    Expected / observed: PG/Qdrant/data/config/globals/volumes/datastore/unrelated resources PASS; all 91 original cache IDs retained, 98 final records; services restored stopped. **Default Docker `bridge` network ID comparison FAIL:** `b0047a3c3c67428a88eb4a4eb3ec4c972fd01e4d386427a6f6f40e10003d0a1b` → `3ed7fe44e09fcfdb9d9727ad7893e85cfabd505c9a1fbc8ae8f785c0109ded95`; all compared bridge configuration unchanged, Atlas and other networks exact. Cause unestablished. `final-resource-audit.json` correctly reports FAIL even though audit report generation exits 0. No bridge repair attempted; owner asked for a narrow recorded exception under Amendment Section 11. **Disposition pending.** Historical exceptions never transfer; no automatic acceptance or VERIFIED promotion.

13. **Documentation/checkbox closure.** Reconcile eight documents and exact criterion evidence. Preserve all historical results/failures and all 26 PLAN/19 PHASE IDs. Check only criteria supported by evidence; A18/A23/A25/A27 remain unchecked pending bridge disposition, A26 records completed documentation audit. No Git mutation or next workstream.
    Expected: Amendment **IMPLEMENTED**, PLAN_02/PHASE_03 **BUILDING** until explicit disposition permits closure. The final documentation audit and relative links/encoding/secret/pre-existing-edit/criterion checks are recorded in CONTEXT. No new browser/client build/provider/membership/lifecycle acceptance is inferred.

The private `execute.py` actions record the actual one-time order: `baseline`, `start`, corrected `build`, `regression`, `isolated_prepare`/corrected `isolated_start`, `isolated_health`, corrected `isolated_matrix`, `gate1`, `backup_rehearsal`, `normal_upgrade`, `promote`, `normal_health`, `normal_matrix`, `gate3`, corrected `consolidate`, `restore_states`, `final`. They are guarded, non-idempotent evidence tooling, not normal app commands; historical images are now removed and evidence files already exist. Any future live run requires a fresh approved target/resource/backup plan and adaptation to current installed state.

## 11. Amendment 02 — accepted exception and VERIFIED closure

1. Confirm the recorded owner instruction to mark VERIFIED if the issue does not block implementation/tests, followed by “Implement the plan” for closure with the narrow documented exception.
   Expected / observed: authorization applies only to this run's default-bridge ID change. Implementation, 392 packaged tests, 162 isolated and 148 normal native assertions already passed. No service or test rerun is required for this documentation-only disposition.
2. Retain the measured network result and its limits. Only the default `bridge` ID changed; configuration and Atlas network are preserved. Exact before/after IDs and unestablished cause remain in CONTEXT and the original private audit.
   Expected: literal comparison **FAIL**, accepted by owner exception; original audit/snapshots/logs/backup unchanged. No bridge recreation, wider preservation waiver or future permission is implied.
3. Reconcile Amendment status and criteria with the final appended CONTEXT ledger. Check A18/A23 with the resource qualification, A25 as **FAIL accepted by exception**, and A27 under its explicit exception allowance; retain every criterion's wording.
   Expected: Amendment 02 **VERIFIED with an owner-approved preservation exception**, all A01–A27 checked, PLAN_02/PHASE_03 **BUILDING**. Six membership operations and later work remain pending; historical pending/IMPLEMENTED records in Section 10 remain chronological evidence.
4. Run only scoped documentation checks: UTF-8/LF/whitespace, links, private-credential exposure, unchanged prior CONTEXT and non-task files, exact criteria/PLAN/PHASE IDs, client AGENTS formatting, `git -c core.safecrlf=false diff --check`, unchanged branch/HEAD/index and protected runtime artifacts.
   Expected: fresh closure audit PASS, no app/test/migration/env/build change, no Docker/runtime/provider/Git mutation. Store a new closure audit rather than overwriting the historical FAIL or pending-state audit.

   Executed from root: `server/.venv/Scripts/python.exe server/.venv/am02-stage02-7636c326f9e3480cab70977189463914/closure_audit.py`, exit 0; new `closure-20261207/documentation-audit.json` records PASS with 27 checked criteria and the literal network FAIL retained. Client `.\node_modules\.bin\prettier.exe --check AGENTS.md` and root `git -c core.safecrlf=false diff --check` also passed, exit 0. The private audit is tied to this entry baseline; future work needs a fresh baseline rather than overwriting its historical evidence.
