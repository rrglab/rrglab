from identity_layer import ActorKind, IdentityLayer
from identity_layer.address import JustYouAddressSpace


def test_kite_address_survives_channel_changes():
    identities = IdentityLayer()
    kite = identities.register_actor(ActorKind.COMPANY, actor_id="actor:kite", label="Nike")
    space = JustYouAddressSpace(identities)

    space.claim("@kite", kite.actor_id, "continuity:kite:v1")
    space.bind_channel("@kite", "commerce", "https://shop.example.test")
    space.bind_channel("@kite", "settlement", "merchant:us")
    space.bind_channel("@kite", "physical", "pickup:example")

    before = space.resolve("@kite")
    space.bind_channel("@kite", "commerce", "api:new-commerce-provider")
    after = space.resolve("@kite")

    assert before.actor_id == after.actor_id == "actor:kite"
    assert before.continuity_ref == after.continuity_ref == "continuity:kite:v1"
    assert {channel.channel for channel in after.channels} == {"commerce", "settlement", "physical"}
    assert next(channel.endpoint for channel in after.channels if channel.channel == "commerce") == "api:new-commerce-provider"


def test_same_address_model_applies_to_human_ai_machine_service_and_object_like_sensor():
    identities = IdentityLayer()
    space = JustYouAddressSpace(identities)

    cases = (
        ("@sample-person", ActorKind.HUMAN),
        ("@agent-x", ActorKind.AGENT),
        ("@machine-17", ActorKind.MACHINE),
        ("@service-pay", ActorKind.SERVICE),
        ("@sensor-44", ActorKind.SENSOR),
    )

    for address, kind in cases:
        actor = identities.register_actor(kind)
        record = space.claim(address, actor.actor_id, f"continuity:{actor.actor_id}")
        assert record.address == address
        assert record.kind == kind


def test_unknown_address_fails_closed():
    space = JustYouAddressSpace(IdentityLayer())
    try:
        space.resolve("@unknown")
    except KeyError as exc:
        assert "unknown JustYou address" in str(exc)
    else:
        raise AssertionError("unknown address must fail closed")


def test_address_is_not_authority():
    identities = IdentityLayer()
    human = identities.register_actor(ActorKind.HUMAN, actor_id="actor:human")
    space = JustYouAddressSpace(identities)
    space.claim("@human", human.actor_id, "continuity:human:v1")

    assert space.resolve("@human").actor_id == human.actor_id
    decision = identities.authorize(human.actor_id, "pay", resource="merchant:us")
    assert decision.allowed is False
