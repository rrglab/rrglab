from datetime import datetime, timedelta, timezone

import pytest

from identity_layer import ActorKind, IdentityLayer


NOW = datetime(2026, 9, 11, 9, 0, tzinfo=timezone.utc)


def test_actor_identity_survives_endpoint_replacement():
    layer = IdentityLayer(clock=lambda: NOW)
    human = layer.register_actor(ActorKind.HUMAN, actor_id="actor:sample-person")

    phone = layer.bind_endpoint(human.actor_id, "device:phone-1", "bluetooth")
    layer.unbind_endpoint(phone.binding_id)
    layer.bind_endpoint(human.actor_id, "device:ring-1", "ble")

    assert layer.get_actor("actor:sample-person") == human
    assert [binding.endpoint for binding in layer.endpoints_for(human.actor_id)] == ["device:ring-1"]


def test_every_identity_bearing_entity_uses_same_actor_model():
    layer = IdentityLayer(clock=lambda: NOW)

    kinds = [
        ActorKind.HUMAN,
        ActorKind.AGENT,
        ActorKind.RELAION,
        ActorKind.DEVICE,
        ActorKind.COMPANY,
        ActorKind.ORGANIZATION,
        ActorKind.SERVICE,
        ActorKind.MACHINE,
        ActorKind.SENSOR,
    ]

    actors = [layer.register_actor(kind) for kind in kinds]

    assert [actor.kind for actor in actors] == kinds
    assert len({actor.actor_id for actor in actors}) == len(kinds)


def test_relationship_survives_channel_change():
    layer = IdentityLayer(clock=lambda: NOW)
    human = layer.register_actor(ActorKind.HUMAN)
    agent = layer.register_actor(ActorKind.RELAION)

    relationship = layer.relate(human.actor_id, agent.actor_id, "stewardship")
    first = layer.bind_endpoint(agent.actor_id, "mcp://old-host", "mcp")
    layer.unbind_endpoint(first.binding_id)
    layer.bind_endpoint(agent.actor_id, "https://new-host.example", "https")

    assert layer.relationships_for(human.actor_id) == (relationship,)
    assert layer.relationships_for(agent.actor_id) == (relationship,)


def test_authority_is_resolved_fresh_and_revocation_fails_closed():
    layer = IdentityLayer(clock=lambda: NOW)
    company = layer.register_actor(ActorKind.COMPANY)
    agent = layer.register_actor(ActorKind.AGENT)

    grant = layer.grant_authority(
        company.actor_id,
        agent.actor_id,
        "payment.execute",
        purpose="supplier-payment",
        resource="invoice:42",
        expires_at=NOW + timedelta(minutes=10),
    )

    allowed = layer.authorize(
        agent.actor_id,
        "payment.execute",
        purpose="supplier-payment",
        resource="invoice:42",
        issuer_actor_id=company.actor_id,
    )
    assert allowed.allowed is True
    assert allowed.grant_id == grant.grant_id

    layer.revoke_authority(grant.grant_id)

    denied = layer.authorize(
        agent.actor_id,
        "payment.execute",
        purpose="supplier-payment",
        resource="invoice:42",
        issuer_actor_id=company.actor_id,
    )
    assert denied.allowed is False
    assert denied.grant_id is None


def test_scoped_grant_does_not_authorize_different_resource_or_purpose():
    layer = IdentityLayer(clock=lambda: NOW)
    organization = layer.register_actor(ActorKind.ORGANIZATION)
    device = layer.register_actor(ActorKind.DEVICE)

    layer.grant_authority(
        organization.actor_id,
        device.actor_id,
        "door.unlock",
        purpose="employee-entry",
        resource="door:hq-west",
    )

    assert not layer.authorize(
        device.actor_id,
        "door.unlock",
        purpose="delivery",
        resource="door:hq-west",
    ).allowed
    assert not layer.authorize(
        device.actor_id,
        "door.unlock",
        purpose="employee-entry",
        resource="door:hq-east",
    ).allowed


def test_expired_grant_is_denied():
    layer = IdentityLayer(clock=lambda: NOW)
    issuer = layer.register_actor(ActorKind.HUMAN)
    subject = layer.register_actor(ActorKind.AGENT)

    layer.grant_authority(
        issuer.actor_id,
        subject.actor_id,
        "message.send",
        expires_at=NOW - timedelta(seconds=1),
    )

    assert not layer.authorize(subject.actor_id, "message.send").allowed


def test_unknown_actor_fails_closed():
    layer = IdentityLayer(clock=lambda: NOW)

    with pytest.raises(KeyError):
        layer.bind_endpoint("actor:missing", "device:x", "ble")

    with pytest.raises(KeyError):
        layer.authorize("actor:missing", "anything")


def test_naive_clock_is_rejected():
    layer = IdentityLayer(clock=lambda: datetime(2026, 9, 11, 9, 0))

    with pytest.raises(ValueError, match="timezone-aware"):
        layer.register_actor(ActorKind.HUMAN)
