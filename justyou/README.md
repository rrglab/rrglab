# JustYou and JustTP

**The bigger idea:** [Vendor-independent continuity for AI work](CONTINUITY.txt) · [Handoff evidence and 18 trial rows](HANDOFF-EVIDENCE.txt)

**For people:** [Why we built this](WHY.txt) · [Install and run](START.txt)

**For agents:** [Task index](llms.txt) · [Execution and evidence guide](AGENTS.md) · [What was tested](VALIDATION.txt)

JustYou gives people control over digital identity and delegation. JustTP gives their systems a way to exchange state across tools and providers.

| Start here | What is public |
| --- | --- |
| **[JustYou identity reference v0.1](reference/README.md)** | Runnable identity, address, delegation and signed-state reference. 35 local tests; no credentials or service required. |
| **[JustTP protocol](justtp/README.md)** | State-offer profile, conformance cases and bounded benchmark evidence. |
| **[JustTP source SDK v0.1.0](https://github.com/nsolland/justtp/releases/tag/v0.1.0)** | Source prerelease, pinned at [commit 45c6aa6](https://github.com/nsolland/justtp/tree/45c6aa6dc1b01cc0bd1217365163f9e455b21bfd). |

## Why we started

A public body asked for a complete improvement proposal to be re-entered through its own form. That turned the sender into the system’s integration layer. JustYou starts from the opposite premise: tell the system what you need and let it do the translation, while you keep control of decisions that matter. [Read the origin story](WHY.txt).

## First use case: resume a research run on another worker

A laptop starts a research run and goes offline. A server needs the latest usable checkpoint, not the whole session. JustYou models whose assignment it is and whether its scope is still valid. JustTP lets the server request or reuse the right state without downloading a superseded body. The research application decides whether it can safely resume.

The goal is less recomputation and less rework when the executor changes. Use ordinary API calls for stateless work. [Read the background, what we measured, and what remains unproven](WHY.txt).

## Agent-to-agent handoff

A coding agent hands an independent reviewer the exact revision, existing receipts and open questions. The reviewer can request only the missing evidence, and gets its own review scope rather than the sender's credentials or permission to merge. This can happen on the same machine. [See the use case and limits](WHY.txt).

## Why they belong together

A person can delegate work within a scope. JustYou models who is acting and which permission is current. JustTP can transport that agent's state or artifact. The receiver still checks peer binding, compatibility and permission where applicable. Receiving bytes is never permission to use them or cause an effect.

The public JustYou source is a small reference, not the private JustYou product, a hosted identity service, or a claim that the references are production-qualified together.

[REHT Research Group](../README.md)
