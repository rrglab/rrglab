# Public project catalogue

[Organization profile](https://github.com/rrglab) · [Agent quick start](AGENTS.md) · [Machine-readable catalogue](projects.json)

This catalogue covers 45 project entries; the 46th public repository is this profile/catalogue itself. The machine-readable catalogue (projects.json) covers the 42 entries that have a pinned release. See [reproducible start paths and catalogue checks](VERIFY.md).

Each project has a human start on the default branch, an agent guide, and a versioned artifact when available. **Start** is documentation on main. **Release** is a pinned piece of source or the canonical signed reference. For exact behavior, read the start guide at the release revision rather than assuming it matches main. Use local synthetic examples before any optional live action.

Five historical artifacts have no agent guide at the release commit: Agent Harness, HEIMEL, Idea Factory, Site Release Check and UI/UX Verifier. The **Agent guide** links still give current orientation; **Release start** links identify documents in the released tree, not commands guaranteed to check out that tree. Prefer [the pinned quick checks](VERIFY.md) where offered. Historical tags were not moved. Genesis, Intelligence Lifecycle and Empirical Validation Center are catalogued below without an agent guide or a pinned release; for them the Start link on main is the current orientation, and they are not yet in the machine-readable catalogue.

## Authority and conformance

Is an action authorized now, and what evidence supports that decision?

**Standalone example:** [Proposal is not permission](demos/governance/) is a synthetic, offline illustration, not a HEIMEL implementation.

- **[HEIMEL](https://github.com/rrglab/heimel)** · [Start](https://github.com/rrglab/heimel/blob/main/README.md) · [Agent guide](https://github.com/rrglab/heimel/blob/main/AGENTS.md) · [v0.2.0](https://github.com/Heimel-open/Heimel-/releases/tag/v0.2.0) · [release start](https://github.com/Heimel-open/Heimel-/blob/456e16935ac2cf0b4f47bc1343b5663cad240dea/START_HERE.txt) · [Pinned local check and signature limits](VERIFY.md#heimel--verify-the-signed-reference) · Apache-2.0 · signed reference
  Consequence-time authority contract and public reference conformance. Use the canonical signed v0.2.0 at Heimel-open. The rrglab repository is a reference mirror; no new signed release or production authorization is implied.

- **[REHT Standard](https://github.com/rrglab/reht-standard)** · [Start](https://github.com/rrglab/reht-standard/blob/main/README.md) · [Agent guide](https://github.com/rrglab/reht-standard/blob/main/AGENTS.md) · [v0.5.0-draft.1](https://github.com/rrglab/reht-standard/releases/tag/v0.5.0-draft.1) · [release start](https://github.com/rrglab/reht-standard/blob/0d97bada5d2823712ac1c61f0f2a27756dc5b587/README.md) · Apache-2.0 · working draft
  Vendor-neutral execution admissibility and evidence specification. Public working draft, not an adopted standard, certification or deployed service.

- **[RACS](https://github.com/rrglab/racs)** · [Start](https://github.com/rrglab/racs/blob/main/README.md) · [Agent guide](https://github.com/rrglab/racs/blob/main/AGENTS.md) · [source-v0.2.2-r1](https://github.com/rrglab/racs/releases/tag/source-v0.2.2-r1) · [release start](https://github.com/rrglab/racs/blob/0a455cdfd059bf79050bb307b87fe0e0a9e5d631/README.md) · Apache-2.0 · source refresh
  Portable action and evidence contracts with conformance vectors. Schema and vector checks do not grant authority or prove execution.

- **[Jackets](https://github.com/rrglab/jackets)** · [Start](https://github.com/rrglab/jackets/blob/main/README.md) · [Agent guide](https://github.com/rrglab/jackets/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/jackets/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/jackets/blob/8a47507d1eed9669f734e32cceb23a9fce990f3f/README.md) · MIT · prototype
  Agent mandates, scoped entitlement, revocation and admission contracts. In-memory contracts; not an identity provider, runtime authorization gateway or sandbox.

## Verification and quality

Measure observed behavior and verify receipts, tests or web releases.

- **[Veritas](https://github.com/rrglab/veritas)** · [Start](https://github.com/rrglab/veritas/blob/main/README.md) · [Agent guide](https://github.com/rrglab/veritas/blob/main/AGENTS.md) · [source-v0.2.0-r1](https://github.com/rrglab/veritas/releases/tag/source-v0.2.0-r1) · [release start](https://github.com/rrglab/veritas/blob/e7c8682abe42cff10fb003e1ec0cb198b2e65199/README.md) · MIT · source refresh
  Verify portable receipts, attestations and evidence against configured trust. Trust inputs matter; verification does not prove every upstream assertion.

- **[Quality Factory Lite](https://github.com/rrglab/pr-verification-lab)** · [Start](https://github.com/rrglab/pr-verification-lab/blob/main/README.md) · [Agent guide](https://github.com/rrglab/pr-verification-lab/blob/main/AGENTS.md) · [v0.1.1](https://github.com/rrglab/pr-verification-lab/releases/tag/v0.1.1) · [release start](https://github.com/rrglab/pr-verification-lab/blob/4b4862905186a945e0a7e00f605d6e0ceaba060c/README.md) · Apache-2.0 · source release
  Run commit-pinned local Python or Node tests and record receipts. Run only code you trust. Optional GitHub workflows are separate from the local verifier. Local verifier and optional reusable workflows are separate. A missing runtime or skipped test does not count as a pass.

- **[Site Release Check](https://github.com/rrglab/site-release-check)** · [Start](https://github.com/rrglab/site-release-check/blob/main/README.md) · [Agent guide](https://github.com/rrglab/site-release-check/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/site-release-check/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/site-release-check/blob/229ffd9f40ab6dfaab581ae6a70353ac08ef5d7b/README.md) · Apache-2.0 · source release
  Compare the contents served at a release URL with a supplied contract. Run against a site you own or are authorized to inspect; not proof of all production behavior. Use the default-branch AGENTS.md for current operator guidance. Start with the offline tests before any live readback.

- **[UI/UX Verifier](https://github.com/rrglab/uiux-verifier)** · [Start](https://github.com/rrglab/uiux-verifier/blob/main/README.md) · [Agent guide](https://github.com/rrglab/uiux-verifier/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/uiux-verifier/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/uiux-verifier/blob/8324b0a678e57ef6555567805ceb8f809c665878/README.md) · [Pinned local browser check](VERIFY.md#uiux-verifier) · Apache-2.0 · source release
  Run browser acceptance checks on a trusted local UI prototype. Browser setup is required for browser checks; scripted checks do not replace user research. Agent guide is on main. Browser test setup may download Playwright Chromium; local browser tests and dependency preparation are distinct.

- **[Revisjonsvakt](https://github.com/rrglab/revisjonsvakt)** · [Start](https://github.com/rrglab/revisjonsvakt/blob/main/README.md) · [Agent guide](https://github.com/rrglab/revisjonsvakt/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/revisjonsvakt/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/revisjonsvakt/blob/0d463052f282248688dd7d8ed04718c8a6281f2e/README.md) · MIT · source release
  Find indicators such as coverage exclusions and unsupported claims in local source. Heuristics, not vulnerability proof; reports can quote source. Scan only authorized inputs.

- **[Agent Exposure Discovery](https://github.com/rrglab/agent-exposure-discovery)** · [Start](https://github.com/rrglab/agent-exposure-discovery/blob/main/README.md) · [Agent guide](https://github.com/rrglab/agent-exposure-discovery/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/agent-exposure-discovery/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/agent-exposure-discovery/blob/d85731d5d012932827d78a998cc392c559ac01a7/README.md) · MIT · source release
  Inventory recognized agent processes and TCP connection scopes on local Linux. Passive and permission-limited; not an intrusion detector or proof of exfiltration.

- **[No IT Phone Home](https://github.com/rrglab/no-it-phone-home)** · [Start](https://github.com/rrglab/no-it-phone-home/blob/main/README.md) · [Agent guide](https://github.com/rrglab/no-it-phone-home/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/no-it-phone-home/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/no-it-phone-home/blob/82e040404416768b02c7fa5f49f424fa57667f1a/README.md) · MIT · prototype
  Render default-deny egress policy and evaluate example flows offline. Start with offline render/evaluate. Live enforcement is unverified; applying rules can break connectivity. Do not use the install/remove paths in a quick start or apply firewall changes on an occupied machine.

- **[Intelligence Lifecycle](https://github.com/rrglab/intelligence-lifecycle)** · [Start](https://github.com/rrglab/intelligence-lifecycle/blob/main/README.md) · Apache-2.0 · no pinned release
  Experimental framework for qualifying complete AI delivery configurations, not only models. No agent guide or pinned release yet; read main as the current state, not a qualified release.

- **[Empirical Validation Center](https://github.com/rrglab/empirical-validation-center)** · [Start](https://github.com/rrglab/empirical-validation-center/blob/main/README.md) · MIT · no pinned release
  Executable prototype for evidence-first outcome validation. No agent guide or pinned release yet; read main as the current state, not a qualified release.

## Agent execution and continuity

Plan scoped work, resume it, keep context and check what actually happened.

- **[Agent Harness](https://github.com/rrglab/agent-harness)** · [Start](https://github.com/rrglab/agent-harness/blob/main/README.md) · [Agent guide](https://github.com/rrglab/agent-harness/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/agent-harness/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/agent-harness/blob/abecb8ba1458f455dd66da79f67a970ce842ae4f/README.md) · [Pinned local check](VERIFY.md#agent-harness) · Apache-2.0 · source release
  A model-neutral loop for checking execution and outcomes. A source release does not qualify integrations or authorize external actions. Start with local tests or documented offline scenario; production clients are outside this release.

- **[Captain’s Bridge](https://github.com/rrglab/captains-bridge)** · [Start](https://github.com/rrglab/captains-bridge/blob/main/README.md) · [Agent guide](https://github.com/rrglab/captains-bridge/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/captains-bridge/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/captains-bridge/blob/e03fe8513f539fa99132fc0e0ff85b2364ed89d3/README.md) · MIT · source release
  Register skills and resolve declared tool requirements against scoped inventory. Public registry extract only; no private connectors, live routing or execution authority.

- **[VALO Skills Registry](https://github.com/rrglab/valo-skills-registry)** · [Start](https://github.com/rrglab/valo-skills-registry/blob/main/README.md) · [Agent guide](https://github.com/rrglab/valo-skills-registry/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/valo-skills-registry/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/valo-skills-registry/blob/6270967ce57d26e33b47e35671f15202b7af4049/README.md) · MIT · source release
  Resolve exact declared capabilities and fingerprint skill metadata. Does not install or run skills, verify actual evidence, or grant permission.

- **[Dirigent](https://github.com/rrglab/dirigent)** · [Start](https://github.com/rrglab/dirigent/blob/main/README.md) · [Agent guide](https://github.com/rrglab/dirigent/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/dirigent/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/dirigent/blob/309ddb522c91700ed0a68116896ea96eb3a60d02/README.md) · MIT · source release
  Local mission state, durable dispatch outbox and restart recovery. Trusted workers only; no sandbox or rollback of external effects.

- **[World Commander](https://github.com/rrglab/world-commander)** · [Start](https://github.com/rrglab/world-commander/blob/main/README.md) · [Agent guide](https://github.com/rrglab/world-commander/blob/main/AGENTS.md) · [source-v0.1.0-r1](https://github.com/rrglab/world-commander/releases/tag/source-v0.1.0-r1) · [release start](https://github.com/rrglab/world-commander/blob/f3d720c2db7426e1eb90a3b9aded51f7a96f9168/README.md) · MIT · source refresh
  Durable local scheduling, restarts and outcome-verification callbacks. Explicit acceptance is separate from process success; not a hosted orchestration service.

- **[Dyade](https://github.com/rrglab/dyade)** · [Start](https://github.com/rrglab/dyade/blob/main/README.md) · [Agent guide](https://github.com/rrglab/dyade/blob/main/AGENTS.md) · [source-v0.1.0-r1](https://github.com/rrglab/dyade/releases/tag/source-v0.1.0-r1) · [release start](https://github.com/rrglab/dyade/blob/3f84d233ba9e11190197506f544b52f6fbd904d0/README.md) · MIT · source refresh
  Local session history, scoped search and versioned agent memory. Public library, not the full private runtime. Forgetting retracts visibility, not physical erasure; limit access to authorized history.

- **[Varde](https://github.com/rrglab/varde)** · [Start](https://github.com/rrglab/varde/blob/main/README.md) · [Agent guide](https://github.com/rrglab/varde/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/varde/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/varde/blob/5581f27ce061e6fdad6f25699a28594c32fa06eb/README.md) · MIT · source release
  Portable session snapshots and evidence-anchored task continuity. Standalone extract; a readiness result is not authority to execute.

- **[Workflow ISA Compiler](https://github.com/rrglab/workflow-isa-compiler)** · [Start](https://github.com/rrglab/workflow-isa-compiler/blob/main/README.md) · [Agent guide](https://github.com/rrglab/workflow-isa-compiler/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/workflow-isa-compiler/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/workflow-isa-compiler/blob/3fce086c7996afc6b7f032e674c1b2d7bb25b7e7/README.md) · Apache-2.0 · source release
  Compile typed workflow graphs to inspectable static artifacts. No workflow executor, private runtime or deployment connector.

- **[VALO Function Fabric](https://github.com/rrglab/valo-function-fabric)** · [Start](https://github.com/rrglab/valo-function-fabric/blob/main/README.md) · [Agent guide](https://github.com/rrglab/valo-function-fabric/blob/main/AGENTS.md) · [v1.1.0](https://github.com/rrglab/valo-function-fabric/releases/tag/v1.1.0) · [release start](https://github.com/rrglab/valo-function-fabric/blob/0f386ac6554d76e0e6a6d71f40937cd30c044932/README.md) · Apache-2.0 · source release
  Typed function, graph and pack contracts with refinement checks. Declarative contracts only; not a compiler, runtime or permission system.

- **[JevRouter](https://github.com/rrglab/jevrouter)** · [Start](https://github.com/rrglab/jevrouter/blob/main/README.md) · [Agent guide](https://github.com/rrglab/jevrouter/blob/main/AGENTS.md) · [source-v0.1.0-r1](https://github.com/rrglab/jevrouter/releases/tag/source-v0.1.0-r1) · [release start](https://github.com/rrglab/jevrouter/blob/82eac774a489990ce12f15c00e965092e8a594f4/README.md) · MIT · source refresh
  Model routing and read-only Compute Scout discovery; start with the offline RRGLab demo. Catalog entries are not available capacity; offline examples do not dispatch or validate a live provider.

- **[Hermes Unlimited](https://github.com/rrglab/hermes-unlimited)** · [Start](https://github.com/rrglab/hermes-unlimited/blob/main/README.md) · [Agent guide](https://github.com/rrglab/hermes-unlimited/blob/main/AGENTS.md) · [source-v0.2.0-beta.8-r1](https://github.com/rrglab/hermes-unlimited/releases/tag/source-v0.2.0-beta.8-r1) · [release start](https://github.com/rrglab/hermes-unlimited/blob/d7fd52b94c6f07981591cb8206393acea469e1e1/README.md) · Apache-2.0 · beta
  Public plugin beta for scoped companies, services, requests and results in Hermes Agent. No production dispatch or payments. Read the v0.2.0-beta.8 source refresh, not a stable release. Use the standalone test path first; the beta release does not authorize company dispatch.

- **[Hermes Agent fork](https://github.com/rrglab/hermes-agent)** · [Start](https://github.com/rrglab/hermes-agent/blob/main/README.md) · [Agent guide](https://github.com/rrglab/hermes-agent/blob/main/AGENTS.md) · No separate REHT release · MIT · upstream fork
  Upstream Hermes Agent fork; separate from the REHT Hermes Unlimited plugin. Upstream attribution and instructions apply; not a separate REHT release.

## Discovery, simulation and signals

Collect public signals, generate hypotheses and compare explicit assumptions.

**Standalone example:** [Sovereignty dependency resilience](demos/sovereignty/) runs locally with synthetic data and no live scans.

**Method sample:** [Independent incident coding](methods/independent-incident-coding/) shows how unresolved findings stay unresolved.

- **[Speider](https://github.com/rrglab/speider)** · [Start](https://github.com/rrglab/speider/blob/main/README.md) · [Agent guide](https://github.com/rrglab/speider/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/speider/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/speider/blob/a5b82c1e189a6803e1117731503ec9f83bc61f6e/README.md) · MIT · source release
  Collect and normalize public RSS, JSON and TED signals. Start with the offline demo; live feeds require authorized access and may fail silently as empty results.

- **[BARO](https://github.com/rrglab/baro)** · [Start](https://github.com/rrglab/baro/blob/main/README.md) · [Agent guide](https://github.com/rrglab/baro/blob/main/AGENTS.md) · [v0.2.0](https://github.com/rrglab/baro/releases/tag/v0.2.0) · [release start](https://github.com/rrglab/baro/blob/69b9924b3abf3da70daa088704a5bf565793268e/README.md) · MIT · source release
  Deterministic signal and baseline observation pipeline. Observations and receipts are not causal or decision evidence on their own.

- **[Idea Factory](https://github.com/rrglab/idea-factory)** · [Start](https://github.com/rrglab/idea-factory/blob/main/README.md) · [Agent guide](https://github.com/rrglab/idea-factory/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/idea-factory/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/idea-factory/blob/03b1ca5d509ad331698d4c6002175d77faf76be4/README.md) · [Pinned local check](VERIFY.md#idea-factory) · MIT · source release
  Reproducible hypothesis testing and scenario simulation. The v0.1.0 release and newer main-branch exploration differ; do not infer empirical truth from simulations. For v0.1.0 follow the README pinned to the release commit; newer exploration and the main-branch agent file are not part of that tag.

- **[Inquiry Engine](https://github.com/rrglab/inquiry-engine)** · [Start](https://github.com/rrglab/inquiry-engine/blob/main/README.md) · [Agent guide](https://github.com/rrglab/inquiry-engine/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/inquiry-engine/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/inquiry-engine/blob/f3a5ecb30ecb7e4f4fb6b482b1d9b0ef81d07e38/README.md) · MIT · source release
  Divergent ideation, counterfactuals, falsification and prospective experiments. Start offline; configured model runs can send inputs and incur costs. Results are not empirical validation. Start with no-key tests. Take provider examples as separate opt-in work with explicit network and spend permission.

- **[Oracle Simulator](https://github.com/rrglab/oracle-simulator)** · [Start](https://github.com/rrglab/oracle-simulator/blob/main/README.md) · [Agent guide](https://github.com/rrglab/oracle-simulator/blob/main/AGENTS.md) · [v0.3.0](https://github.com/rrglab/oracle-simulator/releases/tag/v0.3.0) · [release start](https://github.com/rrglab/oracle-simulator/blob/1ac63bfbdadbe6fc5e2bcdf008d024106017e0b4/README.md) · [Pinned build and tests](VERIFY.md#oracle-simulator) · MIT · source release
  Bounded question-to-simulation, scenario exploration and reproducible replay. Only the public simulator. No private decision engine or later internal research. Optional SciPy solver.

- **[EMOS Game](https://github.com/rrglab/emos-game)** · [Start](https://github.com/rrglab/emos-game/blob/main/README.md) · [Agent guide](https://github.com/rrglab/emos-game/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/emos-game/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/emos-game/blob/9f70de424b56ed6d37b4a246000a354e81f64fdd/README.md) · MIT · source release
  Generate seeded enterprise scenarios and replay synthetic action streams. Illustrative assumptions, not real-world frequencies or validated economics.

## Provenance, spending and local data

Record evidence and reconcile costs without turning assertions into proof.

- **[Janus](https://github.com/rrglab/janus)** · [Start](https://github.com/rrglab/janus/blob/main/README.md) · [Agent guide](https://github.com/rrglab/janus/blob/main/AGENTS.md) · [source-v0.1.0-r1](https://github.com/rrglab/janus/releases/tag/source-v0.1.0-r1) · [release start](https://github.com/rrglab/janus/blob/2bbbb48cf5c80574e4002cb0214dfdfcd1b2181f/README.md) · MIT · source refresh
  Temporal fact journal and evidence-backed hypothesis toolkit. Evidence linkage is not proof of the proposition.

- **[Cavo](https://github.com/rrglab/cavo)** · [Start](https://github.com/rrglab/cavo/blob/main/README.md) · [Agent guide](https://github.com/rrglab/cavo/blob/main/AGENTS.md) · [v0.1.1](https://github.com/rrglab/cavo/releases/tag/v0.1.1) · [release start](https://github.com/rrglab/cavo/blob/874cbd35f4fb6738efd3612ab2363dd2bfceec65/README.md) · MIT · source release
  Reconcile AI usage, invoices and task-level cost observations. Use v0.1.1 for clean installation; accounting evidence does not establish causal ROI.

- **[VAIG](https://github.com/rrglab/vaig)** · [Start](https://github.com/rrglab/vaig/blob/main/README.md) · [Agent guide](https://github.com/rrglab/vaig/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/vaig/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/vaig/blob/759c70079814e691378ada85738e6966fa2c5234/README.md) · Apache-2.0 · source release
  Standalone evidence and risk assessment instruments. An unverified assessment is not attestation or execution authority.

- **[DIO](https://github.com/rrglab/dio)** · [Start](https://github.com/rrglab/dio/blob/main/README.md) · [Agent guide](https://github.com/rrglab/dio/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/dio/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/dio/blob/4b0d2975d5edac38ec0033d3e2f843a36b3c95c4/README.md) · MIT · source release
  Structure evidence references and verify bundle and transparency-log integrity. Public synthetic examples; integrity relative to trusted keys is not truth, identity or causation.

- **[Model Provenance API](https://github.com/rrglab/model-provenance-api)** · [Start](https://github.com/rrglab/model-provenance-api/blob/main/README.md) · [Agent guide](https://github.com/rrglab/model-provenance-api/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/model-provenance-api/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/model-provenance-api/blob/5d99260c0a99e8b2d4b719f712c15bfa1d94f47c/README.md) · MIT · prototype
  Record claims about model lifecycle and artifact lineage. Local in-memory demo with no authentication or cryptographic verification. Never expose it to untrusted clients.

- **[Personal Data Vault](https://github.com/rrglab/personal-data-vault)** · [Start](https://github.com/rrglab/personal-data-vault/blob/main/README.md) · [Agent guide](https://github.com/rrglab/personal-data-vault/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/personal-data-vault/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/personal-data-vault/blob/937de0ef86a9b9186ef277ea27b4f37c644c4049/README.md) · MIT · prototype
  Prototype for encrypted, compartmentalized in-memory JSON. Not durable storage or a production secret manager. Do not migrate existing encrypted data.

- **[Genesis](https://github.com/rrglab/genesis)** · [Start](https://github.com/rrglab/genesis/blob/main/README.md) · Apache-2.0 · no pinned release
  AI-assisted development provenance; document human decisions, tools and verification in a checkable artifact record. No agent guide or pinned release yet; read main as the current state, not a qualified release.

## Applied and experimental tools

Bounded public examples for voice, spatial, game and human-facing workflows.

- **[Babel Fish](https://github.com/rrglab/babelfish)** · [Start](https://github.com/rrglab/babelfish/blob/main/README.md) · [Agent guide](https://github.com/rrglab/babelfish/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/babelfish/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/babelfish/blob/f919c6c7de7c554982dd34a1fc7ce7feb0c7357f/README.md) · MIT · source release
  Find missing intake fields and prepare reviewable submission drafts. Unsigned drafts only; does not submit, grant authority or connect to agencies.

- **[Factory Dashboard](https://github.com/rrglab/factory-dashboard)** · [Start](https://github.com/rrglab/factory-dashboard/blob/main/README.md) · [Agent guide](https://github.com/rrglab/factory-dashboard/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/factory-dashboard/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/factory-dashboard/blob/70a53855516c856bf65a14be335d878c82d5ffa7/README.md) · MIT · source release
  Render a caller-supplied registry to static HTML. Synthetic examples; not live monitoring or an authoritative factory registry.

- **[Roomit](https://github.com/rrglab/roomit)** · [Start](https://github.com/rrglab/roomit/blob/main/README.md) · [Agent guide](https://github.com/rrglab/roomit/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/roomit/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/roomit/blob/63096f280cc2a60c51033584b0a262a0e5deee6f/README.md) · MIT · prototype
  Local visual practice coach with synthetic conversation exercises. No microphone capture, speech synthesis or external advice; not a validated health or learning intervention.

- **[Game Intelligence SDK](https://github.com/rrglab/game-intelligence-sdk)** · [Start](https://github.com/rrglab/game-intelligence-sdk/blob/main/README.md) · [Agent guide](https://github.com/rrglab/game-intelligence-sdk/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/game-intelligence-sdk/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/game-intelligence-sdk/blob/960397e25ceef27e3c79525144cfaf6cb0b8734e/README.md) · MIT · source release
  Validate the structure of publisher-facing game agent manifests. Does not run candidates, verify digest contents or qualify agents for competition.

- **[VALO Spatial](https://github.com/rrglab/valo-spatial)** · [Start](https://github.com/rrglab/valo-spatial/blob/main/README.md) · [Agent guide](https://github.com/rrglab/valo-spatial/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/valo-spatial/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/valo-spatial/blob/afed84f697fc1494fd269b4053adec76464481da/README.md) · MIT · prototype
  Local scene contracts, GLB structural checks and schematic preview. Structure checks do not guarantee safe rendering; the demo is not a 3D reconstruction.

- **[VALO Transcription](https://github.com/rrglab/valo-transcription)** · [Start](https://github.com/rrglab/valo-transcription/blob/main/README.md) · [Agent guide](https://github.com/rrglab/valo-transcription/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/valo-transcription/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/valo-transcription/blob/8f622fffa61f6b2802fdce215f57ff1001cae495/README.md) · MIT · source release
  Preserve podcast source fingerprints and optionally generate local timestamped transcripts. Offline tests cover catalog logic, not live audio retrieval or transcription quality; use media you have rights to process.

- **[VoiceGuard](https://github.com/rrglab/voiceguard)** · [Start](https://github.com/rrglab/voiceguard/blob/main/README.md) · [Agent guide](https://github.com/rrglab/voiceguard/blob/main/AGENTS.md) · [v0.1.0](https://github.com/rrglab/voiceguard/releases/tag/v0.1.0) · [release start](https://github.com/rrglab/voiceguard/blob/e32e5a5f0792267d2f2881274b7feb31b3bfad76/README.md) · MIT · source release
  Describe voice source fingerprints, rights references and revocation metadata. No audio synthesis or identity, consent or permission verification.

## Public specifications in this repository

[JustYou and JustTP](justyou/README.md) includes the [JustTP v0.1 state-offer profile](justyou/justtp/README.md). It also links to the [runnable JustYou identity reference](justyou/reference/README.md) and the separate [JustTP source SDK prerelease](https://github.com/nsolland/justtp/releases/tag/v0.1.0). The in-repository reference is not an additional project repository.

## Licensing and commercial use

From 14 December 2026, RRGlab-owned software follows [RSAL 1.0](RSAL-1.0.txt) within each repository's stated scope. Up to two commercial human users may use covered software without a license fee; a third requires a commercial license. AI agents are not human users. Earlier MIT/Apache grants and third-party licenses remain valid. The catalogue's historical release licenses remain unchanged; see `main_license` in [projects.json](projects.json) for the current branch policy. Paid offerings follow the [seven-day subscription policy](COMMERCIAL-SUBSCRIPTION-POLICY.txt).
