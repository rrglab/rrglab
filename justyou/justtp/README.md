# JustTP v0.2: state exchange and bounded consequence evidence for distributed intelligence

[Install and run the pinned SDK](../START.txt) · [Agent entry](AGENTS.md)

**Status: public specification candidate.** This folder is the public specification and evidence for JustTP. It is not the package, a runtime, an SDK or an authority source. The implementation lives in [`nsolland/justtp`](https://github.com/nsolland/justtp), synchronized here against main commit [`9f1012d181af6e25669a34f6068280e1acd78e66`](https://github.com/nsolland/justtp/tree/9f1012d181af6e25669a34f6068280e1acd78e66).

JustTP is an application-layer protocol for exchanging state and artifacts over existing network carriers. It does not replace QUIC, choose a model, issue identities, or by itself authorize execution.

## Start here

1. Read the [state-offer and WAG interoperability profiles](PROFILE-0.2.txt) for the envelope, offer/body exchange, consequence permits, receiver observations and HTTP reference surface. [Profile 0.1](PROFILE-0.1.txt) is retained as the superseded historical version.
2. Use the [conformance cases](VECTORS.txt) to check an implementation.
3. Read the [evidence](EVIDENCE.txt) before assuming a performance, interoperability or production claim.
4. For implementation detail, read [`WAG_JUSTTP.md`](https://github.com/nsolland/justtp/blob/9f1012d181af6e25669a34f6068280e1acd78e66/WAG_JUSTTP.md) and [`HTTP_SURFACE.md`](https://github.com/nsolland/justtp/blob/9f1012d181af6e25669a34f6068280e1acd78e66/HTTP_SURFACE.md) in the implementation repository.

## First use case: move a checkpoint, not the whole session

A research worker stops. Its replacement needs the latest usable state, and may already have some of the artifacts. JustTP lets it request what is missing and reject an obsolete or incompatible offer before the body is sent. The application still has to verify that the checkpoint can resume the job. [Why we built it and when it is worth using](../WHY.txt).

The same pattern applies to agents on one machine or across vendors: a coding agent can hand a reviewer a pinned revision and test evidence without copying its entire session. The reviewer still needs its own scope. [Agent-to-agent handoff](../WHY.txt) is a target use case, not a shipped review integration.

## How it works

The sender offers a revision and the expected artifact. The receiver can request the body, use a verified cached copy, or refuse the offer before a large transfer. If it requests the body, it validates freshness and content again on arrival. The resulting receipt records what was accepted, not whether a model can use it or has authority to act.

For a consequence envelope, v0.2 adds a separate WAG authentication frame and a single-use Execution Permit bound to the exact effect digest. A token alone never authorizes the consequence. A final PASS also requires a valid signed receipt and a signed receiver observation verified against an explicitly configured trust store, with the signed observation representing collection as independent, at least one arrival and an observed payload hash exactly equal to the authorized effect digest. That signed representation is not by itself proof of an independent operator.

The implementation now includes a runnable, stdlib-only HTTP reference surface with real RFC 7523 JWT-bearer WAG exchange, RFC 8693 dispatch, persistent SQLite replay/session state and signed receipts bound to a preregistered receiver identity. Non-loopback use requires TLS. This is a reference surface, not a production deployment claim: real key custody, HEIMEL/permit lookups, TLS termination, supervision and rate limiting remain operator-owned.

In the original 36 loopback state-offer runs, all policies reached the expected state. Optional preflight used **49.7% fewer application bytes** than hash reuse in the trace with stale or incompatible updates, but did not improve delivery time. With valid content it can add a round trip. Treat preflight as an option for expensive bodies at risk of rejection, not as a default.

## Evidence and limits

The evidence file now separates the December 6 maintainer state-offer benchmark, the implementation test suites for PR #4 and PR #5, the December 18 independent-operator exchanges, the December 19 RFC 10092 qualification analysis, and related REHT work that is expressly not JustTP evidence. They do not establish production deployment, real-key operation or cross-domain RFC 10092 chaining. The current implementation is intra-authorization-server; two-AS chaining remains unimplemented and unverified. A PAP adapter remains a plan with no implementation, and the separate MCP evidence profile's phase-1 results do not transfer to JustTP. JustTP acceptance is not economic settlement.

This publication includes the specification, conformance cases and bounded evidence. The separate [JustTP source SDK v0.1.0 prerelease](https://github.com/nsolland/justtp/releases/tag/v0.1.0) exposes the earlier stock transport and local snapshot behavior; use the pinned implementation commit above for the PR #4 and PR #5 WAG/HTTP work.

[JustYou: identity and delegation](../README.md) · [Agent guide](AGENTS.md) · [REHT Research Group](../../README.md)
