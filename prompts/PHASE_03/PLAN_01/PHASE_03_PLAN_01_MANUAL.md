# PHASE_03_PLAN_01 — Reproduction Manual

## 1. Current boundary

- **Current Amendment 04:** Stage 01 BUILDING; Folder API and canonical File chat route implemented locally; local checks pass, Stage 02 not started. Production token ceiling/parity remain open; nonempty File/Folder Ask fails closed while unset. See final Amendment 04 section.
- **Amendment 03:** VERIFIED historically; accepted image/container evidence is retained below, not a claim of Amendment 04 runtime verification.

- Amendment 01: `VERIFIED`; PLAN_01 / PHASE_03: `BUILDING`. Stage 01 review and separately authorized Stage 02 resolver acceptance are complete.
- Amendment 02: `VERIFIED`; Section 7 preserves local Stage 01/review history; Section 8 records separately approved packaged/real-store/semantic/capacity acceptance, cleanup recovery and preservation.
- Sections 2–5 preserve the historical local/review procedures. Section 6 records actual packaged/real PostgreSQL acceptance and restoration. SQLite/in-memory Qdrant/deterministic-provider regressions do not establish persistent Qdrant or live provider behavior.
- These procedures document execution, not standing permission for future live runs. Obtain applicable approval and a fresh resource/fixture inventory before another persistent acceptance run. Amendment 01 did not mutate Qdrant; Amendment 02 used exact-ledger synthetic points and an approved temporary collection. Neither stage ran migrations, model downloads, browser or Gemini calls.

## 2. Confirm checkout and internal interface

1. From the repository root, inspect Git state read-only.

   ```powershell
   git branch --show-current
   git rev-parse HEAD
   git status --short --untracked-files=all
   git diff --cached --stat
   ```

   Expected recorded checkout: `phase-03/plan-01`, HEAD `e332b2fc97370e038c88928177d1505faf2f8071`, empty staged diff. Preserve user changes; do not switch, stage, commit or clean automatically.

2. Inspect the resolver, value types and error definitions.

   ```powershell
   Get-Content server/app/pipeline/folders.py
   Get-Content server/app/schemas/scope.py
   Get-Content server/app/errors/folder.py
   Get-Content server/app/errors/api.py
   ```

   Expected: `resolve(owner_id: UUID, folder_id: UUID, *, max_files: int) -> AuthorizedFileScope`; tuple of frozen UUID/name entries, derived frozen ID membership, one bounded owner-filtered outer join, privacy-equivalent not-found and distinct overflow/database errors. No public resolver caller or production ceiling default.

## 3. Reproduce deterministic local tests

1. From `server/`, set process-only offline flags using the existing virtual environment.

   ```powershell
   $env:HF_HUB_OFFLINE='1'
   $env:TRANSFORMERS_OFFLINE='1'
   $env:HF_HUB_DISABLE_TELEMETRY='1'
   $env:PYTHONDONTWRITEBYTECODE='1'
   .venv/Scripts/python.exe -m unittest -q tests.test_27_folder_scope
   ```

   Expected recorded result: PASS, 16 tests, 0.131 s. Tests cover exact scope/privacy/empty cases, strict internal inputs, 100/101 and small limits, bounded PostgreSQL-dialect SQL shape, no writes/flush/commit, session cleanup, injected errors and immutable snapshots across isolated canonical changes.

   Expected fixture qualification: main SQLite fixtures enable foreign keys; one separate non-enforcing SQLite seam tests the independent owner predicate against inconsistent synthetic data. No real datastore constraint is disabled.

2. Run the preserved adjacent regressions and focused resolver suite.

   ```powershell
   .venv/Scripts/python.exe -m unittest -q tests.test_19_current tests.test_21_folders tests.test_23_files tests.test_24_rag tests.test_26_api tests.test_27_folder_scope
   ```

   Expected recorded result: PASS, 77 tests, 7.343 s. Current-user auth, direct folder CRUD/listing/all statuses, file metadata/readiness/deletion, exact-file Ask authorization/SSE/fallback and 18-operation inventory pass. Existing Starlette/httpx deprecation warning may appear.

   Expected boundary: no claim of actual PostgreSQL, persistent Qdrant or new Gemini availability. `python -m tests.run` was inspected but not run because offline real-model prerequisites were not established; no ingestion change requires those probes here. No client build applies.

## 4. Review and stop

1. From the repository root, review the tracked source diff.

   ```powershell
   git diff -- server/app/pipeline/folders.py server/app/errors/folder.py server/app/errors/api.py
   ```

   Expected: new internal resolver and overflow error mapping only; old folder functions, File Ask, schema/models/migrations/dependencies and public routes unchanged. Inspect new files separately because normal `git diff` omits untracked files.

2. Check tracked whitespace and read current PLAN CONTEXT for the final source/encoding/acceptance-identifier checks and exact outstanding acceptance.

   ```powershell
   git -c core.safecrlf=false diff --check
   ```

   Expected recorded result: PASS. The stdin Python review also passed for all twelve edited/new files and five Python ASTs; four inherited folder functions remain AST-identical, protected source/dependency/deployment paths unchanged, and all 19 PHASE/21 PLAN acceptance IDs retained. An initial mixed-line-ending check failed and was corrected only in amendment-touched files; the protected RAG skill required a narrowly scoped successful elevation. See CONTEXT for the exact failure and boundary.

   Expected: Stage 01 remains `BUILDING` and stopped for review; no Stage 02 follows automatically. Real PostgreSQL execution, matching-source runtime, fixture inventory/cleanup and preservation require a separately reviewed procedure and fresh explicit approval.

## 5. Reproduce the typing review follow-up

1. From `server/`, use the already-cached checker and installed Pylance stubs for the corrected test module.

   ```powershell
   node "$env:LOCALAPPDATA/npm-cache/_npx/110e52990071af13/node_modules/pyright/dist/pyright.js" --version
   node "$env:LOCALAPPDATA/npm-cache/_npx/110e52990071af13/node_modules/pyright/dist/pyright.js" --typeshedpath "$env:USERPROFILE/.vscode/extensions/ms-python.vscode-pylance-2026.4.1/dist/typeshed-fallback" --pythonpath .venv/Scripts/python.exe tests/test_27_folder_scope.py
   ```

   Expected recorded result: Pyright 1.1.414; 0 errors, 0 warnings, 0 informations. These paths describe the inspected host, not project dependencies. The initial default-stub invocation failed to resolve builtins; use the explicit stub path above. No install or diagnostic suppression is required by this recorded procedure; editor diagnostics were not independently refreshed.

2. Repeat Section 3's offline test commands after the typing corrections.

   Expected latest recorded results: 16 focused tests PASS in 0.315 s; 77 combined tests PASS in 9.379 s. All sixteen focused test methods remain, including intentional invalid inputs and frozen-value mutation attempts. Production database signatures and resolver behavior are unchanged by this follow-up.

3. Repeat Section 4's whitespace review and inspect the test file plus appended CONTEXT evidence.

   Expected: Amendment 01 / PLAN_01 / PHASE_03 stay `BUILDING`; STOP for code review. Stage 02 requires fresh explicit approval.

## 6. Stage 02 — Packaged resolver and real PostgreSQL

1. Confirm the branch/HEAD as in Section 2, then inventory actual Docker resources privately before changes.

   ```powershell
   docker version --format '{{.Server.Version}}'
   docker ps -a --format '{{.ID}} {{.Names}} {{.Image}} {{.State}}'
   docker buildx du --format json
   ```

   Expected recorded baseline: engine 29.9.3; four stopped containers, four images, five volumes/networks and 68 cache IDs. Full container/image/volume/network inspections were saved privately. Never print full inspection/environment output or database dumps into shared evidence. The exact run artifacts/scripts remain under `%TEMP%/atlas-stage02-db9e9d14dfe44b148f1c411de9372ba8`; they are machine-local evidence, not repository dependencies or portable resource IDs.

2. Establish matching-source packaging while preserving the retained image until acceptance passes.

   The normal Dockerfile build used `--network=none --pull=false --progress=plain`, the existing private PORT build argument and tag `atlas-server:stage02-db9e9d14`. It resolved/downloaded a newer Python base and missed at apt; it was terminated before dependencies/models. `--pull=false` did not prevent mutable-base resolution. This is a failed normal build, not a cached full-build pass.

   The approved fallback's external Dockerfile contained:

   ```dockerfile
   FROM atlas-server@sha256:5c42bb33604eb9d9f535b3eb34313965927b7b99f272009c52a766591f1906d7
   COPY app /server/app
   ```

   ```powershell
   docker build --network=none --pull=false --progress=plain -f "$env:TEMP/atlas-stage02-db9e9d14dfe44b148f1c411de9372ba8/Dockerfile.stage02" -t atlas-server:stage02-db9e9d14 server
   ```

   Expected recorded result: PASS, final immutable image `sha256:1733544d990da688102ab45da7fdbd56648a52c05981d87cb164fc5d57c9885e`. Requirements and model/config schema first compared byte-for-byte with the retained image; all 84 resulting application files and the full inventory matched the checkout. No repository Dockerfile, dependency or model setting changed. The old digest above was retired after this run; any future run must inventory its then-retained image rather than assuming that historical base still exists. See CONTEXT for the initial incorrect `FROM sha256:<id>` failure.

3. Start only the captured retained PostgreSQL container and wait for its existing healthcheck. Capture full private database and global-role dumps before fixtures using the existing container credentials internally:

   ```text
   docker exec <captured-postgres-id> sh -c 'exec pg_dump -U "$POSTGRES_USER" -d "$POSTGRES_DB"'
   docker exec <captured-postgres-id> sh -c 'exec pg_dumpall -U "$POSTGRES_USER" --globals-only'
   ```

   Expected: PostgreSQL 18 and existing `0002_drive`; no migration. The temporary host coordinator captured stdout directly to private files, removing only randomized `\restrict` and `\unrestrict` nonce lines. Dumps include all canonical rows/schema/constraints/indexes/sequences/object ACLs and global roles/grants/configuration; they are logical preservation evidence, not physical WAL/statistics equivalence.

   Create a uniquely named helper from the accepted immutable image on the existing Atlas network with private `server/.env`, explicit internal PostgreSQL host/port, offline settings, read-only `/server/tests` and a writable run-owned `/evidence` directory. Do not mount application source, publish ports or attach persistent volumes. Keep the server and Qdrant stopped. Save `/evidence/target.json` with the captured database name and the normalized dumps as `postgres-before.sql` and `globals-before.sql`. A new run directory must not contain a prior ledger.

