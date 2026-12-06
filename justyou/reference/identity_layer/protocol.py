from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any
from uuid import uuid4

from .address import JustYouAddressSpace
from .core import ActorKind, IdentityLayer


PROTOCOL = "justyou"
PROTOCOL_VERSION = "0.1"
ADDRESS_PROTOCOL_VERSION = "0.3"
EMA_PROFILE = "mcp-enterprise-managed-auth"
NO_DIRECT_AGENT_PATH = "NO_DIRECT_AGENT_PATH"


class MessageKind(str, Enum):
    SENSE = "sense"
    EVENT = "event"
    MESSAGE = "message"
    EFFECT_REQUEST = "effect_request"
    EFFECT_RESULT = "effect_result"


def _required_text(value: str, field_name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field_name} must be non-empty")
    return value


def _required_digest(value: str, field_name: str) -> str:
    _required_text(value, field_name)
    if len(value) != 64 or any(ch not in "0123456789abcdefABCDEF" for ch in value):
        raise ValueError(f"{field_name} must be a sha256 digest")
    return value.lower()


@dataclass(frozen=True)
class EnterpriseAuthContext:
    """Credential-free MCP Enterprise-Managed Authorization wire context.

    This is identity/access evidence only. It never represents consequence
    authority. Raw ID-JAGs and access tokens remain outside the wire contract;
    only their digests are carried for binding and replay evidence.
    """

    actor: str
    subject: str
    tenant: str
    resource: str
    scopes: frozenset[str]
    expires_at: datetime
    id_jag_digest: str
    access_token_digest: str
    profile: str = EMA_PROFILE
    requires_fresh_authority: bool = True

    def __post_init__(self) -> None:
        for field_name in ("actor", "subject", "tenant", "resource"):
            _required_text(getattr(self, field_name), field_name)
        if self.profile != EMA_PROFILE:
            raise ValueError("unsupported enterprise auth profile")
        if not self.scopes or any(
            not isinstance(scope, str) or not scope.strip() for scope in self.scopes
        ):
            raise ValueError("enterprise auth scopes must be non-empty")
        if self.expires_at.tzinfo is None or self.expires_at.utcoffset() is None:
            raise ValueError("enterprise auth expiry must be timezone-aware")
        if self.expires_at <= datetime.now(timezone.utc):
            raise ValueError("enterprise auth context expired")
        object.__setattr__(
            self,
            "id_jag_digest",
            _required_digest(self.id_jag_digest, "id_jag_digest"),
        )
        object.__setattr__(
            self,
            "access_token_digest",
            _required_digest(self.access_token_digest, "access_token_digest"),
        )
        if self.requires_fresh_authority is not True:
            raise ValueError("enterprise auth context must require fresh authority")

    def to_wire(self) -> dict[str, Any]:
        return {
            "profile": self.profile,
            "actor": self.actor,
            "subject": self.subject,
            "tenant": self.tenant,
            "resource": self.resource,
            "scopes": sorted(self.scopes),
            "expires_at": self.expires_at.astimezone(timezone.utc).isoformat(),
            "id_jag_digest": self.id_jag_digest,
            "access_token_digest": self.access_token_digest,
            "requires_fresh_authority": True,
        }


@dataclass(frozen=True)
class Envelope:
    """Legacy actor-id envelope retained for internal compatibility."""

    envelope_id: str
    sender_actor_id: str
    recipient_actor_id: str
    kind: MessageKind
    payload: dict[str, Any]
    created_at: datetime
    protocol: str = PROTOCOL
    protocol_version: str = PROTOCOL_VERSION
    relationship_id: str | None = None
    purpose: str | None = None
    correlation_id: str | None = None
    provenance: dict[str, str] = field(default_factory=dict)

    def to_wire(self) -> dict[str, Any]:
        return {
            "protocol": self.protocol,
            "protocol_version": self.protocol_version,
            "envelope_id": self.envelope_id,
            "sender_actor_id": self.sender_actor_id,
            "recipient_actor_id": self.recipient_actor_id,
            "kind": self.kind.value,
            "payload": self.payload,
            "created_at": self.created_at.isoformat(),
            "relationship_id": self.relationship_id,
            "purpose": self.purpose,
            "correlation_id": self.correlation_id,
            "provenance": self.provenance,
        }


@dataclass(frozen=True)
class AddressEnvelope:
    """Canonical external JustYou wire envelope.

    The stable JustYou addresses are the public identity surface. Internal actor
    IDs, model choice, capability selection, routing and consequence authority
    are deliberately absent from this wire contract.
    """

    envelope_id: str
    sender_address: str
    recipient_address: str
    kind: MessageKind
    payload: dict[str, Any]
    created_at: datetime
    protocol: str = PROTOCOL
    protocol_version: str = ADDRESS_PROTOCOL_VERSION
    relationship_id: str | None = None
    purpose: str | None = None
    correlation_id: str | None = None
    mandate_ref: str | None = None
    auth_context: EnterpriseAuthContext | None = None
    provenance: dict[str, str] = field(default_factory=dict)

    def to_wire(self) -> dict[str, Any]:
        return {
            "protocol": self.protocol,
            "protocol_version": self.protocol_version,
            "envelope_id": self.envelope_id,
            "sender_address": self.sender_address,
            "recipient_address": self.recipient_address,
            "kind": self.kind.value,
            "payload": self.payload,
            "created_at": self.created_at.isoformat(),
            "relationship_id": self.relationship_id,
            "purpose": self.purpose,
            "correlation_id": self.correlation_id,
            "mandate_ref": self.mandate_ref,
            "auth_context": self.auth_context.to_wire() if self.auth_context else None,
            "provenance": self.provenance,
        }


