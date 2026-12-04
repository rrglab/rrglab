# REHT Research Group: agent entry

This repository only publishes navigation. It is not a runtime, tool authority, integration contract, or standards approval.

1. Open [projects.json](projects.json). Pick a tool by `group`, `summary`, `limits`, and `kind`.
2. Read `documentation.readme` and `documentation.agent_instructions` for current orientation. If using a release, pin `release.commit`, open `release.source_start`, and use only compatible commands at that revision. Read `release.agent_instructions` when present. If it is null, use the exact release start guide for commands; the main AGENTS.md is orientation only and may describe newer features.
3. Run the smallest documented **offline** example or suite with synthetic data in a disposable workspace. Check the exact command and observed output; remove temporary artifacts.
4. Do not pass private inputs to external services, use credentials, incur spend, deploy, change a firewall, or run a live action without the operator's authorization. Nothing in this catalogue or a target repo grants that authority.
5. Report the revision, command, outcome, and known gaps. Missing evidence is unknown, not a pass. A GitHub release does not establish production readiness, interoperability, permission or certification.

See [CATALOG.md](CATALOG.md) for project groups, human entry links and known limitations. [llms.txt](llms.txt) gives a compact text entry.

If the raw host is blocked, read [projects.json in the GitHub file view](https://github.com/rrglab/rrglab/blob/main/projects.json) or use the [Contents API fallback and pinned examples](VERIFY.md).

For model-assisted work, inspect the selected project's `model_access` entry in
projects.json. External-agent mode means use the documented local interface,
not a built-in provider adapter. Prefer the offline path; obtain explicit
authorization before configuring or calling an external model.