4. Execute the actual packaged checks inside the captured helper:

   ```text
   python -m unittest -q tests.test_19_current tests.test_21_folders tests.test_23_files tests.test_24_rag tests.test_26_api tests.test_27_folder_scope
   python -m tests.folder_scope_postgres --run /evidence --execute --cleanup-ledger
   python -m unittest -q tests.test_27_folder_scope
   ```

   Expected recorded results: 77 tests PASS in 9.599 s; explicit PostgreSQL harness PASS with 17 real resolutions and separately labelled injected error; 16 focused tests PASS in 0.341 s. The API regression confirms exactly 18 public operations. Existing local HTTP logging/deprecation warnings do not imply real HTTP/provider execution.

   Expected harness behavior: ledger two owners/eight folders/114 files before writes; enforce current schema and real constraints; exact two-owner direct-ready sets, duplicate names, privacy/empty/exclusions, small and 99/100/101 bounds, immutable detached snapshots and independently committed rename/readiness/deleting/removal. Every real read uses one bounded unlocked SELECT and closes its Session, with no flush/commit/storage call. No production limit is selected.

   Expected cleanup: only ledger file UUIDs with owner guards, exact folders leaf-first and exact users; commit and assert every ledger ID absent. The harness writes `cleanup.json` and, on success, `postgres-result.json`. On failure inspect only sanitized details and private artifacts; do not rerun blindly or overwrite/reuse the ledger. No broad delete, reset, constraint disable or migration is part of this procedure.

5. Capture the same database/global dumps after cleanup and compare their complete normalized contents.

   Expected recorded equality: database SHA-256 `c18b7cfd14aea89142dd9cc5925335d06d30e4ca5fdd8c4cb8ea031d3085356f`; global-role SHA-256 `d860e181ac6faa6c76a42c34bb46e8a2077ba45ea943677c1cf5940d31b345b2`. Both matched literally. Keep the dumps private; hashes alone do not replace the actual full comparison.

6. Stop/remove the exact helper; stop the retained PostgreSQL container to restore its original state. Only after successful acceptance, tag the accepted image `atlas-server:latest` and replace the stopped server alone:

   ```powershell
   docker compose --env-file server/.env -f compose.yml up --no-start --no-deps --no-build --pull never server
   ```

   Expected: one new, stopped (`created`) server container from the accepted image; PostgreSQL and Qdrant are not recreated/started by Compose. Remove only the temporary server tag and captured obsolete server image without force or volume deletion. Do not prune shared layers/cache. Final current server container: `3703543d3df6dbde8086f91fca2ef34988691016fbce5dce42ef6405a19e11ee`.

7. Repeat the full Docker inspections/cache inventory and compare against the fresh baseline.

   Expected recorded result: exactly one Atlas server image record and one container; four total images/containers, five unchanged volumes and five unchanged networks. Qdrant/MongoDB and non-server images compare exactly. PostgreSQL configuration/mounts/identity match; only its start/finish/health metadata changed after restoration. Cache: 68 → 84, zero original IDs missing. No historical cache-loss exception is reused.

   Expected server differences: approved image/container replacement, hostname/Compose labels, reordered identical environment values, DNS defaults `[]` → `null`, and `OomKillDisable` default `null` → `false`. The initial literal list comparison failed on ordering; key/value comparison and explicit default checks passed. These differences are recorded, not presented as literal server-inspection equality.

8. From `server/`, run the already-cached static checker for the new explicit harness using Section 5's interpreter/typeshed options and target `tests/folder_scope_postgres.py`; from root run `git -c core.safecrlf=false diff --check` and inspect new files separately.

   Expected recorded static result: 0 errors, 0 warnings, 0 informations. Final status: Amendment 01 `VERIFIED`; PLAN_01/PHASE_03 `BUILDING`. No public Folder Ask, citation migration, new retrieval, browser/provider or full ingestion acceptance is implied.

## 7. Amendment 02 — Stage 01 local retrieval and evaluation preparation

1. Confirm the approved checkout and scope before reproducing local checks:

   ```powershell
   git branch --show-current
   git rev-parse HEAD
   git status --short
   git diff --cached --stat
   ```

   Expected: branch `phase-03/plan-01`; the recorded Stage 01 HEAD is `e332b2fc97370e038c88928177d1505faf2f8071`, staged index empty. Preserve current user edits; never reset to a historical hash. Amendment 01 is now `AMENDMENTS/01_FOLDER_SCOPE_RESOLUTION.md`; Amendment 02 is `AMENDMENTS/02_MULTI_FILE_RETRIEVAL_EVALUATION.md`. The latter's active link follows the rename; historical context retains old filenames.

2. From `server/`, use the existing venv and disable model downloads:

   ```powershell
   $env:PYTHONDONTWRITEBYTECODE='1'
   $env:HF_HUB_OFFLINE='1'
   $env:TRANSFORMERS_OFFLINE='1'
   $env:HF_HUB_DISABLE_TELEMETRY='1'
   .venv/Scripts/python.exe -m unittest -q tests.test_28_scoped_retrieval tests.test_29_retrieval_evaluation
   .venv/Scripts/python.exe -m unittest -q tests.test_07_retrieval tests.test_19_current tests.test_21_folders tests.test_23_files tests.test_24_rag tests.test_26_api tests.test_27_folder_scope tests.test_28_scoped_retrieval tests.test_29_retrieval_evaluation
   ```

   Expected: recorded runs PASS, 18 focused tests in 0.628 s and 108 combined tests in 10.616 s. The existing Starlette/httpx deprecation warning is known. All datastores/providers are isolated/injected; `testserver` messages are FastAPI TestClient traffic, not live HTTP. Do not substitute `tests.run` or full discovery that initializes real ingestion/model work.

   Expected: exact full UUID-set MatchAny before ranking; stronger excluded candidates never compete; one embedding/query, global k 1/5/8/12/20; empty bypass and zero-hit distinction; original per-file indexes/provenance/raw scores; whole-response failure for corrupt/out-of-scope candidates; sanitized transport/query errors; existing inference lock; no PostgreSQL recheck. Existing File Ask endpoint/default/MatchValue/fallback/SSE/five-field citations and 18 operations remain intact. SQLite committed lifecycle evidence does not substitute for Stage 02 PostgreSQL acceptance.

3. From `server/`, run the cached checker on all changed Python modules:

   ```powershell
   node "$env:LOCALAPPDATA/npm-cache/_npx/110e52990071af13/node_modules/pyright/dist/pyright.js" --typeshedpath "$env:USERPROFILE/.vscode/extensions/ms-python.vscode-pylance-2026.4.1/dist/typeshed-fallback" --pythonpath .venv/Scripts/python.exe app/pipeline/retrieval.py app/db/qdrant.py tests/test_28_scoped_retrieval.py tests/scoped_retrieval_evaluation.py tests/test_29_retrieval_evaluation.py
   ```

   Expected: recorded Pyright 1.1.414 result 0 errors / 0 warnings / 0 informations with host Python 3.14.7. Paths are machine-local cached tool locations; if unavailable, report the missing checker/typeshed instead of installing or inventing a pass. Initial optional-return narrowing diagnostics were corrected before this successful run.

4. Validate the fixed fixture, then optionally exercise the controlled-vector evaluation CLI. Use a fresh report filename; existing output files are deliberately not overwritten:

   ```powershell
   .venv/Scripts/python.exe -m tests.scoped_retrieval_evaluation
   $atlasReport = Join-Path $env:TEMP ('atlas-am02-controlled-' + [guid]::NewGuid().ToString('N') + '.json')
   .venv/Scripts/python.exe -m tests.scoped_retrieval_evaluation --deterministic --output $atlasReport
   ```

   Expected: `aster-v1`, 30 questions, 12 synthetic files/36 chunks, 10 authorized files, qdrant-client 1.20.0; default mode validates labels without creating a client/datastore. Deterministic mode creates only an in-memory Qdrant collection and uses label-derived oracle vectors. It runs the same questions/scope at k=5/8/12, records raw ranks/scores, metrics, elapsed time, context proxies and sanitized failure categories; any failed retrieval produces a nonzero CLI exit.

   Expected: corpus SHA-256 `9d84f82d2a463a6bf93c384954567e614637fa59b09e7762d6ca56aa16b8355f`; config SHA-256 `af8d0c1f5b109fffcd8cac460857aa5a40331e693a9f9e256487426ec666db61`. The recorded oracle run had zero failures and 1.0 recall/hit/required-file coverage/complete-evidence success at all three k values for 26 positive questions. Four unsupported queries have no positive labels or recall denominator; returning hits for them says nothing about generation fallback. Context word-count proxies averaged 42.97 / 65.10 / 98.47, neither BGE-M3 nor Gemini token counts. These are harness-correctness results, not semantic relevance or a production k recommendation.

5. Inspect the prepared capacity support without contacting a persistent service.

   Expected: `capacity_matrix()` returns 16 configurations (10/50/100/250 files × 2/20 chunks × 0/1000 excluded points), each comparing k=5/8/12. `capacity_points()` prepares stable synthetic points but performs no writes. `measure_capacity()` requires an already prepared exact-inventory collection, reuses Storage/encoding, computes one query vector before repeated Qdrant-only timing, defaults to 2 warmups and 30 measured samples per k, reports raw samples and interpolated p50/p95, separate embedding/end-to-end time, exact total/eligible points, filter bytes/cardinality and context proxies. Its caller must activate the same Storage and explicitly own fixture writes/cleanup.

   Expected: only the isolated 2-file/3-chunk/4-excluded smoke test ran in Stage 01, using 3 measured samples plus 1 warmup per k to verify counting/timing mechanics. No candidate-size performance matrix, persistent-Qdrant capacity result, real semantic BGE-M3 model call, threshold or final limit is established here.

6. From root, perform final read-only diff checks and inspect new files independently:

   ```powershell
   git -c core.safecrlf=false diff --check
   git diff --stat
   git diff --cached --stat
   git status --short
   ```

   Expected: no whitespace errors; staged index empty; prior user changes preserved. Inspect the five changed Python modules, JSON fixture, renamed amendments and documentation for UTF-8/LF/final newline/trailing whitespace and accidental sensitive literals because ordinary Git diff omits new files. AST/source inventory review must leave routers, generation, auth, ingestion/deletion, dependencies, migrations, Compose/Dockerfile and client implementation unchanged.

7. STOP for code review. Plan a fresh Stage 02 only after explicit approval of its concrete resource boundary.

   Expected: Amendment 02 / PLAN_01 / PHASE_03 remain `BUILDING`; Amendment 01 stays `VERIFIED`. Stage 01 does not rebuild the server image or start/replace any container. The retained image still contains the prior source. A later approved source-matched server package may reuse verified retained dependencies/models/cache; this is not a clean dependency build. No PostgreSQL/Qdrant image rebuild is implied by this source-only change.

   Expected Stage 02 proposal: inspect fresh Docker/image/source/dependency/model-cache parity and retained PostgreSQL/Qdrant state; obtain exact authorization for packaging/helpers/service lifecycle, synthetic row/point writes, any temporary owned collection, exact cleanup and preservation comparisons. Then establish real two-owner resolve → retrieve_scoped/lifecycle evidence, cached BGE-M3 semantic k=5/8/12 results, approved candidate capacity measurements, and full datastore/resource/cache preservation. Collection/index mutation, image/container replacement and paid provider calls are not automatically authorized by approving testing in general. Final k/scope/context budgets remain provisional pending measured evidence and user decision. No Gemini/browser/public Folder Ask acceptance is needed for Amendment 02.

