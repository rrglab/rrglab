# Reproduce the public starting points

The GitHub account contains **43 public repositories: 42 project entries and this profile/catalogue repository**. The catalogue distinguishes REHT-hosted releases, the HEIMEL mirror with its canonical signed release in another repository, and upstream forks. A project can have a release without being production-ready. These are maintainer replays, not independent attestations.

Each of the **41 pinned releases** has a maintainer-checked recipe in [projects.json](projects.json) under `quick_check`. Use the recipe from the catalogue, not unpinned clone commands in older release documents. Checks range from schema validation or a small demo to a test suite; see each recipe’s scope. The upstream Hermes Agent fork has no rrglab release and is not counted.

## Fetch the catalogue without the raw host

- [Read projects.json on GitHub](https://github.com/rrglab/rrglab/blob/main/projects.json) or open the [rendered project catalogue](CATALOG.md).
- [Read llms.txt on GitHub](https://github.com/rrglab/rrglab/blob/main/llms.txt).
- [GitHub Contents API](https://api.github.com/repos/rrglab/rrglab/contents/projects.json): the response contains the document in a Base64 `content` field. No account is needed for these public fields, although your client may impose its own access limits.

```sh
curl -fsSL https://api.github.com/repos/rrglab/rrglab/contents/projects.json |
  python3 -c 'import base64,json,sys; sys.stdout.buffer.write(base64.b64decode(json.load(sys.stdin)["content"]))'
```

From a local copy of this repo, validate the catalogue and optionally compare specific release tags against GitHub. The first command is wholly local. The second contacts GitHub only; it does not run project code or call model providers.

```sh
python3 verify_catalog.py
python3 verify_catalog.py --check-release veritas --check-release site-release-check --check-release pr-verification-lab --check-release heimel --check-release hermes-unlimited
```

## Five small checks without model API credentials

Use a new disposable workspace for each block (for example, `cd "$(mktemp -d)"` and remove it when finished). Fetching source or test dependencies requires ordinary network access. None of the checks below calls a model or needs a provider key. There is no promise of sandboxing.

### Site Release Check

**Observed on 2026-12-04:** 9/9 passed, zero skips (Node.js 24.22.3). The tests serve synthetic content on localhost and verify it over HTTP. They also reject stale content even when the server reports HTTP 200. GitHub access is needed to fetch [v0.1.0](https://github.com/rrglab/site-release-check/releases/tag/v0.1.0); no external website or model provider is used by the tests.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/site-release-check.git checker
  test "$(git -C checker rev-parse HEAD)" = 229ffd9f40ab6dfaab581ae6a70353ac08ef5d7b
  cd checker
  env -i PATH="$PATH" HOME="$work" npm test
)
```

This checks the pinned release against local fixtures. It does not attest to any live deployment, its provenance, or browser behavior. Do not run the bundled example contract as an offline test: it points to example.com.

### Quality Factory Lite · get one receipt

**Observed on 2026-12-04:** PASS: one synthetic test, no skips, receipt names the fixture commit.
The target is a synthetic one-test repository, not the verifier’s own full suite. The trusted-source flag does not sandbox code. The example prints the result, target commit and output digest, then removes the temporary checkout, fixture and raw receipt. A Quality Factory Lite receipt is not a Veritas ledger: the current Veritas CLI does not verify it directly.

```sh
(
set -eu
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cd "$work"
export TMPDIR="$work" HOME="$work"
export GIT_CONFIG_NOSYSTEM=1
GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.1 https://github.com/rrglab/pr-verification-lab.git verifier
test "$(git -C verifier rev-parse HEAD)" = 4b4862905186a945e0a7e00f605d6e0ceaba060c
git init -q --object-format=sha1 fixture
mkdir fixture/tests
cat > fixture/tests/test_fixture.py <<'PY'
import unittest

class SyntheticTest(unittest.TestCase):
    def test_sum(self):
        self.assertEqual(2 + 3, 5)
PY
git -C fixture add tests/test_fixture.py
git -C fixture -c user.name=Fixture -c user.email=fixture@example.test commit -qm 'Add synthetic test'
commit="$(git -C fixture rev-parse HEAD)"
python3 verifier/scripts/verify.py --repo fixture --sha "$commit" --profile python-unittest --trusted-source > receipt.json
python3 - "$commit" <<'PY'
import json, sys
r = json.load(open("receipt.json"))
assert r["result"] == "PASS" and r["target_sha"] == sys.argv[1]
assert r["tests_reported"] == 1 and r["skipped_reported"] == 0
print(json.dumps({k:r[k] for k in ("result","target_sha","tests_reported","skipped_reported","output_sha256")}, indent=2))
PY
)
```

#### Example receipt

These are the five fields printed by the recipe in one synthetic run on 4 December 2026. The fixture commit and output digest may differ on another run; the recipe checks that the receipt identifies the commit it actually used.

```json
{
  "result": "PASS",
  "target_sha": "a5898d7feb176e5ad4e711ac4a4d60d0a4b593cb",
  "tests_reported": 1,
  "skipped_reported": 0,
  "output_sha256": "c1b62dafbd5c9d9f9b8214c458685cd93b45a8655dd635df52d0b58a19083c87"
}
```

### Veritas · verify an existing receipt chain

**Observed on 2026-12-04:** 162 tests passed; the CLI verified a two-entry synthetic receipt chain. GitHub and package-index access are needed for setup; there are no model credentials or hosted verification calls. This verifies chain consistency, not that the recorded events are true or that an unanchored chain is complete.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch source-v0.2.0-r1 https://github.com/rrglab/veritas.git veritas
  test "$(git -C veritas rev-parse HEAD)" = e7c8682abe42cff10fb003e1ec0cb198b2e65199
  cd veritas
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv .venv
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" .venv/bin/python -m pip install --disable-pip-version-check --no-cache-dir -q -e '.[dev]'
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" .venv/bin/python -m pytest -q -p no:cacheprovider
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" .venv/bin/python examples/demo.py
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" .venv/bin/veritas-verify demo-ledger.jsonl
)
```

### HEIMEL · verify the signed reference

**Observed on 2026-12-04:** Detached signature and payload verified; 79/79 public reference vectors passed.
Use a Git checkout of the canonical release below, not GitHub's source ZIP/tarball: the verifier reads the tracked-files list. The rrglab mirror is for orientation, not a second signed release.

The signature checks the manifest against the key bundled in that release. Its SHA-256 fingerprint (DER SubjectPublicKeyInfo) is `b3a3e9d5797ce9e24450996b66c5780e211da861a72547ed94ba9f7fe6c77452`. This is an identification aid, not an independently authenticated trust anchor. No independent identity or production authorization follows from the signature.

This example runs the reference conformance suite, not TLC model checking. The TLC asset pinned by the immutable release returned HTTP 404 when checked on 2026-12-04; the release's formal-model workflow is not reproduced here.

```sh
set -eu
git clone -q --depth 1 --branch v0.2.0 https://github.com/Heimel-open/Heimel-.git heimel
test "$(git -C heimel rev-parse HEAD)" = 456e16935ac2cf0b4f47bc1343b5663cad240dea
cd heimel
python3 conformance/verify_public_release.py
python3 conformance/run_conformance.py --adapter "python3 reference/adapter.py" --implementation "heimel-public-reference-adapter/0.2.0" --configuration-digest dce8fdff9757e9092583d45b7d3a8f2b139532d838332fcc974e84a971e4a870 --output reference-report.json
```

#### Optional formal-model replay with TLC v1.8.0

The original TLC download still returns HTTP 404. The following is a **separate replay** of the unchanged models and configurations in HEIMEL v0.2.0 using the official [TLC v1.8.0 artifact](https://github.com/tlaplus/tlaplus/releases/tag/v1.8.0), not a reproduction of the original toolchain. On 2026-12-04, Java 21 and this JAR produced no model-checking errors, with 20,384 distinct states for ConsequenceBoundary and 85,617 for AuthorityConfinement. This verifies the supplied finite configurations, not the deployed implementation.

Requires Git, curl, Java 21 and sha256sum. The network is used for downloads, not for model checking.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  git clone -q --depth 1 --branch v0.2.0 https://github.com/Heimel-open/Heimel-.git heimel
  test "$(git -C heimel rev-parse HEAD)" = 456e16935ac2cf0b4f47bc1343b5663cad240dea
  curl -fsSL https://github.com/tlaplus/tlaplus/releases/download/v1.8.0/tla2tools.jar -o tla2tools.jar
  echo '05d7411488abe0abaa2a9f6c8cbb2a1cfa5003e25775b3b8e4c80999bb32f63e  tla2tools.jar' | sha256sum -c
  cd heimel/spec/formal
  for name in ConsequenceBoundary AuthorityConfinement; do
    java -Djava.io.tmpdir="$work" -Xmx256m -XX:+UseParallelGC \
      -cp "$work/tla2tools.jar" tlc2.TLC -workers 2 -cleanup "$name.tla" -config "$name.cfg"
  done
)
```

### Hermes Unlimited · test the public beta

**Observed on 2026-12-04:** 133 tests and 48 subtests passed; 10 optional browser/host/live checks skipped.
This is a beta test suite, not a customer or dispatch proof. Record actual skips; the test run does not install or enable the plugin in a host.

```sh
set -eu
git clone -q --depth 1 --branch source-v0.2.0-beta.8-r1 https://github.com/rrglab/hermes-unlimited.git hermes
test "$(git -C hermes rev-parse HEAD)" = d7fd52b94c6f07981591cb8206393acea469e1e1
cd hermes
python3 -m venv .venv
.venv/bin/python -m pip install --disable-pip-version-check --no-cache-dir -r requirements-test.txt
.venv/bin/python -m pytest -q -p no:cacheprovider tests
```

## Agent Harness

Use Git and Python 3.11+. GitHub access is needed to fetch the pinned source. No packages or model credentials. This does not establish verifier independence or authorization.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/agent-harness.git source
  test "$(git -C source rev-parse HEAD)" = abecb8ba1458f455dd66da79f67a970ce842ae4f
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m unittest discover -s tests -v
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m examples.verify_file
)
```

Maintainer replay, 4 December 2026: 13/13 passed on Python 3.12.3. The file demo verified the result on attempt 2, not on the first worker claim.

## Idea Factory

Use Git and Node.js 20+ and npm. GitHub access is needed to fetch the pinned source. Initial setup also fetches three locked npm packages. The scenario is not market validation.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/idea-factory.git source
  test "$(git -C source rev-parse HEAD)" = 03b1ca5d509ad331698d4c6002175d77faf76be4
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" npm ci --ignore-scripts --no-audit --no-fund
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" npm test
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" npm --silent run evaluate -- examples/service.json 100
)
```

Maintainer replay, 4 December 2026: 12/12 passed on Node.js 22.23.3. The synthetic 100-run example returned JSON with a comparison and suggested next tests.

## UI/UX Verifier

Use Git, Python 3.11+ with venv, and a machine with the Chromium system libraries. Setup fetches the source, public Python packages, and the Playwright browser. The checks run a trusted synthetic candidate locally and do not need credentials. This is not a full accessibility audit or an untrusted-code sandbox. The disposable directory, including generated screenshots and receipts, is removed at exit.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/uiux-verifier.git source
  test "$(git -C source rev-parse HEAD)" = 8324b0a678e57ef6555567805ceb8f809c665878
  cd source
  export HOME="$work" TMPDIR="$work" PLAYWRIGHT_BROWSERS_PATH="$work/browser" PIP_NO_CACHE_DIR=1
  python3 -m venv "$work/venv"
  "$work/venv/bin/python" -m pip install .
  "$work/venv/bin/python" -m playwright install chromium
  "$work/venv/bin/python" -m unittest discover -s tests -v
  "$work/venv/bin/python" -m uiux_verify demo "$work/demo"
)
```

Maintainer replay, 4 December 2026: 11/11 tests passed with Playwright 1.62.0. The synthetic browser demo returned passed=true at 390, 768 and 1440 px, with one screenshot per width and a receipt.

## Offline demos

Download the HTML at the pinned revision using GitHub's **Download raw file** action, and open it locally: [Sovereignty dependency resilience](https://github.com/rrglab/rrglab/blob/553148db2978a5aabd01aa66d6eb34015d5cc24a/demos/sovereignty/index.html) or [Proposal is not permission](https://github.com/rrglab/rrglab/blob/553148db2978a5aabd01aa66d6eb34015d5cc24a/demos/governance/index.html). The [machine-readable catalogue](projects.json) records SHA-256 for both HTML files. Runtime is offline; source acquisition requires GitHub access.

To replay the synthetic fixture and UI-handler tests, use Git and Node.js:

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  git init -q
  GIT_TERMINAL_PROMPT=0 git -c credential.helper= fetch -q --depth 1 https://github.com/rrglab/rrglab.git 553148db2978a5aabd01aa66d6eb34015d5cc24a
  git -c advice.detachedHead=false checkout -q --detach FETCH_HEAD
  test "$(git rev-parse HEAD)" = 553148db2978a5aabd01aa66d6eb34015d5cc24a
  env -i HOME="$work" PATH="$PATH" TMPDIR="$work" node --test demos/sovereignty/test.mjs demos/governance/test.mjs
)
```

Maintainer replay, 4 December 2026: 15/15 on Node.js 22.23.3, zero skips. This replay does not start a browser, scan dependencies or authorize real actions.

## Oracle Simulator

Use the pinned v0.3.0 recipe below. The reference to v0.1.0 in the tagged README is older than this release and does not describe its build. With Git and Node.js 20+ (npm), the core suite and static site build/parity check require no package installation, API key or live model; GitHub access is needed to fetch source. Parity is not an interactive browser test or evidence that synthetic predictions hold in the real world.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.3.0 https://github.com/rrglab/oracle-simulator.git source
  test "$(git -C source rev-parse HEAD)" = 1ac63bfbdadbe6fc5e2bcdf008d024106017e0b4
  cd source
  env -i HOME="$work" PATH="$PATH" TMPDIR="$work" npm run test:core
  env -i HOME="$work" PATH="$PATH" TMPDIR="$work" npm run test:web
)
```

Maintainer replay, 4 December 2026: 37/37 core tests and the static build plus web/Node parity passed on Node.js 22.23.3; no live provider calls.

The full `npm test` adds the thermal composition adapter and requires Python 3 with SciPy importable by the `python3` on PATH. Without SciPy the released adapter can report `Unexpected end of JSON input` rather than naming the missing dependency. With Python 3.12.3, SciPy 1.17.1 and NumPy 2.5.5 in a temporary venv ahead of system Python on PATH, all 44/44 tests passed.

## RACS

Use Git and Python 3.11+. Fetching the source and installing the release’s test dependencies require network access; the tests themselves need no keys or live service. The golden vectors check canonicalization, digests and schema behavior, not who granted authority or whether an action ran.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch source-v0.2.2-r1 https://github.com/rrglab/racs.git source
  test "$(git -C source rev-parse HEAD)" = 0a455cdfd059bf79050bb307b87fe0e0a9e5d631
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir -r requirements.txt
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pytest -q
)
```

Maintainer replay, 4 December 2026: 15/15 passed on Python 3.12.3 with pytest 9.2.0, jsonschema 4.26.0 and jsoncanon 0.2.4.

## No IT Phone Home

Use Git and Python 3.11+. After fetching the source, this check only renders the example policy and evaluates two synthetic flows. Do not run `install` or `remove` as part of this check. No firewall rules are applied; this does not verify live enforcement.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/no-it-phone-home.git source
  test "$(git -C source rev-parse HEAD)" = 82e040404416768b02c7fa5f49f424fa57667f1a
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m unittest -v
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 niph.py render --policy examples/policy.json
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 niph.py evaluate --policy examples/policy.json --flows examples/flows.jsonl
)
```

