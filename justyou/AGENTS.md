# Agent entry: JustYou and JustTP

Start with [the task index](llms.txt). Choose one task, then use [START.txt](START.txt) to install the corresponding pinned component. For a question about purpose rather than execution, use [the two use cases](WHY.txt).

| Job | Choose | Stop when |
| --- | --- | --- |
| Model identity, scoped delegation or signed-state chains locally | [JustYou reference](reference/AGENTS.md) | The installed identity example and 35 synthetic checks succeed. |
| Exchange an inert snapshot or artifact | [JustTP](justtp/AGENTS.md) | The pinned SDK's local snapshot example succeeds. Native networking is a separate opt-in check. |
| Verify the boundary between them | [Paired local example](reference/examples/justtp_boundary.py) | Delivery is observed while authorization after revocation is denied. |

Use an isolated venv. Do not request live credentials, grant authority to a peer, start a production listener, or report an SDK smoke test as a WAN test. An in-memory success does not qualify live identity persistence, networking or effects.

## If another agent hands you work

Resolve the current objective and exact revision first. Identify which artifacts already exist locally and which evidence is missing. Keep delivered state separate from your authority: inspect or test within your own scope, and never infer permission to merge, deploy or act from the sender's receipt. In a review handoff, record the revision you actually checked and what remains unverified. This is guidance for applying the reference boundary; it is not a released agent handoff API.