## 8. Amendment 02 — Approved Stage 02 reproduction and evidence

1. Require new run-specific approval before another persistent execution. Inspect current branch, edits, Docker context, images/containers, volumes/networks, all cache IDs and retained dependencies/configuration/model cache. Preserve unrelated live services. Do not reuse an old ledger.

   ```powershell
   git branch --show-current
   git rev-parse HEAD
   git status --short
   git diff --cached --stat
   docker context show
   docker version --format '{{.Server.Version}}'
   docker ps -a --no-trunc --format '{{.ID}} {{.Names}} {{.Image}} {{.Status}}'
   docker image ls --no-trunc --format '{{.Repository}}:{{.Tag}} {{.ID}}'
   ```

   Expected: recorded branch `phase-03/plan-01`, HEAD `e332b2fc97370e038c88928177d1505faf2f8071`, empty index; context `desktop-linux`, Engine 29.9.3. Baseline four images/containers, five volumes/networks, 84 cache records; Atlas stopped, unrelated MongoDB running. An initial overly broad stopped-container guard failed before mutation and was narrowed to Atlas. Fresh reality, rather than a historical container ID, governs the next run.

2. Create a fresh private evidence directory outside Git. Capture full private resource/source/cache inventories. Verify retained requirements, constants, embedding adapter, chunking and Alembic hashes plus cached BGE-M3 weights/tokenizer in an offline temporary probe. Build only the server with the inspected local RepoDigest and an external two-line Dockerfile:

   ```text
   FROM atlas-server@sha256:1733544d990da688102ab45da7fdbd56648a52c05981d87cb164fc5d57c9885e
   COPY app /server/app
   ```

   Expected: recorded `docker build --network=none --pull=false --progress=plain -f <private Dockerfile.cached> -t atlas-server:am02-ed7ba4f6 server` passed; candidate `sha256:27baf030759b5e88699997d073231d56293382c2dfd185fd6424144e0f2a75da`. Historical digest shown for reproduction only: inspect current parity before reusing it. This is a cached source-copy build, not a clean dependency/model build. No install/download or database-image rebuild; normal Dockerfile/Compose unchanged. Stop on incompatible/missing retained inputs.

3. Start retained Atlas PostgreSQL/Qdrant only, await health, capture full private PostgreSQL database/global-role dumps before fixture writes. Create a unique candidate helper on network `atlas`, no published ports, application-source or persistent-volume mounts; mount tests read-only and private evidence at `/evidence`. Use private env forwarding plus retained network hosts, offline flags and `PYTHONDONTWRITEBYTECODE=1`. Verify every packaged app hash.

   Expected: 84 app files match; PostgreSQL 18.6/revision `0002_drive`; Qdrant 1.20.2, existing `atlas-chunks` 1024 cosine/no payload index/zero original points. Linux/WSL2 Python 3.12.16, qdrant-client 1.20.0, FlagEmbedding 1.4.2, torch 2.14.1+cpu, two inference threads; BGE-M3 dense-only/fp16 false. No provider/model reconstruction per retrieval. Unrelated MongoDB remains live.

4. Run the nine targeted regression modules in Section 7 inside the packaged helper. Prepare a new private `target.json` containing the inspected database, unique run identifier and unique temporary capacity collection; retain before-dumps. Run explicitly inside the helper:

   ```text
   python -m tests.scoped_retrieval_persistent --run /evidence --execute --cleanup-ledger
   ```

   Expected: new ledger, all IDs/collection absent-before guards, `ownership-checked.json` before writes. Two synthetic owners/nine folders/273 files; 50 production-collection point IDs and up to 6,000 benchmark IDs. Real direct/ready scope excludes stronger root/descendant/sibling/nonready/foreign/orphan points; complete MatchAny before global rank at k=1/5/8/12/20; original provenance/raw scores, empty bypass, whole-response integrity failure, sanitized dependency errors and independently committed snapshot lifecycle pass. Injected connection/unfiltered-response observations are labeled separately from real malformed payload/missing-collection errors. No public endpoint or actual Gemini call.

5. Inspect structured quality/capacity evidence and all raw samples.

   Expected: unchanged `aster-v1`, corpus SHA-256 `9d84f82d2a463a6bf93c384954567e614637fa59b09e7762d6ca56aa16b8355f`, config `af8d0c1f5b109fffcd8cac460857aa5a40331e693a9f9e256487426ec666db61`; 90 actual cached BGE-M3 retrievals, zero failures. Recall k=5/8/12: 0.98718 / 0.98718 / 1.0; cross-file complete evidence 5/6 / 5/6 / 6/6; mean stored BGE tokens 73.83 / 116.33 / 177.37. `cross-6`'s third evidence ranks 12th. Four unsupported questions have no positive denominator; no generated answer/fallback/citation or exact Gemini-token conclusion follows.

   Expected: 16 configurations (10/50/100/250 files × 2/20 chunks × 0/1000 excluded), three k values, two warmups and 30 timed Qdrant-only samples each: 1,440 measurements. Actual resolver output is passed with an explicit experimental ceiling 250; 480 resolver measurements are separate. Full filter bytes 436/1,996/3,946/9,796; maximum case p95 4.703 ms. CONTEXT contains every case; private report retains raw samples, p50/p95, inventory, embedding/end-to-end and context observations. Capacity vectors are controlled, token_count is fixed synthetic four per chunk (the initial word-count label was inaccurate); actual BGE embedding timing/token counts come from the semantic run. Temporary collection config matched production and was deleted exactly; no payload index change.

   Expected: recommend considering fixed k=12 for complete evidence on this small corpus, at about 52% more source tokens than k=8. Final k/file ceiling/latency/context budgets remain user decisions. Warmed serial measurements on a shared machine do not establish concurrent/large-index performance, that larger k is faster, or a ~12,000-token assembled provider budget.

6. Require exact cleanup and full preservation before promotion. If an ownership-checked run fails during cleanup, inspect its exact partial state, correct the cause, and use guarded cleanup-only recovery:

   ```text
   python -m tests.scoped_retrieval_persistent --run /evidence --execute --cleanup-ledger --recover-cleanup
   ```

   Expected: initial persistent run here completed experiments, then exited 1 with `DetachedInstanceError`; Qdrant points/temp collection had been removed, PostgreSQL fixtures remained. Corrected cleanup uses prewritten immutable UUIDs instead of expired ORM objects. Exact recovery exited 0. A recovery is not a full experiment rerun; normal cleanup now shares this function. Never recover a collision ledger without `ownership-checked.json` or remove unrelated resources.

   Expected: all ledger IDs absent, temporary collection gone, complete original Qdrant durable config/index/aliases/payload/vector state equal; inventory hash `d0cd6343b4d6377abbcd3143ba338fdc519ba2b967cb427ad77760b6fcaffa95`. Full post-cleanup PostgreSQL dumps match after stripping only random restrict/unrestrict nonces: database hash `c18b7cfd14aea89142dd9cc5925335d06d30e4ca5fdd8c4cb8ea031d3085356f`, globals `d860e181ac6faa6c76a42c34bb46e8a2077ba45ea943677c1cf5940d31b345b2`. Stop on an actual mismatch; no reset/prune/count-only waiver.

7. After all datastore/source/cache gates pass, tag the accepted candidate as `atlas-server:latest`, remove run helpers exactly, restore retained databases to stopped, and replace only the stopped server:

   ```powershell
   docker compose --env-file server/.env -f compose.yml up --no-start --no-deps --no-build --pull never server
   ```

   Expected: final server container `9ad5e05a4500c7a63a4cd184edb69b60cca4c8c205d093e9c5dee83ed19e6860`, image as Step 2, state `created` (stopped). Removed only candidate tag/exact obsolete server image without force/prune. PostgreSQL/Qdrant original image/container/volume identities preserved; MongoDB running with same PID/configuration.

   Expected: replacement archive matches 84 app hashes; nine-module candidate suite 108 tests/4.141 s and final offline disposable-helper suite 108 tests/5.612 s, exit 0. Final four images/containers, five identical volume/network inspections; cache 84→85, zero original IDs missing. Only exact approved server replacement and database start/finish/health metadata differ; Mongo health log advances. Server environment maps match despite ordering; DNS []→null/OOM null→false are equivalent defaults. CONTEXT records pre-promotion guard corrections for expected active endpoint/IP/port/reference metadata. No historical preservation exception reused.

8. Run the cached checker from `server/`, then syntax/encoding/local-link/source and Git whitespace checks; preserve chronological failures and original planning prompt/checklist.

   ```powershell
   node "$env:LOCALAPPDATA/npm-cache/_npx/110e52990071af13/node_modules/pyright/dist/pyright.js" --typeshedpath "$env:USERPROFILE/.vscode/extensions/ms-python.vscode-pylance-2026.4.1/dist/typeshed-fallback" --pythonpath .venv/Scripts/python.exe tests/scoped_retrieval_persistent.py tests/scoped_retrieval_evaluation.py tests/test_29_retrieval_evaluation.py
   # From repository root:
   git -c core.safecrlf=false diff --check
   git diff --cached --stat
   ```

   Expected: zero typing diagnostics; only explicit acceptance/evaluation/test support and narrow evidence/maturity docs changed in Stage 02. Application source, corpus, client, dependencies, migrations, routers, Compose and Dockerfile preserved. Amendment 02 `VERIFIED`; Amendment 01 `VERIFIED`; PLAN_01 / PHASE_03 `BUILDING`. Public Folder Ask, unified grounding/citations/browser routes, numeric-policy decision and later integrated acceptance remain outstanding.

   Expected: private run directory `%TEMP%/atlas-am02-stage02-ed7ba4f681e24e8abcae9090389a4e57` retains coordinator scripts, raw snapshots/backups/ledger/configuration/results and final regression/preservation evidence. It contains private environment/database data; do not publish it. An early recovery reused the initial module-log path; that log was replaced, but structured measurements and observed failure/category remain recorded in CONTEXT. Subsequent command logs use unique names. Temporary orchestration is evidence, not a repository dependency or permission to replay this run.

## Amendment 03 - Stage 01 reproduction (2026-11-27)

The focused prompt is `AMENDMENTS/03_UNIFIED_CITATIONS_GROUNDING.md`. Stage 01 is BUILDING and ends at human review; these instructions do not authorize Docker, retained-service operations, real datastore writes, live Gemini or Stage 02 promotion.

1. Confirm branch `phase-03/plan-01`, inspect HEAD/status/index and preserve user edits. Recorded execution HEAD: `8d0496c05122a1b5d15b0ef7fd37bb34fe2127de`. Read the amendment and root/server/client/RAG contracts plus current PHASE/PLAN/evidence. No Git stage/commit/reset/branch operation.