Maintainer replay, 4 December 2026: 10/10 passed on Python 3.12.3; the synthetic allowlisted flow returned ALLOW and the other returned DENY.

## Captain’s Bridge

Use Git and Node.js 18+ (npm). GitHub access is needed to acquire the source; no package installation or model credentials are needed. The public registry resolves declared tool requirements against explicit inventory. This check exercises local fixtures; it does not authorize a plan, dispatch agents, or connect to live tools.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/captains-bridge.git source
  test "$(git -C source rev-parse HEAD)" = e03fe8513f539fa99132fc0e0ff85b2364ed89d3
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" npm_config_update_notifier=false npm test
)
```

Maintainer replay, 4 December 2026: 15/15 tests passed on Node.js 22.23.3; the synthetic inventory check passed.

## Varde

Use Git and Node.js 18+ (npm). GitHub access is needed to acquire the source; no package installation or model credentials are needed. The public toolkit packages and recovers task context. This check runs local tests and the bundled example; it does not demonstrate continued execution across worker replacements or authorize execution.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/varde.git source
  test "$(git -C source rev-parse HEAD)" = 5581f27ce061e6fdad6f25699a28594c32fa06eb
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" npm_config_update_notifier=false npm test
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" node examples/demo.mjs
)
```

Maintainer replay, 4 December 2026: 16/16 tests passed on Node.js 22.23.3. The demo reported COMPLETE coverage and READY context, with execution_authorized: false.

