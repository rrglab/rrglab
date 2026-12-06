# JustTP v0.1: state exchange for distributed intelligence

[Install and run the pinned SDK](../START.txt) · [Agent entry](AGENTS.md)

**Status: public specification candidate.** JustTP is an application-layer protocol for exchanging state and artifacts over existing network carriers. It does not replace QUIC, choose a model, issue identities, or authorize execution.

## Start here

1. Read the [state-offer profile](PROFILE-0.1.txt) for the envelope and the offer/body exchange.
2. Use the [conformance cases](VECTORS.txt) to check an implementation.
3. Read the [maintainer evidence](EVIDENCE.txt) before assuming a performance benefit.

## First use case: move a checkpoint, not the whole session

A research worker stops. Its replacement needs the latest usable state, and may already have some of the artifacts. JustTP lets it request what is missing and reject an obsolete or incompatible offer before the body is sent. The application still has to verify that the checkpoint can resume the job. [Why we built it and when it is worth using](../WHY.txt).

The same pattern applies to agents on one machine or across vendors: a coding agent can hand a reviewer a pinned revision and test evidence without copying its entire session. The reviewer still needs its own scope. [Agent-to-agent handoff](../WHY.txt) is a target use case, not a shipped review integration.

## How it works

The sender offers a revision and the expected artifact. The receiver can request the body, use a verified cached copy, or refuse the offer before a large transfer. If it requests the body, it validates freshness and content again on arrival. The resulting receipt records what was accepted, not whether a model can use it or has authority to act.

In 36 loopback runs all policies reached the expected state. Optional preflight used **49.7% fewer application bytes** than hash reuse in the trace with stale or incompatible updates, but did not improve delivery time. With valid content it can add a round trip. Treat preflight as an option for expensive bodies at risk of rejection, not as a default.

This publication includes the specification, conformance cases and bounded benchmark evidence. The separate [JustTP source SDK v0.1.0 prerelease](https://github.com/nsolland/justtp/releases/tag/v0.1.0) exposes stock transport and local snapshot behavior. The state-offer benchmark and original fixtures are not part of that SDK.

[JustYou: identity and delegation](../README.md) · [Agent guide](AGENTS.md) · [REHT Research Group](../../README.md)