2. From server/, use existing cached tooling and isolated suites:

   ```powershell
   $env:PYTHONDONTWRITEBYTECODE = '1'
   $env:HF_HUB_OFFLINE = '1'
   $env:TRANSFORMERS_OFFLINE = '1'
   .venv/Scripts/python.exe -m unittest -q tests.test_07_retrieval tests.test_08_generation tests.test_09_grounded_generation tests.test_10_ask tests.test_19_current tests.test_21_folders tests.test_23_files tests.test_24_rag tests.test_25_integrated tests.test_26_api tests.test_27_folder_scope tests.test_28_scoped_retrieval tests.test_29_retrieval_evaluation tests.test_30_unified_grounding
   .venv/Scripts/python.exe -m unittest -q tests.test_09_grounded_generation tests.test_10_ask tests.test_25_integrated tests.test_30_unified_grounding
   ```

   Recorded: broad 177-test pass, followed by a 58-test focused pass after one added cross-file split test; final combined rerun PASS: 178 tests in 10.709 s, exit 0. Datastores are isolated SQLite/in-memory Qdrant; existing loopback HTTP tests use deterministic generation. SDK HTTP fixtures are mocked. Do not substitute tests.run/full model-ingestion discovery or run live smoke modules. Historical failed intermediate runs and corrections remain in CONTEXT.

   Expected: ranked indexes 0..N-1 retain original file-local chunk indexes; equal names/indexes across UUIDs remain distinct; invalid/duplicate/out-of-scope sources fail before model construction; UUID/name snapshots survive later rename/deleting; one authorization read and no long-held SQL lock/session. Exact File/Folder fallback, native SSE/error/cleanup, MatchValue/top_k defaults/range and existing 18 public operations remain.

3. From root, typecheck all changed/new Python files using the existing cached checker; missing tools are blockers, not installation permission:

   ```powershell
   $atlasTargets = @(git -c core.safecrlf=false diff --name-only -- '*.py') + @('server/app/pipeline/generation/sources.py', 'server/tests/test_30_unified_grounding.py')
   $atlasLocalTargets = $atlasTargets | ForEach-Object { $_ -replace '^server/', '' }
   Push-Location server
   node "$env:LOCALAPPDATA/npm-cache/_npx/110e52990071af13/node_modules/pyright/dist/pyright.js" --typeshedpath "$env:USERPROFILE/.vscode/extensions/ms-python.vscode-pylance-2026.4.1/dist/typeshed-fallback" --pythonpath .venv/Scripts/python.exe @atlasLocalTargets
   Pop-Location
   ```

   Recorded: 16 changed/new modules, zero errors/warnings/informations, exit 0. The explicit new-file arguments matter because ordinary diff omits untracked files; adjust only if files have subsequently become tracked. Parse every affected Python file with ast.parse as well.

4. From client/, run each check and stop on nonzero exit:

   ```powershell
   bun run format:check
   bun run lint
   bun run typecheck
   bun test
   bun run build
   ```

   Recorded final: 428 tests, 2250 expectations, 22 files, no failures; format/lint/typecheck/build exit 0; Vite transformed 582 modules. Filename/chunk-index rendering is escaped; malformed UUID/missing unified fields and five-field-only responses fail. Existing logout/account/route/abort, provisional-citation, malformed-stream/EOF behavior remains. Build/test rendering does not establish production-browser integration.

5. Review exact changed/new files (inventory in CONTEXT), Unicode fixture preservation, strict UTF-8/LF/final newline and AST validity. Inspect newly untracked files as well as tracked diffs; scan for accidental real secrets. Keep the planning-owned supplied amendment content intact. Check inherited file lifecycle and router definitions outside the approved changes against HEAD.

   ```powershell
   git -c core.safecrlf=false diff --check
   git -c core.safecrlf=false diff --stat
   git diff --cached --stat
   git status --short
   ```

   Expected: staged index empty; no unrelated implementation, dependencies, migrations, Compose, provider, retrieval/index, route or transport changes. CONTEXT records actual static-check results. Preserve all 21 PLAN and 19 PHASE acceptance identifiers and historical evidence.

6. Read prompt-size diagnostics as characters/UTF-8 bytes of the actual provider assembly, never Gemini tokens. Recorded synthetic fixture-order k=5/8/12 input sizes were 1568/1900/2325 characters and bytes; no semantic retrieval or new k policy was measured. Unicode stress case was 21031 input characters / 41031 bytes with no clipping. Exact provider tokenizer/input-limit acceptance is unverified. Folder k/file/context policies remain provisional.

7. STOP for code review with Amendment 03 / PLAN_01 / PHASE_03 BUILDING. Stage 02 requires fresh explicit approval for the exact target inventory, retained services and fixture writes/cleanup, cached server-image rebuild, packaged HTTP/browser acceptance, preservation comparison and canonical image/container installation. Inspect actual resources after approval; historical IDs do not authorize a target. Extra rebuild/retirement/destructive actions need their own specific authority. Do not infer runtime verification from these local results.

Final closure evidence: 25-file strict UTF-8/LF/final-newline/whitespace/secret-pattern checks and 16 Python AST parses passed; file lifecycle/unaffected router AST parity and all 19 PHASE/21 PLAN acceptance identifiers preserved. Removed extra EOF blank lines from the documentation append; final `git -c core.safecrlf=false diff --check` exit 0, staged index empty and expected branch/HEAD unchanged. Final combined backend log: `%TEMP%/atlas-am03-closure-backend.log`. CONTEXT contains the full changed-file inventory, failed intermediate runs/corrections and outstanding Stage 02 targets. No runtime acceptance is inferred.

## Amendment 03 - Stage 02 accepted runtime reproduction (2026-11-27)

Execution status: Amendment 03 VERIFIED; PLAN_01/PHASE_03 BUILDING. User reviewed Stage 01, explicitly released Stage 02 and requested retention of the new image/container. Detailed identities, intermediate failures and acceptance reconciliation are in the latest CONTEXT entry. Historical Stage 01 STOP remains evidence of the original gate, not a current blocker.

1. Reconfirm phase-03/plan-01, expected current sources and empty staged index. Fresh runtime acceptance always needs explicit scope-specific approval; do not replay fixture mutation simply because this historical procedure exists. Read amendment/root/server/client/RAG instructions and current evidence. Use `docker --context desktop-linux`, root `--env-file server/.env -f compose.yml`; never print the resolved environment.
2. Capture full private Docker/container/image (`image ls -a --no-trunc`)/volume/network/cache records and source manifests before changes. Capture database pg_dump plus pg_dumpall --globals-only privately, complete canonical row fingerprint and complete Qdrant durable configuration/index/alias/payload/vector inventory before fixture writes. Preserve every original cache ID. Inspect current image/source/dependency inputs; historical IDs are evidence, not authority to replace unrelated targets.
3. Recorded build reused inspected atlas-server:latest base sha256:27baf...; external Dockerfile had only FROM and COPY app. Command used `docker --context desktop-linux build --pull=false --network=none --progress=plain -f <external-Dockerfile> -t atlas-server:am03-candidate server`. Exactly one build, exit 0; accepted sha256:a05ec21590838e1893278a1105f672c79298ddb1372684b0f82a4139ac90f343. Compare every app file hash, requirements/migrations and inherited image-layer prefix. Do not claim a cold rebuild or update unversioned dependencies. No database/client/Mongo image rebuild/pull was required.
4. Packaged tests use current tests mounted read-only at /server/tests, PYTHONDONTWRITEBYTECODE=1 and the existing server runtime configuration passed privately, with --network none. The full fourteen-module command is the Stage 01 command above: recorded 178 tests, 13.329 s, OK. Initial run without environment failed at import (LOG_LEVEL missing); rerun was the passing execution. Post-promotion `python -m unittest -q tests.test_10_ask tests.test_30_unified_grounding` recorded 25 tests, 1.213 s, OK.
5. The private execution directory %TEMP%/atlas-am03-stage02 retains external host.py/check.py/runtime.py/bootstrap.py/http_check.py/deletion_http.py/browser.cjs/normal.py/postcheck.py/preserve.py, immutable fixture ledger and result inventories/logs. These are audit artifacts for this run, not general production scripts. Standalone credentials/runtime.env/token files were removed after use. Do not reuse ledger IDs or recreate its credentials. Any new acceptance must preledger fresh IDs, verify absence/target ownership, review mutators and capture new baseline evidence.
6. Recorded real-store harness ran `python /evidence/runtime.py seed`, `internal`, and later `cleanup` from disposable containers of the new image on the existing Atlas network, tests read-only and evidence private. It used two verified owners, one folder, nine files and twelve exact points in the existing collection. Internal query vectors were controlled 1024-D geometry; actual canonical server used cached BGE-M3 query inference. Equal names and original chunk 7 across two files produced separate request indexes/UUIDs. Check exact File/Folder fallback, canonical snapshots and precise cleanup-race semantics; do not add a public Folder Ask route for this test.
7. Actual HTTP/browser ran in the replaced canonical atlas-server-1, new immutable image, with an external temporary provider bootstrap/Compose override; app package was not mounted or modified. That override injected deterministic provider streams, observed real retrieval/MatchValue/top-k and restricted mutation/error cases to ledger IDs. Recorded 61 HTTP assertions plus request-start rename/deletion check. Validation retains 422; pre-stream GenerationError retains 502; dependency failure is 500. Native SSE succeeds only with answer(s), citations, one done; errors have no citations/done. Verify disconnect closure and empty cleanup-race fallback separately from revocation claims.
8. Client `bun run build` recorded 582 modules, 1.74 s, exit 0. Serve production dist using existing `bun run preview --host 127.0.0.1` with history fallback; never add a client Docker service or proxy API. Local cached Playwright/system Chrome recorded 14 checks: canonical source/chunk rendering, escaping, no injection/page errors, fallback/error source suppression, navigation cancellation and two-owner isolation. Local encrypted access persistence was seeded for fixture accounts; actual current-user and Ask HTTP ran. Login/refresh-session browser journeys were not rerun. Automatic review rejected synthetic-token transfer to the browser connector; no retry through that connector. Local browser credentials stayed on this machine. Wait for SPA bootstrap network-idle before setting test persistence to avoid the observed setup race.
9. Promote the accepted identity using `docker --context desktop-linux tag atlas-server:am03-candidate atlas-server:latest` then `docker --context desktop-linux compose --env-file server/.env -f compose.yml up -d --no-deps --no-build --pull never --force-recreate server` with normal configuration. Recorded final container 717944e65a30edba7abec8b8c41d365544125069e9921d07868d27bd96eb67c6, accepted image above, zero mounts. Recheck all 85 app hashes, config/environment pairs privately, normal command, health/datastore health and authenticated empty-file Ask fallback/unauthenticated 401 without Gemini. Eight final normal-startup checks passed. Keep the accepted image/container; no unused-candidate-only acceptance and no rollback. Original image retirement remains separately authorized work and was not done.
10. Close local browser/preview and stop the server before exact cleanup. Require absent-before proof and current ownership/point-membership checks; delete only ledgered IDs, verify exact absence. Recorded cleanup passed with no recovery: full canonical row fingerprint and full Qdrant before/after equality. Full PostgreSQL/global dumps also equal after stripping only random pg_dump restrict guards and optional timestamps. No broad SQL/name cleanup, collection reset, migration, volume deletion or prune.
11. Restore approved stopped states, retain updated server container/image, keep unrelated Mongo stopped. Compare full Docker state within enumerated differences: approved server replacement ID/automatic hostname/image label/lifecycle, environment ordering and equivalent Docker DNS/OOM null defaults. PostgreSQL/Qdrant/Mongo IDs/config/mounts unchanged; volume records/network config equal; four original images retained, five final image IDs; cache 84 -> 85 with every original ID present. The first image comparison omitted untagged parent: corrected `image ls -a` and exact-ID inspect proved preservation. Do not call literal whole-server inspect equality a pass.
12. Record actual outcomes and failure corrections independently of previous evidence. Generation was deterministic, no live Gemini call/spending. Exact provider token count/real overflow remain unmeasured; assembled input character/byte metrics are not tokens. k=12 is only an evaluation candidate; File default remains 5 and folder k/file ceiling/context policy remain provisional. Only Amendment 03 was verified; subsequent Folder Ask/routes/Projects and PLAN/PHASE completion remain outstanding.