## Dirigent

Use Git and Python 3.11+ with venv on Linux or macOS. Network access is needed to fetch source and install package dependencies, not to run the fixtures. Runs a trusted, synthetic worker and compares its output against an explicit acceptance contract. The suite covers persistence and recovery; context rollback does not roll back files or external effects. This release includes no sandbox or live provider.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/dirigent.git source
  test "$(git -C source rev-parse HEAD)" = 309ddb522c91700ed0a68116896ea96eb3a60d02
  cd source
  env -i PATH="$work/venv/bin:$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$work/venv/bin:$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir -e .
  env -i PATH="$work/venv/bin:$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m unittest discover -s tests -v
  env -i PATH="$work/venv/bin:$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" examples/demo.py
)
```

Maintainer replay, 5 December 2026: 11/11 on Python 3.12.3, including a worker switch after actual process death and rejection of a false success claim. The demo returned PASS: verified synthetic mission.

## Workflow ISA Compiler

Use Git and Python 3.11+ with venv on Linux or macOS. Network access is needed to fetch source and install package dependencies, not to run the fixtures. Runs local fixtures for static workflow graph validation. Compilation neither runs the graph nor authorizes its steps.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/workflow-isa-compiler.git source
  test "$(git -C source rev-parse HEAD)" = 3fce086c7996afc6b7f032e674c1b2d7bb25b7e7
  cd source
  env -i PATH="$work/venv/bin:$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$work/venv/bin:$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir '.[test]'
  env -i PATH="$work/venv/bin:$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pytest -q
)
```

