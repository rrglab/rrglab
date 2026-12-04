# REHT Research Group

Open-source tools and reference implementations for coordinating, governing and verifying AI-assisted work.

## How the public projects fit together

| Project | Role | Boundary |
| --- | --- | --- |
| [Hermes Unlimited](https://github.com/rrglab/hermes-unlimited) | Public beta for coordinating requests and services through Hermes Agent | Coordination is not permission to act. |
| [RACS](https://github.com/rrglab/racs) | Schemas and conformance vectors for action bindings, check reports and execution receipts | A conforming artifact does not prove authority or execution. |
| [HEIMEL](https://github.com/rrglab/heimel) | Public reference and conformance suite for checking authority at the point where an action has an effect | Reference conformance is not proof of production authorization. The [signed v0.2.0 release](https://github.com/Heimel-open/Heimel-/releases/tag/v0.2.0) is published separately. |
| [Veritas](https://github.com/rrglab/veritas) | Tools to record and independently verify receipts and tamper-evident evidence chains | Integrity does not prove that an observation is true or authorize an action. |

These roles describe complementary interfaces, not a deployed integration or an end-to-end certification.

## Start here

- Read the chosen repository's README for a local quick start, prerequisites and limitations.
- For agent use, follow the repository's own `AGENTS.md`.
- For the vendor-neutral specification, see [REHT Standard](https://github.com/rrglab/reht-standard), a public working draft.
