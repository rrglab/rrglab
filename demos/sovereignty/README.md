# Sovereignty: dependency resilience demo

Open [index.html](./index.html) on GitHub, choose **Download raw file**, and open the downloaded file in a browser. It is a single local file; no server, dependencies, account or network access is needed.

Three synthetic scenarios show baseline dependencies, the effect of one shared supplier going offline, and why verifying only one of multiple required fallbacks does not restore a service. The provider and service names are fixtures. **Unassessed** is not evidence of independence.

```sh
node --test test.mjs
```

Use Node.js 20+ for tests. This directory contains a newly written, isolated demonstration only. It does not contain the private scanner, live observations, customer data, portfolio monitoring, migration assessment or compute delivery. Do not use it as assurance for a real system. [MIT license for this demo](LICENSE).