Maintainer replay, 5 December 2026: 37/37 on Python 3.12.3 with pytest 9.2.0 and Pydantic 2.14.4.

## Dyade

Use Git and Python 3.11+ with venv. Network access is needed to fetch source and install test dependencies, not to run the fixtures. Requires SQLite FTS5 in Python. Tests use temporary fixture databases, not any user’s session history. Forget retracts the current view; it is not deletion of stored revisions.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch source-v0.1.0-r1 https://github.com/rrglab/dyade.git source
  test "$(git -C source rev-parse HEAD)" = 3f84d233ba9e11190197506f544b52f6fbd904d0
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir pytest
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pytest -q
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" dyade_unified_memory.py --help
)
```

Maintainer replay, 5 December 2026: 8/8 on Python 3.12.3 with pytest 9.2.0; CLI help also succeeded.

## Janus

Use Git and Python 3.11+ with venv. Network access is needed to fetch source and install test dependencies, not to run the fixtures. Uses synthetic observations to test time-scoped queries, evidence and outcome assessments. These are not causal assessments or proof of production tenant isolation.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch source-v0.1.0-r1 https://github.com/rrglab/janus.git source
  test "$(git -C source rev-parse HEAD)" = 2bbbb48cf5c80574e4002cb0214dfdfcd1b2181f
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir -e '.[test]'
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pytest -q
)
```