## Amendment 04 — Stage 01 reproduction and review STOP (2026-11-28)

Status: Stage 01 BUILDING; local implementation/checks complete, pending user review. Stage 02 NOT RUN. Original Amendment 04 planning prompt remains unchanged/PENDING by its instruction. PLAN_01/PHASE_03 BUILDING; Folder composer/chat and Projects remain pending. CONTEXT's Amendment 04 entry contains the 39-path incremental change inventory, eight-file documentation reconciliation ledger, correction history and every A01–A25 result. These procedures are evidence, not standing permission for Docker, live stores or provider calls.

1. Inspect branch `phase-03/plan-01`, HEAD `8d0496c05122a1b5d15b0ef7fd37bb34fe2127de`, current status and empty staged index read-only; preserve earlier modifications. Read Amendment first, then PHASE/PLAN/latest CONTEXT/MANUAL and root/server/client/RAG instructions. Prior redirect requirement is superseded: old `/drive/file/:id` is removed, no alias/redirect, normal not-found. Keep original Amendment prompt/checklist unchanged.
2. Local backend regression from `server/` (isolated SQLite/Qdrant/mocks; no Docker/lifespan real stores/provider):

   ```powershell
   .venv/Scripts/python.exe -m unittest -q tests.test_01_constants tests.test_07_retrieval tests.test_08_generation tests.test_09_grounded_generation tests.test_10_ask tests.test_19_current tests.test_20_metadata tests.test_21_folders tests.test_22_uploads tests.test_23_files tests.test_24_rag tests.test_25_integrated tests.test_26_api tests.test_27_folder_scope tests.test_28_scoped_retrieval tests.test_29_retrieval_evaluation tests.test_30_unified_grounding tests.test_31_folder_ask tests.test_32_input_budget
   ```

   Final recorded result: **241 tests, 22.725 seconds, OK**. New test_31 exercises actual ASGI auth/SQL-snapshot/native SSE with in-memory Qdrant controlled vectors; test_32 injects counts/ceilings, not real Gemini accounting. Existing test_10 uses loopback HTTP for incremental streaming/disconnect. Full `tests.run` real-model ingestion/OCR/embedding runner was NOT RUN because ingestion is unchanged; relevant upload/delete regressions were run.

3. Cached typing from `server/`, using the existing cache only:

   ```powershell
   node "$env:LOCALAPPDATA/npm-cache/_npx/110e52990071af13/node_modules/pyright/dist/pyright.js" --typeshedpath "$env:USERPROFILE/.vscode/extensions/ms-python.vscode-pylance-2026.4.1/dist/typeshed-fallback" --pythonpath .venv/Scripts/python.exe app/core/constants.py app/schemas/constants.py app/schemas/generation.py app/errors/api.py app/errors/generation.py app/pipeline/generation/input.py app/pipeline/generation/gemini.py app/pipeline/generation/grounded.py app/routers/ask.py app/routers/validation.py app/routers/files.py app/routers/folders.py tests/test_01_constants.py tests/test_08_generation.py tests/test_09_grounded_generation.py tests/test_10_ask.py tests/test_26_api.py tests/test_31_folder_ask.py tests/test_32_input_budget.py tests/rag_acceptance.py tests/integrated_acceptance.py tests/smoke_grounded.py
   ```

   Recorded **22 modules, zero errors/warnings/information**. No dependencies installed or updated. Parse changed Python modules with `ast.parse`; check UTF-8/LF/final newline and unchanged original Amendment bytes. Preserve 21 PLAN/19 PHASE acceptance identifiers. Temporary audit scripts `%TEMP%/atlas_am04_audit.py`/baseline JSON are local run evidence, not repository dependencies; re-inventory for any future task rather than reusing old baseline as authority.

4. From `client/`, run each command and require exit 0:

   ```powershell
   bun run test
   bun run format:check
   bun run lint
   bun run typecheck
   bun run build
   ```

   Recorded **431 tests, 2,265 expectations, 22 files; zero failures**. Build **582 modules, 791 ms**. Vite/TanStack generated `routeTree.gen.ts` from `$id.chat.tsx`; do not hand-edit generated route types. Local tests cover canonical File SSR, metadata/readiness, hrefs, old-route not-found, memory history and retained session/citation retirement. Browser acceptance remains NOT RUN.

5. Exact route inventory: `/`, `/login`, `/register`, `/verify`, `/drive`, `/drive/:id`, `/drive/file/:id/chat` (7). No old File route/alias, no `/drive/:id/chat`. API: 2 system GETs, 7 auth, 5 files, 5 folders = 19; sole addition is POST `/folders/{folder_id}/ask`. test_26 compares OpenAPI and effective registered operations. Folder JSON accepts only trimmed question; query params/extra fields fail safe 422; auth occurs before parsing. Direct owned-ready snapshot max 100, 101 => safe 409 before embedding; complete MatchAny global 12. File default/range remains 5/1–20, exact-file filter.
6. SDK 2.33.0 `models.count_tokens` is an inspected candidate compatible with plain-text input. Shared `assemble` produces the same input/model for count and Interactions; MockTransport confirms decoded payload identity. Numeric fixtures 99/100/101 at injected limit 100 and invalid/missing/failed counts are local tests only. No actual provider token count, cost/latency, configured-model support or accounting parity measurement occurred. Output-token limit remains separate; no clipping/drop/reorder/heuristic.
7. `GEMINI_MAX_INPUT_TOKENS` has **no numeric default**; example and Compose keep it blank, private `.env` untouched. Nonempty File/Folder evidence fails closed pre-stream with safe 502 GENERATION_FAILED while unset; empty/no-hit scope bypasses provider/count and emits the exact File/Folder fallback, citations [], one completed done. Explicitly approved overflow is **413 / GENERATION_INPUT_LIMIT_EXCEEDED / This question requires more source context than Atlas supports.** Production numeric ceiling and actual model-count parity/enforcement remain BLOCKED; ~12,000 is only evaluation. Do not set a private runtime value, enable uncapped generation or claim VERIFIED without the explicit decision/evidence. Live counting/generation requires separate provider authorization.
8. Required documentation audit: root AGENTS Sections 1/2/4/7; server AGENTS Sections 2/7/Amendment 04; client AGENTS Sections 1/2/4/5/7/11; PLAN current-state/Sections 8/9/11/12/14/15 (AC-06/14); PHASE current-state/Sections 5/6/8/11/12 (AC-02); RAG maturity/Sections 4/5/6/9/10/11/input-preflight; CONTEXT and this MANUAL. All eight were changed, no silent no-op. CONTEXT has exact path/section/diff/evidence ledger; every item must be revisited with actual Stage 02 evidence before VERIFIED. Earlier Amendments and historic evidence remain intact. Run root `git -c core.safecrlf=false diff --check` and inspect untracked source files separately; staged index remains empty.
9. Review STOP. No Docker/store/browser/provider mutation was performed. Stage 02 requires fresh reviewed plan/approval, full resource/store baseline and exact fixture ledger, mandatory compatible cached Atlas server rebuild/source parity, canonical normal accepted image/container retention and actual two-owner API/built-browser acceptance. Only the server image is affected; extra rebuilds require justification/approval. Preserve all volumes/databases/cache/unrelated resources and record all restoration exceptions. Numeric count policy/parity remains a promotion/verification gate. The earlier Amendment 03 provider/cache/IDs and restoration choices are historical evidence, not reusable permission.

Recorded intermediate failures and corrections: backend probe 73 tests (one failure/two errors), guessed module names (five import errors), optional-setting regression 240 tests (two failures/one error); client initial five stale UUID-helper failures; scoped formatting/Pyright fixture/line-ending issues; protected RAG write used authorized escalation. Final relevant checks pass. No backend/client acceptance is inferred from documentation edits. Stage 01 PASS means local-only scope; A16/A21–23 remain NOT RUN, A17/A19 BLOCKED; see full CONTEXT ledger for qualifiers.

## Amendment 04 — Nested File Chat route correction (2026-11-28)

The current source page is `client/src/routes/drive/file/$id/chat/route.tsx`; `$id.chat.tsx` was moved unchanged into nested folders at the user's request. Canonical URL `/drive/file/:id/chat` remains unchanged. Earlier flat-path reproduction notes are historical; use this current nested path for source inspection. Vite/TanStack owns route-tree regeneration; never edit generated types manually.

From client, run `bun run build`, `bun run test`, `bun run format:check`, `bun run lint` and `bun run typecheck`, checking each exit code. Recorded: build 582 modules/1.55 s; 431 passing tests, 2,265 expectations/22 files/2.38 s; format/lint/typecheck all passed. Router tests assert nested file inventory, seven canonical routes, legacy not-found and preserved File metadata/history behavior. Root whitespace/source/hash audit passed. CONTEXT contains the seven-path correction ledger and source-content parity evidence. Backend tests not rerun; no Docker/live datastore/provider/browser operations. This is a Stage 01 correction only: BUILDING, review STOP, Stage 02 pending.

## Amendment 04 — Stage 02 intermediate policy checkpoint (2026-11-29)

Stage 02 is explicitly authorized and partially executed. This is a required numeric-policy STOP, not completion. Current reproducibility evidence is `%TEMP%/atlas-am04-stage02` (private local artifacts); fresh resource inventory and source/package/model compatibility checks precede any canonical promotion. The CONTEXT checkpoint entry records exact image identity, SDK differences, corrected harness/build failures, provider observations and remaining gates.

