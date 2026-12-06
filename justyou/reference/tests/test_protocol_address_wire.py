from datetime import datetime, timedelta, timezone

import pytest

from identity_layer import (
    ActorKind,
    EnterpriseAuthContext,
    IdentityLayer,
    JustYouAddressSpace,
    MessageKind,
    Protocol,
)


def _protocol():
    identities = IdentityLayer()
    human = identities.register_actor(ActorKind.HUMAN, actor_id="actor:sample-person")
    execution = identities.register_actor(ActorKind.SERVICE, actor_id="actor:execution")
    addresses = JustYouAddressSpace(identities)
    addresses.claim("@sample-person", human.actor_id, "continuity:sample-person:v1")
    addresses.claim("@execution", execution.actor_id, "continuity:execution:v1")
    return Protocol(identities, addresses=addresses)


def _ema_context(**overrides):
    values = {
        "actor": "agent:justwork",
        "subject": "user:sample-person",
        "tenant": "tenant:valo",
        "resource": "linear",
        "scopes": frozenset({"issues:write"}),
        "expires_at": datetime.now(timezone.utc) + timedelta(minutes=10),
        "id_jag_digest": "a" * 64,
        "access_token_digest": "b" * 64,
    }
    values.update(overrides)
    return EnterpriseAuthContext(**values)


def test_address_envelope_exposes_stable_addresses_not_internal_actor_ids():
    protocol = _protocol()
    payload = {"text": "Start next test", "opaque": {"keep": [1, 2, 3]}}

    envelope = protocol.address_envelope(
        "@sample-person",
        "@execution",
        MessageKind.MESSAGE,
        payload,
        mandate_ref="mandate:sample-person:factory:v1",
        provenance={"transport": "telegram", "message_id": "42"},
    )
    wire = envelope.to_wire()

    assert wire["protocol"] == "justyou"
    assert wire["sender_address"] == "@sample-person"
    assert wire["recipient_address"] == "@execution"
    assert wire["mandate_ref"] == "mandate:sample-person:factory:v1"
    assert wire["payload"] == payload
    assert wire["provenance"] == {"transport": "telegram", "message_id": "42"}
    assert wire["auth_context"] is None
    assert "sender_actor_id" not in wire
    assert "recipient_actor_id" not in wire
    assert "capability_id" not in wire
    assert "model" not in wire
    assert "provider" not in wire
    assert "route" not in wire


def test_address_envelope_carries_ema_identity_context_without_credentials():
    protocol = _protocol()
    context = _ema_context(scopes=frozenset({"issues:read", "issues:write"}))

    wire = protocol.address_envelope(
        "@sample-person",
        "@execution",
        MessageKind.EFFECT_REQUEST,
        {"operation": "create_issue"},
        auth_context=context,
    ).to_wire()

    auth = wire["auth_context"]
    assert auth["profile"] == "mcp-enterprise-managed-auth"
    assert auth["actor"] == "agent:justwork"
    assert auth["subject"] == "user:sample-person"
    assert auth["tenant"] == "tenant:valo"
    assert auth["resource"] == "linear"
    assert auth["scopes"] == ["issues:read", "issues:write"]
    assert auth["id_jag_digest"] == "a" * 64
    assert auth["access_token_digest"] == "b" * 64
    assert auth["requires_fresh_authority"] is True
    assert "access_token" not in auth
    assert "id_jag" not in auth
    assert "authority_decision" not in auth


def test_ema_context_rejects_expired_identity_context():
    with pytest.raises(ValueError, match="expired"):
        _ema_context(expires_at=datetime.now(timezone.utc) - timedelta(seconds=1))


def test_ema_context_rejects_non_digest_credential_references():
    with pytest.raises(ValueError, match="digest"):
        _ema_context(id_jag_digest="raw-token")


def test_ema_context_cannot_disable_fresh_authority_requirement():
    with pytest.raises(ValueError, match="fresh authority"):
        _ema_context(requires_fresh_authority=False)


def test_address_envelope_fails_closed_for_unknown_address():
    protocol = _protocol()

    with pytest.raises(KeyError, match="unknown JustYou address"):
        protocol.address_envelope(
            "@missing",
            "@execution",
            MessageKind.MESSAGE,
            {"text": "hello"},
        )