Maintainer replay, 5 December 2026: 19/19 on Python 3.12.3 with pytest 9.2.0, Pydantic 2.14.4 and jsonschema 4.26.0.

## World Commander

Use Git and Python 3.11+ with venv. Network access is needed to fetch source and install test dependencies, not to run the fixtures. Exercises local synthetic jobs only. No live adapter, remote worker or real effect is required. Job state and independent verification are separate.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch source-v0.1.0-r1 https://github.com/rrglab/world-commander.git source
  test "$(git -C source rev-parse HEAD)" = f3d720c2db7426e1eb90a3b9aded51f7a96f9168
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir pytest
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pytest -q
)
```

Maintainer replay, 5 December 2026: 29 tests and 4 subtests passed on Python 3.12.3 with pytest 9.2.0.

## CAVO

Use Git and Node.js 20+ (npm). Setup may fetch locked dependencies; dependency install scripts are disabled. The demo reconciles synthetic spending records. This is not evidence of causal ROI. GitHub access is needed to fetch the source.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.1 https://github.com/rrglab/cavo.git source
  test "$(git -C source rev-parse HEAD)" = 874cbd35f4fb6738efd3612ab2363dd2bfceec65
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" npm_config_update_notifier=false npm ci --ignore-scripts --no-audit --no-fund
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" npm_config_update_notifier=false npm test
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" node examples/demo.mjs
)
```

Maintainer replay, 5 December 2026: 43/43 on Node.js 22.23.3. The demo left unmatched spend visible and reported ROI NOT_ESTABLISHED.

## Inquiry Engine

Use Git and Node.js 22+ (npm). Only the offline synthetic fixture suite is run, not the provider-backed CLI. The checks do not establish the effectiveness of the inquiry method. GitHub access is needed to fetch the source.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/inquiry-engine.git source
  test "$(git -C source rev-parse HEAD)" = f3a5ecb30ecb7e4f4fb6b482b1d9b0ef81d07e38
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" npm_config_update_notifier=false npm test
)
```

Maintainer replay, 5 December 2026: 40/40 on Node.js 22.23.3, zero skips; no model calls.

## VAIG

Use Git and Python 3.10+ with venv. Setup fetches test dependencies. The synthetic example evaluates submitted evidence, not a live target; the output is not an authorization or a security certification. GitHub access is needed to fetch the source.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/vaig.git source
  test "$(git -C source rev-parse HEAD)" = 759c70079814e691378ada85738e6966fa2c5234
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir -e '.[test]'
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pytest -q
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" examples/demo.py
)
```

Maintainer replay, 5 December 2026: 75 tests and six subtests passed on Python 3.12.3, with nine warnings. The demo reported UNVERIFIED for unconfirmed scan evidence.

