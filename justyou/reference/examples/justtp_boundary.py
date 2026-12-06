"""Demonstrate that a delivered envelope never grants permission."""
from identity_layer import ActorKind, IdentityLayer
from justtp import InMemoryTransport, JustTP, TransportEnvelope


def main():
    layer = IdentityLayer()
    owner = layer.register_actor(ActorKind.HUMAN)
    agent = layer.register_actor(ActorKind.AGENT)
    scope = dict(purpose="example-review", resource="artifact:example")
    grant = layer.grant_authority(owner.actor_id, agent.actor_id, "artifact.read", **scope)
    terms = dict(issuer_actor_id=owner.actor_id, **scope)

    carrier = InMemoryTransport()
    transport = JustTP(carrier)
    for endpoint in ("example-sender", "example-receiver"):
        transport.register_endpoint(endpoint)
    envelope = TransportEnvelope(
        "example-1", agent.actor_id, "state", "example-sender", "example-receiver",
        {"revision": 1, "artifact": "example"},
    )
    layer.revoke_authority(grant.grant_id)
    receipt = transport.send(envelope)
    allowed = layer.authorize(agent.actor_id, "artifact.read", **terms).allowed
    delivered_once = carrier.receive("example-receiver") == [envelope]
    if receipt["status"] != "delivered" or allowed or not delivered_once:
        raise SystemExit("Reference boundary check failed")
    print("Envelope delivered; scoped read denied after revocation; no artifact activated.")


if __name__ == "__main__":
    main()
