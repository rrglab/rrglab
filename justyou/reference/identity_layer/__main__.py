"""A local identity and revocation example; does not run an action."""
from identity_layer import ActorKind, IdentityLayer


def main():
    layer = IdentityLayer()
    owner = layer.register_actor(ActorKind.HUMAN)
    agent = layer.register_actor(ActorKind.AGENT)
    layer.bind_endpoint(agent.actor_id, "device:example", "local")
    scope = dict(purpose="example-review", resource="artifact:example")
    grant = layer.grant_authority(owner.actor_id, agent.actor_id, "artifact.read", **scope)
    decision = dict(issuer_actor_id=owner.actor_id, **scope)
    allowed = layer.authorize(agent.actor_id, "artifact.read", **decision).allowed
    layer.revoke_authority(grant.grant_id)
    revoked = not layer.authorize(agent.actor_id, "artifact.read", **decision).allowed
    if not (allowed and revoked):
        raise SystemExit("Reference check failed")
    print("Scoped read: allowed; after revocation: denied.")


if __name__ == "__main__":
    main()