## JevRouter

Use Git and Node.js 20+ (npm). Setup downloads locked dependencies without running install scripts. The demo labels its routing decision; it does not call a provider, run a tool or qualify a production route. GitHub access is needed to fetch the source. The demo can report provider_response_received=true; runtime.source=demo identifies that response as local, not a live provider exchange.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch source-v0.1.0-r1 https://github.com/rrglab/jevrouter.git source
  test "$(git -C source rev-parse HEAD)" = 82eac774a489990ce12f15c00e965092e8a594f4
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" npm_config_update_notifier=false npm ci --ignore-scripts --no-audit --no-fund
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" npm_config_update_notifier=false npm run build
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" node dist/cli.js route --provider demo --request "Find original sources" --candidates '[{"name":"search_web","description":"Find original sources"},{"name":"summarize","description":"Condense notes into a short brief"}]'
)
```

Maintainer replay, 5 December 2026: Build and demo succeeded on Node.js 22.23.3: status selected, tool label search_web, runtime source demo. No full test suite was run for this check.

## VALO Skills Registry

Use Git and Python 3.11+ with venv. Setup fetches test dependencies. This checks exact capability matching against synthetic declarations; it does not fetch or execute a skill, verify its contents, or authorize its use. GitHub access is needed to fetch the source.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/valo-skills-registry.git source
  test "$(git -C source rev-parse HEAD)" = 6270967ce57d26e33b47e35671f15202b7af4049
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir -e '.[test]'
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pytest -q
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" examples/demo.py
)
```

Maintainer replay, 5 December 2026: 25/25 on Python 3.12.3 with pytest 9.2.0. The bundled demo returned AVAILABLE for example.parser.

## VALO Function Fabric

Use Git and Python 3.11+ with venv. Fetching source and installing test dependencies require network access. The public extract checks declarative contract shapes and structural type compatibility. It does not run functions or confer authority.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v1.1.0 https://github.com/rrglab/valo-function-fabric.git source
  test "$(git -C source rev-parse HEAD)" = 0f386ac6554d76e0e6a6d71f40937cd30c044932
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir -e '.[test]'
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pytest -q
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" examples/demo.py
)
```

Maintainer replay, 5 December 2026: 16/16 on Python 3.12.3 with pytest 9.2.0. The demo reported PASS for explicit type refinement.

## Model Provenance API

Use Git and Python 3.11+ with venv. Fetching source and installing test dependencies require network access. The demo uses an in-process test client with synthetic assertions and no server listener. It does not verify an identity, signature, or asserted lineage. The prototype has no authentication; do not expose it.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/model-provenance-api.git source
  test "$(git -C source rev-parse HEAD)" = 5d99260c0a99e8b2d4b719f712c15bfa1d94f47c
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir -e '.[test]'
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pytest -q
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" examples/demo.py
)
```

Maintainer replay, 5 December 2026: 25/25 on Python 3.12.3, with 35 deprecation warnings. The demo recorded a synthetic model in memory.

## REHT Standard working draft

Use Git and Python 3.11+ with venv. Fetching source and installing test dependencies require network access. This check validates the schema documents against their declared JSON Schema dialect and counts the published cases. It does not execute the cases or certify an implementation.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.5.0-draft.1 https://github.com/rrglab/reht-standard.git source
  test "$(git -C source rev-parse HEAD)" = 0d97bada5d2823712ac1c61f0f2a27756dc5b587
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir jsonschema==4.26.0
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" - <<'PY'
import json
from pathlib import Path
from jsonschema.validators import validator_for

schemas = sorted(Path("schemas").glob("*.schema.json"))
assert len(schemas) == 8
for path in schemas:
    schema = json.loads(path.read_text())
    validator = validator_for(schema, default=None)
    assert validator is not None, path
    validator.check_schema(schema)
cases = json.loads(Path("conformance/causal-execution-v0.5.json").read_text())["cases"]
assert len(cases) == len({case["id"] for case in cases}) == 17
print(f"{len(schemas)} schema definitions checked; {len(cases)} distinct cases listed, not executed.")
PY
)
```

Maintainer replay, 5 December 2026: Eight schema definitions passed their meta-schema checks with jsonschema 4.26.0. The published vector lists 17 distinct cases; none were executed.

## Speider

Use Git and Python 3.11+ with venv. Fetching source and installing test dependencies require network access. Runs synthetic feed fixtures and the bundled offline demo. It does not establish live feed availability or coverage.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/speider.git source
  test "$(git -C source rev-parse HEAD)" = a5b82c1e189a6803e1117731503ec9f83bc61f6e
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir -e '.[test]'
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pytest -q
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" examples/demo.py
)
```

