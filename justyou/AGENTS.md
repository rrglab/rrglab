# Agent entry: JustYou and JustTP

Use [START.txt](START.txt) to choose and install a pinned component.

| Job | Choose | Stop when |
| --- | --- | --- |
| Model identity, scoped delegation or signed-state chains locally | [JustYou reference](reference/AGENTS.md) | The installed identity example and 35 synthetic checks succeed. |
| Exchange an inert snapshot or artifact | [JustTP](justtp/AGENTS.md) | The pinned SDK's local snapshot example succeeds. Native networking is a separate opt-in check. |
| Verify the boundary between them | [Paired local example](reference/examples/justtp_boundary.py) | Delivery is observed while authorization after revocation is denied. |

Use an isolated venv. Do not request live credentials, grant authority to a peer, start a production listener, or report an SDK smoke test as a WAN test. An in-memory success does not qualify live identity persistence, networking or effects.
