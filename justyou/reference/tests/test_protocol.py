from datetime import datetime, timezone

import pytest

from identity_layer import ActorKind, IdentityLayer, MessageKind, Protocol


NOW = datetime(2026, 9, 11, 9, 0, tzinfo=timezone.utc)


def test_same_protocol_covers_human_sensor_agent_and_organization():
    identities = IdentityLayer(clock=lambda: NOW)
    protocol = Protocol(identities)

    human = identities.register_actor(ActorKind.HUMAN)
    sensor = identities.register_actor(ActorKind.SENSOR)
    agent = identities.register_actor(ActorKind.RELAION)
    organization = identities.register_actor(ActorKind.ORGANIZATION)

    for sender, recipient, kind in [
        (sensor, agent, MessageKind.SENSE),
        (human, agent, MessageKind.MESSAGE),
        (agent, organization, MessageKind.EFFECT_REQUEST),
    ]:
        envelope = protocol.envelope(sender.actor_id, recipient.actor_id, kind, {"value": 1})
        wire = envelope.to_wire()
        assert wire["protocol"] == "justyou"
        assert wire["protocol_version"] == "0.1"
        assert wire["sender_actor_id"] == sender.actor_id
        assert wire["recipient_actor_id"] == recipient.actor_id


def test_transport_is_binding_not_identity():
    identities = IdentityLayer(clock=lambda: NOW)
    protocol = Protocol(identities)
    actor = identities.register_actor(ActorKind.HUMAN, actor_id="actor:sample-person")

    first = identities.bind_endpoint(actor.actor_id, "sample-person@example.test", "email")
    assert protocol.resolve_endpoints(actor.actor_id) == (("email", "sample-person@example.test"),)

    identities.unbind_endpoint(first.binding_id)
    identities.bind_endpoint(actor.actor_id, "device:ring-7", "ble")

    assert identities.get_actor(actor.actor_id).actor_id == "actor:sample-person"
    assert protocol.resolve_endpoints(actor.actor_id) == (("ble", "device:ring-7"),)


def test_relationship_reference_must_bind_both_parties():
    identities = IdentityLayer(clock=lambda: NOW)
    protocol = Protocol(identities)
    human = identities.register_actor(ActorKind.HUMAN)
    relaion = identities.register_actor(ActorKind.RELAION)
    company = identities.register_actor(ActorKind.COMPANY)
    relationship = identities.relate(human.actor_id, relaion.actor_id, "stewardship")

    valid = protocol.envelope(
        human.actor_id,
        relaion.actor_id,
        MessageKind.MESSAGE,
        {"text": "continue"},
        relationship_id=relationship.relationship_id,
    )
    assert valid.relationship_id == relationship.relationship_id

    with pytest.raises(ValueError, match="relationship does not bind"):
        protocol.envelope(
            human.actor_id,
            company.actor_id,
            MessageKind.MESSAGE,
            {"text": "invalid"},
            relationship_id=relationship.relationship_id,
        )


def test_unknown_actor_cannot_create_envelope():
    identities = IdentityLayer(clock=lambda: NOW)
    protocol = Protocol(identities)
    recipient = identities.register_actor(ActorKind.AGENT)

    with pytest.raises(KeyError):
        protocol.envelope("actor:missing", recipient.actor_id, MessageKind.EVENT, {})