Maintainer replay, 5 December 2026: 35/35 on Python 3.12.3 with pytest 9.2.0; the demo parsed one synthetic RSS entry.

## BARO

Use Git and Python 3.11+ with venv. Fetching source and installing test dependencies require network access. Tests baseline comparisons and integrity of pipeline receipts on synthetic inputs. It does not establish whether the input observations are true or causal.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.2.0 https://github.com/rrglab/baro.git source
  test "$(git -C source rev-parse HEAD)" = 69b9924b3abf3da70daa088704a5bf565793268e
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir -e '.[test]'
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pytest -q
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" examples/pipeline_protocol_demo.py
)
```

Maintainer replay, 5 December 2026: 20 tests and seven subtests passed on Python 3.12.3 with pytest 9.2.0; the demo created and verified a receipt for a synthetic signal.

## Jackets

Use Git and Python 3.11+ with venv. Fetching source and installing test dependencies require network access. Tests local, in-memory mandate and entitlement behavior. It does not authenticate issuers, authorize effects, or provide a production gateway.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/jackets.git source
  test "$(git -C source rev-parse HEAD)" = 8a47507d1eed9669f734e32cceb23a9fce990f3f
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir pytest
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pytest -q
)
```

Maintainer replay, 5 December 2026: 10/10 on Python 3.12.3 with pytest 9.2.0.

## DIO

Use Git and Python 3.11+ with venv. Fetching source and installing test dependencies require network access. Checks a synthetic case and integrity fixtures. Valid structure or signatures are not proof of the claims, identities, or causal links in a case.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/dio.git source
  test "$(git -C source rev-parse HEAD)" = 4b0d2975d5edac38ec0033d3e2f843a36b3c95c4
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir -r requirements.txt
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m unittest discover -s tests -v
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" src/validate.py fixtures/valid-case.json
)
```

Maintainer replay, 5 December 2026: 83/83 on Python 3.12.3. The case fixture returned VALID.

## Personal Data Vault

Use Git and Python 3.11+ with venv. Fetching source and installing test dependencies require network access. Uses only fixture values and an ephemeral key. It does not test durable storage, migration, or a production authentication boundary.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/personal-data-vault.git source
  test "$(git -C source rev-parse HEAD)" = 937de0ef86a9b9186ef277ea27b4f37c644c4049
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir -e '.[test]'
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pytest -q
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" examples/demo.py
)
```

Maintainer replay, 5 December 2026: 20/20 on Python 3.12.3. The demo reported PASS for a synthetic encrypted round trip.

## Babel Fish

Use Git and Node.js 20+ (npm). GitHub access is needed only to fetch the source. Runs an offline structured-intake demo. Its result is a draft, not a signed or submitted form.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/babelfish.git source
  test "$(git -C source rev-parse HEAD)" = f919c6c7de7c554982dd34a1fc7ce7feb0c7357f
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" npm_config_update_notifier=false npm test
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" npm_config_update_notifier=false npm run demo
)
```

Maintainer replay, 5 December 2026: 2/2 on Node.js 22.23.3. The demo correctly withheld readiness because a required fact was missing.

## Roomit

Use Git and Node.js 20+ (npm). GitHub access is needed only to fetch the source. Runs the static contract tests only. No browser, server, microphone, or speech provider is started; these tests do not establish usability or practice outcomes.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/roomit.git source
  test "$(git -C source rev-parse HEAD)" = 63096f280cc2a60c51033584b0a262a0e5deee6f
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" npm_config_update_notifier=false npm test
)
```

Maintainer replay, 5 December 2026: 7/7 on Node.js 22.23.3, zero skips. No browser workflow was tested.

## Factory Dashboard

Use Git and Python 3.11+ with venv. Fetching source and installing build or test dependencies require network access. Renders a synthetic registry into a disposable HTML file. It does not check live factory status or open a browser.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/factory-dashboard.git source
  test "$(git -C source rev-parse HEAD)" = 70a53855516c856bf65a14be335d878c82d5ffa7
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir -r requirements.txt
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m unittest discover -s tests -v
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" render.py examples/registry.json dashboard.html
  test -s dashboard.html
)
```

Maintainer replay, 5 December 2026: 6/6 on Python 3.12.3. The bundled registry rendered a nonempty HTML file.

## EMOS

Use Git and Python 3.11+ with venv. Fetching source and installing build or test dependencies require network access. Replays a synthetic enterprise world; the assumptions and outcomes are not market observations or forecasts.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/emos-game.git source
  test "$(git -C source rev-parse HEAD)" = 9f70de424b56ed6d37b4a246000a354e81f64fdd
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir -e '.[test]'
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pytest -q
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" examples/demo.py
)
```