1. Capture all Docker containers/images (include untagged)/volumes/networks/full inspect JSON and buildx cache IDs using context desktop-linux. Existing Atlas/PostgreSQL/Qdrant/Mongo containers were all stopped. Record Git/index and nonignored-file hashes; preserve existing changes. Do not reuse historical inventory as current proof.
2. Pin a local build tag to the inspected cached server image ID. A bare `FROM sha256:<id>` is interpreted as a registry repository by this BuildKit; use a verified local tag. Build with `--pull=false --network=none`, current server context and a private source-copy Dockerfile. No dependency/model installs. Retained candidate is `atlas-server:am04-candidate`, image `sha256:1d8abd0cf26901331557c75c3b48421e9732702e82efce77a9fb9afc82cfb736`. Compare every app-file hash to the workspace (87 passed), all inherited layers and image configuration. Do not mount workspace app over the image for acceptance.
3. Run the Stage 01 nineteen-module backend suite offline in candidate with tests and required `.env`, `.env.example`, Dockerfile, `.dockerignore` and root compose.yml mounted read-only. The configuration tests read actual files rather than only process variables. Final 241 tests/8.420 s/OK. Do not print secret configuration. `bun run build` from client passed, 582 modules/362 ms; live browser has not run.
4. Provider measurements already consumed the approved six count/two-generation allowance; **do not rerun automatically**. Private measure.py uses shared prompt/input assembly on synthetic 1/12/12-source Unicode inputs below 64 KiB, `PYTHONPATH=/server`, existing configured model/key, zero retries and owned SDK/stream contexts. Only the small/large inputs generated, with `stream=True, store=False, max_output_tokens=128`; no public guard policy changed. Counts: 248 twice, 4,628 twice, 11,578 twice. Interactions input usage exactly 248/11,578; both completed, 11 output tokens each. SDK in image is 3.4.0, not local 2.33.0. Sample equality does not establish universal future parity. No monetary charge measurement. Official reference: https://aistudio.google.com/docs/tokens.
5. **STOP for explicit numeric ceiling approval**, required by Amendment 04 Requirements 05-06/Constraint 11 and the reviewed Stage 02 plan. Proposed 12,000 is still unapproved. The public guard remains unset/fail-closed. Existing approved overflow is 413 GENERATION_INPUT_LIMIT_EXCEEDED with `This question requires more source context than Atlas supports.` Do not ask for that error contract again. Numeric approval alone does not authorize extra provider calls.
6. After the decision, continue the already approved real-store/HTTP/production-browser plan with fresh datastore baseline, absent/exact-UUID fixture ledger and cleanup; approved policy forwarding/enforcement, normal canonical server installation/source match, original-state restoration and final eight-document/A01-A25 reconciliation. Those checks are currently NOT RUN. Preserve retained candidate, original images/cache and existing resources. Checkpoint: four original container inspections, five volumes/networks unchanged, all stopped; original five image IDs/82 cache IDs retained (six image IDs/86 cache IDs now). No live datastore operations, existing-container replacement/start or canonical promotion yet. Amendment remains unverified; PLAN/PHASE BUILDING; original Amendment prompt/checklist unchanged.

## Amendment 04 — Final Stage 02 reproduction and status (2026-11-29)

**IMPLEMENTED; A23 preservation FAILED; not VERIFIED.** Runtime and policy checks passed. User explicitly approved12000 as the default and private server/.env setting after measurements. All initial stopped service states were restored; updated normal Atlas server image/container retained. The exact failed built-in bridge identity comparison requires focused user resolution/exception acceptance; “Continue” is not that acceptance. PLAN/PHASE BUILDING, Folder UI/chat and Projects PENDING. The original Amendment04 planning prompt/checklist remains byte-identical by its explicit instruction.

### Executed sequence and commands

These are reproduction instructions, not permission to rerun mutations/provider calls. Full temporary harness/evidence directory is `$env:TEMP/atlas-am04-stage02`. It includes private credentials/dumps/seed: keep it private. Scripts are not committed reusable test utilities. Before any new live run, obtain new appropriate authorization, inventory current resources and generate fresh exact fixture IDs; never reuse the consumed provider allowance or assume the prior baseline is current.

1. Read Amendment04 first, current PHASE/PLAN/latest CONTEXT/MANUAL and root/server/client/RAG contracts. Read-only `git branch --show-current`, `git rev-parse HEAD`, `git status --short`, `git diff --cached --name-only`. Required branch phase-03/plan-01; observed HEAD8d0496c05122a1b5d15b0ef7fd37bb34fe2127de and empty index. Preserve inherited changes.
2. Private inventory.py/snap records full container/image/volume/network inspections and builder-cache IDs in context desktop-linux. Initial four containers stopped; five original images/five volumes/82 cache IDs. Inspect cached base package/model compatibility and source hash inventory. No pull/install/migration/prune.
3. Build command from root: `docker --context desktop-linux build --pull=false --network=none -f "$env:TEMP/atlas-am04-stage02/Dockerfile" -t atlas-server:am04-candidate server`. Temporary Dockerfile uses verified locally tagged base sha256:a05ec21590838e1893278a1105f672c79298ddb1372684b0f82a4139ac90f343 and COPY app /server/app. Final approved-policy image sha256:1c7266126092325ef607ec32ec59f7a6114a6328f31a7db39f2900dd8c33e47c; parity.py verifies all87 current app hashes and preserved base layers/config. No PG/Qdrant/Mongo/client image rebuilt.
4. Repeat the exact19-module unittest list in the Stage01 section above inside the candidate image using `docker --context desktop-linux run --rm --network none`, private `--env-file`, PYTHONDONTWRITEBYTECODE=1 and read-only test/config/deployment mounts. Never mount workspace app over the candidate app. Mounts must include files read by test_01_constants. Final packaged-policy-tests.log:241 tests10.414sOK. Locally, from server, `.venv/Scripts/python.exe -m unittest -q tests.test_01_constants tests.test_31_folder_ask tests.test_32_input_budget`:35 tests1.790sOK. Use the cached Pyright/typeshed command above restricted to app/schemas/constants.py and the two changed test modules:zero errors.
5. From client run `bun run test`, `bun run format:check`, `bun run lint`, `bun run typecheck`, `bun run build`. Observed431 tests/2265 expectations/22 files, all checks passed; production582 modules362ms. Client AGENTS formatting rechecked after final alignment.
6. Earlier checkpoint measure.py consumed exactly six count calls and two128-output-capped Interactions generations on synthetic assembled inputs. Counts248/4628/11578 repeated twice; actual generation input usage248/11578. Configured gemini-3.8-flash/SDK3.4.0, retries0, storeFalse, same string/model. No universal parity/cost claim; no additional live calls are authorized.
7. Set approved12000 in schema, Compose/example and private server/.env. Start existing stores with `docker --context desktop-linux compose --env-file server/.env -f compose.yml start postgres qdrant`; do not recreate stores. Save full PostgreSQL data/schema/global-role dumps and Qdrant inventories privately before seed. ledger04.py creates two-owner/10-folder/212-file/22-point exact-ID ledger; runtime04.py seed checks absence, stores baseline and inserts only those synthetic fixtures. Real cached BGE-M3 and Qdrant retrieval are used.
8. External bootstrap04.py and override04.json provide deterministic SDK count/generation instrumentation while retaining real app services/routes/provider preflight/stream. Canonical Atlas server uses current candidate app source; no application-file modifications or new dependencies. http04.py/http-result.json:169 actual HTTP assertions passed. Counts11999/12000/12001 test both scopes; actual provider calls are not part of this runtime harness. Real stores, controlled vectors, direct scope/races/auth/filtering/citations/native SSE failures/disconnect are covered.
9. serve04.py hosts built client/dist locally127.0.0.1:3000 with proper deep-link fallback, API/asset404 handling. browser04.cjs uses already cached Playwright/local Chrome and private seed, not a browser connector. browser-result.json:36 assertions passed, zero page errors. Canonical deep/reload/file details/readiness/Ask; legacy normal404/no redirect; links/history/no replay; two-owner/account/route/unmount/public same-tab logout isolation. Cross-tab logout synchronization and metadata editing were not verified. Stop temporary static host after acceptance.
10. Tag accepted candidate `docker --context desktop-linux tag atlas-server:am04-candidate atlas-server:latest`. Install normal container with `docker --context desktop-linux compose --env-file server/.env -f compose.yml up -d --no-build --no-deps --force-recreate server` WITHOUT acceptance override. normal04.py/normal-result.json:12 actual checks passed; normal command/no test mounts/env12000/all87 hashes/current image,19 ops,real-store health/401/empty and no-hit File/Folder fallback. Retained normal container09733184b49a7c0a31a1fb1274232f07ecc4050f88f1af8f27860cb936cd8b7b.
11. runtime04.py cleanup removes only preledgered point/row IDs after ownership/no-session checks and proves absence. pg_preserve04.py compares full dumps after normalizing only random restrict/unrestrict guards and timestamp comments. cleanup-result.json and postgres-preservation.json:canonical rows/revision/full PG/global roles/full Qdrant config/index/payload/vectors/aliases equal. No broad deletion/truncate/reset.
12. `docker --context desktop-linux compose --env-file server/.env -f compose.yml stop server postgres qdrant` restores initial stopped states. Mongo untouched. preserve04.py compares saved inventories:only approved server replacement, equivalent HostConfig default serialization, all5 volumes equal, all5 original images retained/6 final, all82 cache IDs retained/87 final, Atlas network/config unchanged. **Literal built-in bridge ID/creation changed:FAIL**, cause unknown; exact old/new values and timestamps are in final CONTEXT and private docker-preservation.json. No approved exception. Do not call the preservation gate passed.

### Documentation closure and review

The final CONTEXT section contains the complete A01–A25 ledger and eight-file Requirement11 reconciliation ledger: root/server/client AGENTS, RAG skill, current PLAN, PHASE, CONTEXT and MANUAL. Each was updated against actual results; active source/policy/status text uses IMPLEMENTED pending preservation, final12000 default, Folder global12/max100, File default5 and canonical route removal. PLAN21 and PHASE19 acceptance IDs are retained. Historical failures/checkpoints stay intact. Final hash/scope/UTF-8/LF/AST and `git -c core.safecrlf=false diff --check` audits apply to actual changed files; original Amendment04 bytes must remain unchanged.

Failures/corrections are enumerated in CONTEXT, including packaged harness mounts, import cwd/PYTHONPATH, BuildKit local-base resolution, browser API URL/asynchronous render/selector/404 assumptions, unsupported cross-tab logout assumption, documentation-command cwd and private report-variable correction. Application code did not change for harness failures. Full ingestion/OCR rerun, cross-tab synchronization and general semantic-quality/cost guarantees are not claimed.

All Amendment gates PASS except **A23 FAIL**. A25 documentation closure is recorded separately from functional acceptance. Do not promote Amendment04 to VERIFIED until preservation resolution or explicit focused user exception approval is recorded; no automatic PLAN/PHASE rollup. No commits/staging/pushes/branch operations. No further runtime or provider work is needed for this documentation closure.

Final executed audit: client format:check and root diff --check passed; UTF-8/LF/final newline and three-module AST checks passed;13 expected Stage02 baseline files changed and370 others byte-preserved; Amendment04 prompt unchanged, PLAN21/PHASE19 IDs preserved, correct branch/empty index/private.env ignored verified. See private final-source-audit.json and final CONTEXT for the file list. No additional runtime/provider operations were performed for this audit.

