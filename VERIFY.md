# Reproduce the public starting points

The GitHub account contains **43 public repositories: 42 project entries and this profile/catalogue repository**. The catalogue distinguishes REHT-hosted releases, the HEIMEL mirror with its canonical signed release in another repository, and upstream forks. A project can have a release without being production-ready. These are maintainer replays, not independent attestations.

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
python3 verify_catalog.py --check-release pr-verification-lab --check-release heimel --check-release hermes-unlimited
```

## Three small checks without model API credentials

Use a new disposable workspace for each block (for example, `cd "$(mktemp -d)"` and remove it when finished). Fetching source or test dependencies requires ordinary network access. None of the checks below calls a model or needs a provider key. There is no promise of sandboxing.

### Quality Factory Lite · get one receipt

**Observed on 2026-12-04:** PASS: one synthetic test, no skips, receipt names the fixture commit.
The target is a synthetic one-test repository, not the verifier’s own full suite. The trusted-source flag does not sandbox code.

```sh
set -eu
export GIT_CONFIG_NOSYSTEM=1
git clone -q --depth 1 --branch v0.1.0 https://github.com/rrglab/pr-verification-lab.git verifier
test "$(git -C verifier rev-parse HEAD)" = c3ef9f73d3d64c1074a0dc5365d3edca30864063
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
print("PASS: one synthetic test at the expected target commit.")
PY
```

### HEIMEL · verify the signed reference

**Observed on 2026-12-04:** Detached signature and payload verified; 79/79 public reference vectors passed.
Use the canonical release repository below. The rrglab mirror is for orientation, not a second signed release. A reference result is not production authorization.

```sh
set -eu
git clone -q --depth 1 --branch v0.2.0 https://github.com/Heimel-open/Heimel-.git heimel
test "$(git -C heimel rev-parse HEAD)" = 456e16935ac2cf0b4f47bc1343b5663cad240dea
cd heimel
python3 conformance/verify_public_release.py
python3 conformance/run_conformance.py --adapter "python3 reference/adapter.py" --implementation "heimel-public-reference-adapter/0.2.0" --configuration-digest dce8fdff9757e9092583d45b7d3a8f2b139532d838332fcc974e84a971e4a870 --output reference-report.json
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