Maintainer replay, 5 December 2026: 19/19 on Python 3.12.3. The bundled scenario produced a world digest and 106 synthetic actions.

## Game Intelligence SDK

Use Git and Python 3.11+ with venv. Fetching source and installing build or test dependencies require network access. Checks synthetic publisher manifests. It does not run candidate agents, verify their code or qualify them for a competition.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/game-intelligence-sdk.git source
  test "$(git -C source rev-parse HEAD)" = 960397e25ceef27e3c79525144cfaf6cb0b8734e
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir -e .
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m unittest discover -s tests -v
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" examples/demo.py
)
```

Maintainer replay, 5 December 2026: 8/8 on Python 3.12.3. The demo accepted the synthetic manifest's declared structure.

## VALO Spatial

Use Git and Node.js 20+ (npm). GitHub access is needed to fetch the source. Runs the local fixture suite only, without starting the demo server or validating a live renderer or browser.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/valo-spatial.git source
  test "$(git -C source rev-parse HEAD)" = afed84f697fc1494fd269b4053adec76464481da
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" npm_config_update_notifier=false npm test
)
```

Maintainer replay, 5 December 2026: 26/26 on Node.js 22.23.3, zero skips. No browser workflow was tested.

## Revisjonsvakt

Use Git and Python 3.11+ with venv. Fetching source and installing test dependencies require network access. Scans only the bundled synthetic example. Flags are heuristics, not proof of a defect. Real reports can include source text.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/revisjonsvakt.git source
  test "$(git -C source rev-parse HEAD)" = 0d463052f282248688dd7d8ed04718c8a6281f2e
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$work/venv/bin:$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir -e '.[dev]'
  env -i PATH="$work/venv/bin:$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pytest -q
  env -i PATH="$work/venv/bin:$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/rv" scan examples/sample --format json
)
```

Maintainer replay, 5 December 2026: 21/21 on Python 3.12.3. The synthetic scan flagged one known test-coverage exclusion.

## Agent Exposure Discovery

Use Git and Python 3.11+ with venv. Fetching source and installing test dependencies require network access. Linux only. Runs the synthetic proc fixture tests and prints a policy template; it does not scan the host, enumerate live connections or send telemetry.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/agent-exposure-discovery.git source
  test "$(git -C source rev-parse HEAD)" = d85731d5d012932827d78a998cc392c559ac01a7
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$work/venv/bin:$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir -e .
  env -i PATH="$work/venv/bin:$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m unittest discover -s tests -v
  env -i PATH="$work/venv/bin:$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/agent-exposure" policy-template
)
```

Maintainer replay, 5 December 2026: 17/17 on Python 3.12.3 on Linux. The command printed only the default policy template.

## VALO Transcription

Use Git and Python 3.11+ with venv. Fetching source and installing test dependencies require network access. Tests mocked catalog responses and the CLI help. It does not fetch audio or model weights, run transcription, or verify transcript quality.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/valo-transcription.git source
  test "$(git -C source rev-parse HEAD)" = 8f622fffa61f6b2802fdce215f57ff1001cae495
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$work/venv/bin:$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir -r requirements.txt
  env -i PATH="$work/venv/bin:$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m unittest -v
  env -i PATH="$work/venv/bin:$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" transcribe.py --help
)
```

Maintainer replay, 5 December 2026: 2/2 on Python 3.12.3. CLI help succeeded; no audio was fetched.

## VoiceGuard

Use Git and Python 3.11+ with venv. Fetching source and installing test dependencies require network access. Tests declared provenance metadata, using no audio or biometric data. It does not authenticate speakers or verify consent.

```sh
(
  set -eu
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd "$work"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false -c credential.helper= clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/voiceguard.git source
  test "$(git -C source rev-parse HEAD)" = e32e5a5f0792267d2f2881274b7feb31b3bfad76
  cd source
  env -i PATH="$PATH" HOME="$work" TMPDIR="$work" python3 -m venv "$work/venv"
  env -i PATH="$work/venv/bin:$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pip --disable-pip-version-check install --no-cache-dir pytest
  env -i PATH="$work/venv/bin:$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" -m pytest -q
  env -i PATH="$work/venv/bin:$PATH" HOME="$work" TMPDIR="$work" "$work/venv/bin/python" examples/demo.py
)
```

Maintainer replay, 5 December 2026: 6/6 on Python 3.12.3. The demo rejected undeclared source fingerprint metadata.