## Amendment 04 — VERIFIED closure and accepted exception (2026-11-29)

**Current disposition: Amendment04 VERIFIED with a documented preservation exception; PLAN_01/PHASE_03 BUILDING.** User delegated the verification judgment, reviewed the closure plan and authorized implementation. Earlier IMPLEMENTED/FAIL/unapproved entries above remain historical; final CONTEXT closure contains all25 gate dispositions and the eight-document reconciliation ledger.

The accepted exception is limited to the built-in Docker bridge's internal ID/creation timestamp. Its configuration is unchanged; actual Atlas server/PostgreSQL/Qdrant all use the separate unchanged atlas network. Literal identity comparison remains FAILED and cause unknown, including a subsequent ID change during final read-only review. No network repair/recreation/removal was needed or performed. Do not extend this exception to missing resources, changed network configuration or datastore loss.

Final read-only review commands use `docker --context desktop-linux`: `network inspect atlas bridge`; `inspect` the four preledgered final container IDs privately, comparing Config/HostConfig/Mounts/Image/stopped State; `image ls -a --no-trunc --format '{{.ID}}'`; `image inspect` original IDs when necessary; `volume inspect` all original volume names; `builder du --format json`. Compare full saved private before/after files; print only nonsecret IDs/field differences/counts. Include -a: omitting it initially hid an untagged image and caused a false missing-image assertion, corrected by direct inspection. Allow only documented null-versus-empty default DNS serialization, not arbitrary HostConfig differences. Bridge ID/time differences remain explicitly failed/accepted; do not exclude Atlas identity/configuration from comparison.

Observed final review: all five original image IDs retained/six current, five original volume inspections equal,82 original cache IDs retained/87 current, four original stopped states restored and current normal accepted server/container/config preserved. Private closure-resource-review.json records equivalent DNS defaults and the bridge's latest identity. All prior canonical PostgreSQL/global roles/Qdrant full equality and exact fixture cleanup reports were reread; no stores were started or modified. Functional evidence241 backend/431 client/169 HTTP/36 browser/12 normal-container checks remains the actual Stage02 execution, not a new replay. No extra provider calls or rebuilds.

All other24 acceptance gates PASS; A23 accepted with the specific preservation exception while its literal bridge comparison remains FAILED. The original planning-owned Amendment04 status/checklist text is unchanged under the approved closure plan; use final CONTEXT/MANUAL for execution maturity. Root/client/server AGENTS, RAG skill and active PLAN/PHASE summaries now agree. Folder composer/chat and Projects remain unbuilt. No commits/staging/pushes/branch operations.

Final closure audit executed: client `bun run format:check` and root `git -c core.safecrlf=false diff --check` passed. All eight documentation updates reconciled;24 PASS gates plus A23 accepted exception recorded, original literal FAILED comparison retained. UTF-8/no-BOM/LF/final-newline checks passed, PLAN21/PHASE19 criterion identifiers and BUILDING statuses preserved, original Amendment04 bytes unchanged, all370 other Stage02 baseline files byte-preserved. Correct branch and empty index confirmed. Private closure-document-audit.json and closure-resource-review.json hold final review results. No application/runtime/provider re-execution or resource mutations occurred in this documentation closure.

## Amendment 04 — Authorized checklist reconciliation (2026-11-30)

User explicitly requested that all Amendment04 checklist items be checked and approved the focused plan with “Implement the plan.” Updated the Amendment document's status to VERIFIED with its documented default-bridge preservation exception, linked final verification evidence, and marked A01–A25 checked. A23 explicitly retains the accepted ID/creation-time exception, literal FAILED comparison and unestablished cause. All24 other gates retain their recorded PASS disposition. This independently authorized prompt revision supersedes prior instructions to preserve the amendment's status/checklist unchanged; historical execution entries remain untouched. Original planning-time instructions otherwise remain intact, with a note distinguishing them from final approved policy/evidence.

Documentation-only validation: exactly25 checked criteria, zero unchecked criteria and unchanged A01–A25 identifiers confirmed; UTF-8/LF/final-newline checks and root git diff --check passed. Only the Amendment, CONTEXT and MANUAL were edited for this revision. No new application tests, provider/runtime/Docker/datastore operations, commits, staging, pushes or branch operations. PLAN_01/PHASE_03 remain BUILDING; Amendment04 remains VERIFIED with its accepted preservation exception.

## Amendment 05 — Stage01 reproduction and proposed Stage02 (2026-11-30)

Status:Stage01 BUILDING; Folder Chat IMPLEMENTED locally; Amendment05/PLAN_01/PHASE_03 BUILDING. Latest CONTEXT records29 changed/new paths,30 Amendment and21 PLAN gate dispositions, failures/corrections and all8 document changes. Earlier execution history remains historical. These procedures grant no runtime/provider/store permission.

### Local reproduction and code-review boundary

1. Read Amendment05/current instructions/PLAN; inspect Git read-only from root.

   ```powershell
   git branch --show-current
   git rev-parse HEAD
   git status --short
   git diff --cached --name-only
   ```

   Expected:authorized branch phase-03/plan-01, preserved supplied/user edits, no staging/reset/switch. Starting HEAD:e18042f40cf0ffdf9913b6fac0f33859b9aff770; only supplied untracked Amendment05 initially.

2. From client run normal build-generated routing and all required local checks.

   ```powershell
   bun run build
   bun run test
   bun run format:check
   bun run lint
   bun run typecheck
   ```

   Expected:8canonical paths, legacy File route absent, Folder Chat directory entry `routes/drive/$id/chat/route.tsx` under an Outlet-only folder layout, with browsing/composer in the sibling `index.tsx`; bottom composer only on valid canonical folders. Recorded:475PASS/24files/2442expectations/2.25s, format/lint/typecheck PASS, application build595modules/1.52s PASS. Generated route tree is tool-owned. Scoped formatting used Bun Prettier only on intended changed/new files. Preserve client cosmetic/component/hook/service conventions.

3. Optional focused local reproduction:

   ```powershell
   bun test tests/unit/ask/folderForms.test.tsx tests/unit/ask/folderChat.test.ts
   bun test tests/unit/router.test.tsx tests/unit/folder/presentation.test.tsx
   ```

   Expected:RHF/Zod trim/blank/draft/duplicate protection; navigation failure retires only its own handoff; consume-once folder/lease binding, simulated effect replay/onePOST, independent questions, citations/UTF-8/error/EOF/abort/late-denial safety. Focused service/form execution recorded35PASS/139expectations before final full-suite run. Router tests exercise actual SSR route/history loading; SSR navigate() deliberately does nothing. No DOM, mounted StrictMode, production refresh/history or live API claim follows.

4. From server run relevant existing isolated contract tests. Use process-only unused synthetic PG settings when the private .env has blank required fields; never edit .env or contact a real store for these tests.

   ```powershell
   @'
   import os, unittest, sys
   os.environ.update(POSTGRES_HOST='127.0.0.1', POSTGRES_DB='atlas_am05_unused', POSTGRES_USER='synthetic', POSTGRES_PASSWORD='synthetic-unused')
   suite = unittest.defaultTestLoader.loadTestsFromNames(['tests.test_26_api', 'tests.test_31_folder_ask', 'tests.test_32_input_budget'])
   result = unittest.TextTestRunner(verbosity=1).run(suite)
   sys.exit(not result.wasSuccessful())
   '@ | .venv/Scripts/python.exe -
   ```

   Expected:21tests PASS,19application operations/current Folder API/input-budget contracts. Recorded21tests/2.338s/OK; isolated ASGI/SQLite/provider doubles only. Initial direct unittest command failed before tests on blank PG fields; installed httpx deprecation warning recorded, no dependency changes.

5. Compare intended edits against the private384-file Git-listed baseline:UTF-8/noBOM/LF/final-newline/trailing-whitespace, generated routing, sensitive literals, unchanged backend/config/lockfiles, all21PLAN/19PHASE IDs. Run root `git -c core.safecrlf=false diff --check`. Reconcile all8 mandatory documents and actual statuses. Deliver Stage01 report and STOP for user code review; no further code/test execution after that STOP without authorization.

### Proposed Stage02 — only after separate explicit approval

1. Approve current retained-service/fixture/helper/browser/cleanup/restoration scope. Proposed desktop-linux context/atlas project/current normal server+postgres+qdrant; freshly inventory actual IDs/config/states, preserve unrelated resources. No build/recreate/pull/prune/migration.
2. Prove accepted immutable image/current app hashes/config/normal command/mount/limits parity. Mismatch stops acceptance for focused review; no app-source overlay. Save full relevant PG schema/data/global roles, Qdrant durable state and Docker/images/containers/volumes/networks/cache baseline privately before writes.
3. Generate new exact ledger2owners/8folders/212files/22points using CONTEXT's selected/child/sibling/root/foreign/nonready/empty/no-hit/100–101/lifecycle distribution. Prove absence and ownership/location before inserts. Record auth-created sessions and exact cleanup; do not reuse prior IDs or broad delete commands.
4. Expressly approve one disposable acceptance runner from the retained immutable server image on the existing Atlas network, loopback18005:8000, read-only external deterministic SDK/test instrumentation and no application overlay. Preserve normal server. New temporary helper is not implied by earlier stages; if disallowed/incompatible, stop substantive deterministic integration for an approved alternative, never silently recreate normal server or call Gemini.
5. Run applicable package regressions and realPG/Qdrant/nativeHTTP scenarios; separately verify normal-container parity/privacy/empty/no-hit. Scope exclusions/global12/File5/100–101/input11999–12000–12001/citations/fallback/errors/disconnect/request-start lifecycle must be covered. Label instrumented provider/fault boundaries; no paid calls/downloads/unnecessary full quality rerun.
6. Build production client for expressly approved direct API origin, host dist loopback3000 with correct deep-link fallback/asset404, use cached browser tooling. Execute Folder/File/listing/composer/onePOST/follow-up/StrictMode/no-replay/two-owner/account/route/cancel scenarios. No client Docker service or API proxy; do not infer cross-tab behavior from same-tab logout.
7. Delete only exact ledgered points and owner-guarded rows/sessions, prove absence and full PG/global-role/Qdrant equality, compare complete relevant resource/cache identities. Remove only approved helper/temp host and restore original service states/build configuration. New unexplained differences remain literal FAIL; prior accepted bridge exception is no new waiver.
8. Reconcile A01–A30/all21 PLAN criteria/all8 documents with fresh vs historical evidence. Only completed accepted gates can independently VERIFY Amendment05 and PLAN_01; PHASE_03 stays BUILDING. No automatic Git mutations/PR/PLAN transition/Projects work.

