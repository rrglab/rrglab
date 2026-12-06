# REHT Research Group

<a href="https://reht.dev/"><img src="assets/reht-logo.svg" width="176" alt="REHT logo"></a>

**Your Imagination, Realized.**

We build tools to help teams **run AI with explicit authority, verify the results, and retain what they learn** without tying their work to a single model provider. We treat model capacity as an input. The longer-lived value is the evidence, workflows and capabilities a team can govern and reuse.

The public collection is a set of separately licensed tools, contracts and experiments. It is **not** one hosted platform or a claim that the components are integrated, certified or production-ready.

[REHT website](https://reht.dev/) · [Browse every public project](https://github.com/rrglab/rrglab/blob/main/CATALOG.md) · [Agent quick start](https://github.com/rrglab/rrglab/blob/main/AGENTS.md) · [Project data on GitHub](https://github.com/rrglab/rrglab/blob/main/projects.json) · [Reproduce the checks](https://github.com/rrglab/rrglab/blob/main/VERIFY.md)

## Start here

1. **Verify a result.** [Did the right version reach a website?](https://github.com/rrglab/rrglab/blob/main/VERIFY.md#site-release-check) · [Did a local test run at the right commit?](https://github.com/rrglab/rrglab/blob/main/VERIFY.md#quality-factory-lite--get-one-receipt) · [Does an existing receipt chain verify?](https://github.com/rrglab/rrglab/blob/main/VERIFY.md#veritas--verify-an-existing-receipt-chain).
2. **Check the authority boundary.** [HEIMEL v0.2.0](https://github.com/rrglab/rrglab/blob/main/VERIFY.md#heimel--verify-the-signed-reference) has 79 public conformance vectors. It is a reference, not production enforcement.
3. **Try an offline demo.** [Proposal is not permission](https://github.com/rrglab/rrglab/blob/main/demos/governance/index.html) · [What happens if a key supplier goes down?](https://github.com/rrglab/rrglab/blob/main/demos/sovereignty/index.html). Choose **Download raw file** on GitHub and open the HTML in your browser. No account, server, or API key is needed to run either demo locally.

### Demo: The agent says “done.” What can you prove?

**Run one trusted local test → get a receipt → check what it actually says.**

| In one synthetic run | What the receipt records |
| --- | --- |
| **PASS** | 1 test passed, 0 skipped. |
| **Which code?** | Fixture commit `a5898d7`, not whatever is on main. |
| **Which output?** | A SHA-256 digest of the output, not a copy of the log. |

[Run the same example without an API key](https://github.com/rrglab/rrglab/blob/main/VERIFY.md#quality-factory-lite--get-one-receipt) · [See the example receipt](https://github.com/rrglab/rrglab/blob/main/VERIFY.md#example-receipt)

This is local evidence for one test. It does not say the whole change is correct or safe to ship, and it is not an independent attestation. Veritas is a separate tool for compatible evidence chains, not the next step in this recipe.

<details>
<summary>Check a website instead: Site Release Check v0.1.0</summary>

Requires Git, Node.js 18+ and npm. GitHub access is needed to fetch source; the 9 tests run on local fixtures, without API keys.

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

</details>

<details>
<summary>Browse the full collection by job and see how projects relate</summary>

## Browse by job

| I need to… | Start here | Know the boundary |
| --- | --- | --- |
| Understand what an agent is allowed to do | [HEIMEL signed reference](https://github.com/Heimel-open/Heimel-/releases/tag/v0.2.0), [REHT working draft](https://github.com/rrglab/reht-standard), [RACS](https://github.com/rrglab/racs) | Contracts and reference checks are not production authorization. |
| Check a test run, receipt or web release | **Test a trusted checkout and issue a receipt:** [Quality Factory Lite](https://github.com/rrglab/pr-verification-lab). **Check evidence you already have:** [Veritas](https://github.com/rrglab/veritas). **Check the content a website serves:** [Site Release Check](https://github.com/rrglab/rrglab/blob/main/VERIFY.md#site-release-check). | Test results and receipts are evidence, not a substitute for trust policy. |
| Run or resume bounded work | [Agent Harness](https://github.com/rrglab/agent-harness), [Dirigent](https://github.com/rrglab/dirigent), [Varde](https://github.com/rrglab/varde) | Start locally with trusted inputs. Permission and sandboxing are separate. |
| Explore an idea or compare scenarios | [Oracle Simulator](https://github.com/rrglab/oracle-simulator), [Idea Factory](https://github.com/rrglab/idea-factory), [Inquiry Engine](https://github.com/rrglab/inquiry-engine) | Assumptions and simulations are not forecasts. Start with the offline examples. |
| Inspect AI spend or collect public signals | [Cavo](https://github.com/rrglab/cavo), [Speider](https://github.com/rrglab/speider), [BARO](https://github.com/rrglab/baro) | Distinguish observed costs and signals from causal impact. |
| Try the Hermes plugin or scout model providers | [Hermes Unlimited beta](https://github.com/rrglab/hermes-unlimited), [JevRouter](https://github.com/rrglab/jevrouter) | Start offline. A beta or a provider listing is not a qualified execution route. |

**Try it offline:** [Sovereignty dependency demo](https://github.com/rrglab/rrglab/tree/main/demos/sovereignty). See what happens when a supplier goes down and why testing one fallback may not restore a whole service.

**Learn the boundary:** [Proposal is not permission](https://github.com/rrglab/rrglab/tree/main/demos/governance) is a local governance demo. [Independent incident coding](https://github.com/rrglab/rrglab/tree/main/methods/independent-incident-coding) shows how to keep conflicting assessments and leave an unsupported conclusion unresolved.

## How the pieces relate

- **Discover and compare:** Speider and BARO observe signals; Idea Factory, Inquiry Engine and Oracle Simulator let you test explicit alternatives. Oracle reuses public Idea Factory modules.
- **Plan and run:** Captain’s Bridge and Skills Registry describe available capabilities. Workflow ISA Compiler builds static workflow artifacts. Agent Harness and Dirigent address execution; Varde and Dyade address continuity.
- **Govern and verify:** REHT Standard, HEIMEL and RACS describe different parts of the authorization or evidence boundary. Quality Factory Lite produces local test receipts; Veritas verifies evidence. Cavo reconciles usage and invoices without claiming ROI.
- **Integrate selectively:** Hermes Unlimited is a plugin for Hermes Agent, which has its own [upstream project](https://github.com/NousResearch/hermes-agent). The rest of this map is a guide to roles, not an assurance that every pair interoperates.

</details>

## Model access

All public projects have an agent entry point and are usable through their
documented interfaces. See `model_access` in [projects.json](https://github.com/rrglab/rrglab/blob/main/projects.json)
for the documented access mode of each project. Where model calls are supported,
use the project's own explicit provider configuration. For example, the
[Oracle browser simulator](https://rrglab.github.io/oracle-simulator/) accepts
portable model proposals; its local server supports OpenAI-compatible endpoints.
Deterministic tools do not acquire an LLM dependency. Model access is not
permission to use credentials, spend money or send private information.

## Start as an agent

1. Read [the public entry guide](https://github.com/rrglab/rrglab/blob/main/AGENTS.md) or [`llms.txt` on GitHub](https://github.com/rrglab/rrglab/blob/main/llms.txt). Select a project by job and limit in [`projects.json` on GitHub](https://github.com/rrglab/rrglab/blob/main/projects.json). If the raw host is blocked, use the GitHub file view or [Contents API instructions](https://github.com/rrglab/rrglab/blob/main/VERIFY.md#fetch-the-catalogue-without-the-raw-host).
2. Use the catalogue’s `quick_check.steps` if present. Otherwise verify the **release commit** before running compatible commands. Default-branch guides are for orientation and may describe newer features.
3. Prefer documented local tests or synthetic examples first. Ask the operator before sending private data to a service, making metered requests, changing infrastructure, or acting outside agreed scope.

Most downloads are GitHub **source releases**, not packages published to a registry. Beta, draft, prototype and signed reference are distinct statuses. The catalogue links the exact artifact and license.

## JustYou and JustTP

[JustYou identity reference](justyou/reference/README.md) · [JustTP v0.1 specification](justyou/justtp/README.md) · [JustTP source SDK prerelease](https://github.com/nsolland/justtp/releases/tag/v0.1.0). Companion references, not a production identity service or a qualified integration.

[Why we built them](justyou/WHY.txt): continue stateful AI work on another worker without repeating the work or carrying over permission by accident.
