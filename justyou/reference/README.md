# JustYou identity reference v0.1

[Install the source package and run the first example](../START.txt) · [Agent entry](AGENTS.md)

A small runnable reference for separating actor identity and endpoint bindings from scoped delegation. It includes canonical address handling, the in-memory identity model, message envelopes and Ed25519-signed state-chain examples. It is not a production identity provider, hardware custody proof, access-control service or evidence of EUDI conformity.

## Install and run the checks

Use Python 3.12 in an isolated environment. Install `cryptography` and `pytest` if unavailable; installing dependencies may require network access. The tests use only local synthetic data and need no keys, identity accounts or network.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install "./justyou/reference[test]"
python -m identity_layer
cd justyou/reference
sha256sum -c SHA256SUMS
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 PYTHONDONTWRITEBYTECODE=1 \
  python3 -m pytest -q -p no:cacheprovider tests
```

Expected: **35 passed**. The fixtures use sample handles, synthetic endpoints and ephemeral keys. No service is started. No provider adapters, private history, credentials, production configuration or operational identity data are included. Host authentication, key custody, durable state, admission and revocation propagation remain implementation responsibilities.

## With JustTP

JustYou models identity and scoped permission. The [JustTP v0.1.0 source SDK](https://github.com/nsolland/justtp/releases/tag/v0.1.0) transports envelopes, state and artifacts. A JustTP receipt does not establish identity or authorize an effect. These are companion references, not a qualified production integration.

[Project overview](../README.md) · [JustTP state-offer specification](../justtp/README.md) · [Agent guide](AGENTS.md)

This public JustYou snapshot is provided for review. It does not declare a new open-source license; the separate JustTP SDK has its own license.