class Protocol:
    """Provider- and transport-neutral JustYou protocol surface.

    JustYou represents identity, continuity, addressability, mandate references,
    enterprise auth context and provenance. It does not reason, discover
    capabilities, choose models, route providers or grant consequence authority.

    NO_DIRECT_AGENT_PATH is enforced here so no transport or caller can create
    a peer-to-peer agent envelope. Agent communication must be mediated by a
    non-agent service such as the JustWork Board.
    """

    def __init__(
        self,
        identities: IdentityLayer,
        *,
        addresses: JustYouAddressSpace | None = None,
    ) -> None:
        self._identities = identities
        self._addresses = addresses

    def envelope(
        self,
        sender_actor_id: str,
        recipient_actor_id: str,
        kind: MessageKind,
        payload: dict[str, Any],
        *,
        relationship_id: str | None = None,
        purpose: str | None = None,
        correlation_id: str | None = None,
        provenance: dict[str, str] | None = None,
    ) -> Envelope:
        sender = self._identities.get_actor(sender_actor_id)
        recipient = self._identities.get_actor(recipient_actor_id)
        self._reject_direct_agent_path(sender.kind, recipient.kind)
        self._validate_relationship(sender_actor_id, recipient_actor_id, relationship_id)
        return Envelope(
            envelope_id=f"envelope:{uuid4()}",
            sender_actor_id=sender_actor_id,
            recipient_actor_id=recipient_actor_id,
            kind=kind,
            payload=dict(payload),
            created_at=datetime.now(timezone.utc),
            relationship_id=relationship_id,
            purpose=purpose,
            correlation_id=correlation_id,
            provenance=dict(provenance or {}),
        )

    def address_envelope(
        self,
        sender_address: str,
        recipient_address: str,
        kind: MessageKind,
        payload: dict[str, Any],
        *,
        relationship_id: str | None = None,
        purpose: str | None = None,
        correlation_id: str | None = None,
        mandate_ref: str | None = None,
        auth_context: EnterpriseAuthContext | None = None,
        provenance: dict[str, str] | None = None,
    ) -> AddressEnvelope:
        if self._addresses is None:
            raise RuntimeError("JustYou address space is not configured")
        sender = self._addresses.resolve(sender_address)
        recipient = self._addresses.resolve(recipient_address)
        self._reject_direct_agent_path(sender.kind, recipient.kind)
        self._validate_relationship(sender.actor_id, recipient.actor_id, relationship_id)
        if mandate_ref is not None and not mandate_ref.strip():
            raise ValueError("mandate_ref must be non-empty when provided")
        if auth_context is not None:
            if not isinstance(auth_context, EnterpriseAuthContext):
                raise TypeError("auth_context must be EnterpriseAuthContext")
            if auth_context.expires_at <= datetime.now(timezone.utc):
                raise ValueError("enterprise auth context expired")
        return AddressEnvelope(
            envelope_id=f"envelope:{uuid4()}",
            sender_address=sender.address,
            recipient_address=recipient.address,
            kind=kind,
            payload=dict(payload),
            created_at=datetime.now(timezone.utc),
            relationship_id=relationship_id,
            purpose=purpose,
            correlation_id=correlation_id,
            mandate_ref=mandate_ref,
            auth_context=auth_context,
            provenance=dict(provenance or {}),
        )

    def resolve_endpoints(self, recipient_actor_id: str) -> tuple[tuple[str, str], ...]:
        return tuple(
            (binding.transport, binding.endpoint)
            for binding in self._identities.endpoints_for(recipient_actor_id)
        )

    @staticmethod
    def _reject_direct_agent_path(sender_kind: ActorKind, recipient_kind: ActorKind) -> None:
        if sender_kind is ActorKind.AGENT and recipient_kind is ActorKind.AGENT:
            raise PermissionError(
                f"{NO_DIRECT_AGENT_PATH}: agent-to-agent communication requires board mediation"
            )

    def _validate_relationship(
        self,
        sender_actor_id: str,
        recipient_actor_id: str,
        relationship_id: str | None,
    ) -> None:
        if relationship_id is None:
            return
        relationships = self._identities.relationships_for(sender_actor_id)
        if relationship_id not in {item.relationship_id for item in relationships}:
            raise ValueError("relationship does not bind sender to recipient")
        relationship = next(item for item in relationships if item.relationship_id == relationship_id)
        if recipient_actor_id not in (
            relationship.source_actor_id,
            relationship.target_actor_id,
        ):
            raise ValueError("relationship does not bind sender to recipient")
