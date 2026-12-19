# JustTP agent entry

For actual installation, follow the [shared agent entry](../AGENTS.md) and [pinned SDK quick start](../START.txt). This directory is the public specification and evidence, not the package.

This is a public specification candidate, not a runtime, SDK, or authority source. The implementation lives in [`nsolland/justtp`](https://github.com/nsolland/justtp), at the implementation revision named in [PROFILE-0.2.txt](PROFILE-0.2.txt).

1. Read [PROFILE-0.2.txt](PROFILE-0.2.txt) at the selected Git revision. [PROFILE-0.1.txt](PROFILE-0.1.txt) is retained as the superseded historical profile.
2. Use [VECTORS.txt](VECTORS.txt) to check an implementation. The public cases are implementation-neutral; do not claim that the prose cases in this folder were executed as a suite merely because they are published here. Executable tests and their results are in the implementation repository and in [EVIDENCE.txt](EVIDENCE.txt).
3. [EVIDENCE.txt](EVIDENCE.txt) separates maintainer loopback evidence, implementation test results, independent-operator results, analysis and related REHT work that is not JustTP evidence. Do not infer production deployment, WAN performance or economic gains from it.
4. Keep transport acknowledgment, application acceptance, recipient qualification, authorization and independent observation separate.
5. A WAG or access token alone never authorizes a consequence. A receipt proves acceptance under the stated profile, not execution, correctness or goal attainment.
6. Do not transfer results between properties or profiles without independent evidence for the connection: TraXin settlement results, the planned PAP adapter and the separate MCP evidence profile do not establish JustTP conformance, production deployment or settlement.