Final Stage01 audit recorded:29 intended changed/new paths,369 original files preserved plus14 new client files;169 baseline backend implementation files unchanged. All21 PLAN/19 PHASE identifiers and30/21 evidence rows retained; UTF-8/LF/whitespace/sensitive-pattern/source-scope audit and root diff check PASS. The initial PHASE-ID audit assumed bullet syntax; actual numbered IDs were intact and the matcher was corrected. Final client documentation format check PASS; no application test rerun is inferred. Correct branch/HEAD/empty index and ignored private.env confirmed. Stage01 review STOP; Stage02 unapproved/NOT RUN, with no Docker/live-store/browser/provider operations.

## Amendment 05 — Current folder-layout correction (2026-11-30)

The user authorized this separately scoped local correction after the Stage 01 review STOP. Current folder-based source tree:

```text
client/src/routes/drive/$id/
├── route.tsx        # Outlet only
├── index.tsx        # Browsing and bottom composer
└── chat/
    └── route.tsx    # Folder Chat
```

The old flat `$id.tsx` and trailing-underscore directory are removed. Earlier source-tree descriptions in CONTEXT record the initial implementation and are superseded by this correction. Browsing and chat are sibling pages beneath the layout; public URLs and eight canonical destinations remain unchanged. Existing hooks/services/session handoff remain unchanged.

1. From client run `bun run build` to generate routing, then `bun run test`, `bun run format:check`, `bun run lint` and `bun run typecheck`.
   Expected: layout is Outlet-only, separate index/chat children, `/drive/:id` and `/drive/:id/chat` match correctly, no browsing controls beneath chat and no legacy File route. Recorded build: 597 modules/1.56 s PASS; final full suite: 476 PASS, zero FAIL, 2,447 expectations/24 files/2.62 s. Initial typecheck found widened string inference in one expected-route array; preserving the literal tuple fixed it, and corrected typecheck passed. Final format/lint and source audit outcomes are in latest CONTEXT closure.
2. Inspect only intended correction diffs and run root `git -c core.safecrlf=false diff --check`; preserve all preceding uncommitted Stage 01 work. Review exact unchanged-document sections identified in CONTEXT; user acknowledgement remains pending, never inferred.
3. STOP again for Stage 01 code review. Amendment 05/PLAN_01/PHASE_03 remain BUILDING. Previous backend21-test evidence is historical for this correction, not newly rerun; no backend contract changed. Stage 02 remains unapproved/NOT RUN.

Final correction closure:format/lint/typecheck and root diff check PASS;8 changed/new files plus2 moved-from removals,391 other baseline files byte-preserved. All21 PLAN/19 PHASE IDs and UTF-8/LF/source-integrity checks PASS. No source behavior changed after the recorded476-test run. Correct branch/HEAD/empty index retained. STOP for Stage 01 review; runtime/browser verification remains pending.

## Amendment 05 — Approved Stage 02 reproduction and VERIFIED closure (2026-11-30)

**Amendment05 VERIFIED; PLAN_01 VERIFIED; PHASE_03 BUILDING.** Latest CONTEXT contains all30 Amendment/21PLAN/eight-document dispositions and failed attempts. Earlier unapproved/NOT RUN and disposable-server proposals are historical: the user approved the revised existing-container plan, bounded live calls and2-owner/10-folder/212-file/22-point fixtures. No server rebuild/recreation, app overlay, new server container, migration or dependency.

1. Read Amendment/current scoped instructions/skill/PHASE/PLAN/latest evidence and inspect Git read-only. Executed branch `phase-03/plan-01`, HEAD `e18042f40cf0ffdf9913b6fac0f33859b9aff770`, empty index, inherited changes preserved. A future run requires its own approval and new ledger; never reuse these IDs/credentials. This run exhausted its6-generation/8-count allowance.
2. Private scripts/reports: `%TEMP%/atlas-am05-stage02-ewd6a0a_`. `inventory.py` saved complete Docker resources/cache before start and checked stopped package by cp/diff/inspect:87app hashes equal, normal command/no mounts, limits12000/2048. Exact retained image/container IDs are in latest CONTEXT/parity-result.json. All Docker uses `--context desktop-linux`; Compose from root uses `--env-file server/.env -f compose.yml`. No up/build/pull/recreate.
3. `compose ... start postgres qdrant`; `stores.py before` saves full pg_dump including ownership/privileges, global roles and full Qdrant config/index/alias/payload/vector state. Verify existing revision/collection before app startup; do not create missing infrastructure. Then `compose ... start server`.
4. Generate fresh absent-before UUID ledger. Executed distribution is in CONTEXT:2owners/10folders/212files/22points; selected two ready files with8+6points, direct exclusions, empty/nohit,100/101 and lifecycle folders. `fixtures.py seed` enforces absence/target/ownership. Tests/helpers copied outside app paths to `/tmp/atlas-am05`, `PYTHONPATH=/tmp/atlas-am05:/server`. Use validator-accepted reserved example.com email addresses; unique per-file chunk indexes with deliberate cross-file7 collision. Credentials/dumps/IDs private.
5. Container `python packaged.py` from `/tmp/atlas-am05`:321tests/11.701s/OK, relevant07–32 except historical evaluation29. Supply copied offline migration/test resources and complete **synthetic** required settings beside copied tests; blank example placeholders are insufficient. Socket guard blocks external network while allowing MockTransport/loopback. No tracked/runtime config changes or migration execution. Prior failed attempts stay in CONTEXT/logs.
6. Container `asgi_runner.py`:167PASS through packaged app/real PG/Qdrant/cached BGE. SDK counts/output/faults and query/race observations are subprocess-only. **ASGI TestClient**, not native network HTTP/live Gemini; exact11999/12000/12001 are synthetic counts. Normal server remains uninstrumented. Historical90semantic/1440capacity samples are not rerun.
7. Host `native_http.py`:26PASS against actual normal127.0.0.1:8080, including32-key private config parity,19operations, privacy/validation/readiness/100–101 and exact fallback. Explicit CORS/cookies support direct3000/3001 origins. No provider work in these bypass/error cases. Browser uses real UI login; remaining fresh-owner refresh sessions are individually ledgered before cleanup.
8. Client process-only `VITE_ATLAS_API_BASE_URL=http://127.0.0.1:8080; bun run build`:597modules/1.97s/PASS. `serve.py` hosts actual dist at127.0.0.1:3000 with deep-link fallback and asset/API404. Production manifest29files/hash in CONTEXT. Cached Playwright/local Chrome launched through Bun, no npm/npx/install, API proxy or client Docker service.
9. `bun browser.cjs` reserves before paid dispatch in provider-budget.json; duplicate/unexpected paid requests blocked. Actual normal-server production journey observed40passes through live route cancellation, then hit wrong harness Logout-location assumption. Concurrent StrictMode overwrote detailed JSON; preserve the disclosed40-count/tool observation/production-core-observation.json, not an intact-report claim. Separate result filenames now prevent overwrite. Four completed live answers and two canceled attempts total6generations.
10. `REPLAY=1; bun browser.cjs`:45PASS detailed ledger, **browser-injected nonempty provider responses/faults**, real canonical/auth/empty/nohit/101 API. Synthetic done must be `{status:'completed'}`. Public logout uses Back to folder → Logout; held stale bytes released after logout, same-context owner switch reauthorizes. `browser_extra.cjs`:8additional metadata/auth/public-route/uppercase-UUID checks with injected401/404. No extra provider calls; do not call replay live API generation.
11. Actual StrictMode: client `ATLAS_SERVER_PORT=3001; VITE_ATLAS_API_BASE_URL=http://127.0.0.1:8080; bun run dev --host 127.0.0.1`; `STRICT_ONLY=1; bun browser.cjs`.4PASS:two synchronous DOM requestSubmit calls→one actual empty-folder POST/oneexchange, reload/auth restore→no replay. Separate strictmode-result.json; zero provider work; development supplements production.
12. Last two authorized counts: `overflow_probe.py` count-only assembled input16615 rejected without generation; `native_overflow.py` normal trimmed request16614→pre-stream413/exact code/message. Provider-final-result.json reconciles actual8counts/6generations with normal logs. **Allowance exhausted; do not rerun paid commands without new approval.** Output cap2048 retained; no universal parity/accuracy/cost claim.
13. Client `bun run test`:476PASS/2447expectations/24files/3.10s. Lint/typecheck/format:check all exit0. No application correction; generated routing unchanged. Keep local/package/real-store/native/browser evidence separate.
14. After browser contexts close, `cleanup.py` validates absent-before run/target and exact owner sets, ledgers remaining session IDs, deletes each exact point/file/folder/session/user with owner guards, child before parent.8sessions removed;2users/10folders/212files/22points absent, canonical rows/revision/Qdrant equal. `stores.py after`:full PG schema/data/ownership/privileges/global roles and full Qdrant equal; only dump random guards/timestamp comments normalized.
15. Copy evidence, then remove only `/tmp/atlas-am05` after resolved absolute path/run-UUID guard;87app hashes still match. `compose ... stop server postgres qdrant` restores original stopped states. Stop temporary hosts;3000/3001 ports closed. `preserve.py`:6images/5volumes/5networks inspections identical,4original container identities/config/mount/image/states retained,87original cache IDs retained/87final. No new exception; historical Amendment04 bridge literal FAIL remains FAILED with its earlier narrow exception.
16. Reconcile all30/21 gates, all8 required documents and Amendment checklist. All8 actually updated, no no-op acknowledgement inferred; all21PLAN/19PHASE IDs retained. Amendment05/PLAN01 independently VERIFIED, PHASE03 BUILDING, Projects PENDING. Same-context logout only, no cross-tab/ingestion/OCR/new semantic/capacity claims; no Git/PR/next-PLAN work. Final source/document audit is recorded at the end of CONTEXT.

Final closure audit PASS: exactly9 documentation paths changed at Stage02,390 of399 original files byte-preserved, zero new repository files; all implementation/generated/config/lockfiles unchanged.30checked Amendment gates/21PLAN/19PHASE IDs retained; UTF-8/noBOM/LF/final-newline/whitespace and actual secret/new-fixture-ID scans passed. Scoped client documentation formatting/final format:check and root diff --check passed; branch/HEAD/empty index preserved. Resource/store equality/restoration and exhausted6/8provider accounting are the executed results, not rerun claims.

## Amendment 05 — Final documentation consistency correction (2026-11-30)

The user approved the final correction after review found one stale client AGENTS Section4 sentence claiming runtime acceptance remained pending. It now states completed Stage02 runtime acceptance and exact preservation. Only client AGENTS and appended CONTEXT/MANUAL evidence changed; earlier execution records and qualifications remain historical.

Reproduce the documentation checks with client `bun --bun prettier --check AGENTS.md`, `bun run format:check`, and root `git -c core.safecrlf=false diff --check`; all passed. Review active summaries in all8 required documents, confirm30 checked Amendment/PASS rows,21 PLAN PASS/criterion IDs and19 PHASE IDs, and compare changes against the fresh pre-correction hash baseline. No runtime/Gemini rerun is required or claimed. Documentation consistency is restored; Amendment05/PLAN01 VERIFIED, PHASE03 BUILDING, Projects PENDING; the existing6-generation/8-count allowance remains exhausted.
