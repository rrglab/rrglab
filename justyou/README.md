# JustYou and JustTP

[Install and run](START.txt) · [Agent entry](AGENTS.md) · [What was tested](VALIDATION.txt)

JustYou gives people control over digital identity and delegation. JustTP gives their systems a way to exchange state across tools and providers.

| Start here | What is public |
| --- | --- |
| **[JustYou identity reference v0.1](reference/README.md)** | Runnable identity, address, delegation and signed-state reference. 35 local tests; no credentials or service required. |
| **[JustTP protocol](justtp/README.md)** | State-offer profile, conformance cases and bounded benchmark evidence. |
| **[JustTP source SDK v0.1.0](https://github.com/nsolland/justtp/releases/tag/v0.1.0)** | Source prerelease, pinned at [commit 45c6aa6](https://github.com/nsolland/justtp/tree/45c6aa6dc1b01cc0bd1217365163f9e455b21bfd). |

## Why they belong together

A person can delegate work within a scope. JustYou models who is acting and which permission is current. JustTP can transport that agent's state or artifact. The receiver still checks peer binding, compatibility and permission where applicable. Receiving bytes is never permission to use them or cause an effect.

The public JustYou source is a small reference, not the private JustYou product, a hosted identity service, or a claim that the references are production-qualified together.

[REHT Research Group](../README.md)
