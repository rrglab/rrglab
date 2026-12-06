from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Callable, Iterable
from uuid import uuid4


class ActorKind(str, Enum):
    HUMAN = "human"
    AGENT = "agent"
    RELAION = "relaion"
    DEVICE = "device"
    COMPANY = "company"
    ORGANIZATION = "organization"
    SERVICE = "service"
    MACHINE = "machine"
    SENSOR = "sensor"


@dataclass(frozen=True)
class Actor:
    actor_id: str
    kind: ActorKind
    label: str | None = None
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass(frozen=True)
class EndpointBinding:
    binding_id: str
    actor_id: str
    endpoint: str
    transport: str
    bound_at: datetime
    metadata: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class Relationship:
    relationship_id: str
    source_actor_id: str
    target_actor_id: str
    relationship_type: str
    created_at: datetime
    metadata: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class AuthorityGrant:
    grant_id: str
    issuer_actor_id: str
    subject_actor_id: str
    capability: str
    purpose: str | None
    resource: str | None
    not_before: datetime | None
    expires_at: datetime | None
    issued_at: datetime


@dataclass(frozen=True)
class AuthorityDecision:
    allowed: bool
    reason: str
    grant_id: str | None
    decided_at: datetime


class IdentityLayer:
    """In-memory reference kernel for universal actor identity.

    Stable actor identity is separate from endpoints. Endpoints can change without
    replacing actor identity. Authority is evaluated from current state for every
    consequence-bearing decision.
    """

    def __init__(self, clock: Callable[[], datetime] | None = None) -> None:
        self._clock = clock or (lambda: datetime.now(timezone.utc))
        self._actors: dict[str, Actor] = {}
        self._bindings: dict[str, EndpointBinding] = {}
        self._relationships: dict[str, Relationship] = {}
        self._grants: dict[str, AuthorityGrant] = {}
        self._revoked_grants: set[str] = set()

    def register_actor(
        self,
        kind: ActorKind,
        *,
        actor_id: str | None = None,
        label: str | None = None,
    ) -> Actor:
        actor_id = actor_id or f"actor:{uuid4()}"
        if actor_id in self._actors:
            raise ValueError(f"actor already exists: {actor_id}")
        actor = Actor(actor_id=actor_id, kind=kind, label=label, created_at=self._now())
        self._actors[actor_id] = actor
        return actor

    def get_actor(self, actor_id: str) -> Actor:
        try:
            return self._actors[actor_id]
        except KeyError as exc:
            raise KeyError(f"unknown actor: {actor_id}") from exc

    def bind_endpoint(
        self,
        actor_id: str,
        endpoint: str,
        transport: str,
        *,
        metadata: dict[str, str] | None = None,
    ) -> EndpointBinding:
        self.get_actor(actor_id)
        if not endpoint:
            raise ValueError("endpoint must be non-empty")
        if not transport:
            raise ValueError("transport must be non-empty")
        binding = EndpointBinding(
            binding_id=f"binding:{uuid4()}",
            actor_id=actor_id,
            endpoint=endpoint,
            transport=transport,
            bound_at=self._now(),
            metadata=dict(metadata or {}),
        )
        self._bindings[binding.binding_id] = binding
        return binding

    def unbind_endpoint(self, binding_id: str) -> EndpointBinding:
        try:
            return self._bindings.pop(binding_id)
        except KeyError as exc:
            raise KeyError(f"unknown binding: {binding_id}") from exc

    def endpoints_for(self, actor_id: str) -> tuple[EndpointBinding, ...]:
        self.get_actor(actor_id)
        return tuple(binding for binding in self._bindings.values() if binding.actor_id == actor_id)

    def bindings_for(self, actor_id: str) -> tuple[EndpointBinding, ...]:
        """Compatibility alias for callers that refer to endpoint bindings."""
        return self.endpoints_for(actor_id)

    def relate(
        self,
        source_actor_id: str,
        target_actor_id: str,
        relationship_type: str,
        *,
        metadata: dict[str, str] | None = None,
    ) -> Relationship:
        self.get_actor(source_actor_id)
        self.get_actor(target_actor_id)
        if not relationship_type:
            raise ValueError("relationship_type must be non-empty")
        relationship = Relationship(
            relationship_id=f"relationship:{uuid4()}",
            source_actor_id=source_actor_id,
            target_actor_id=target_actor_id,
            relationship_type=relationship_type,
            created_at=self._now(),
            metadata=dict(metadata or {}),
        )
        self._relationships[relationship.relationship_id] = relationship
        return relationship

    def relationships_for(self, actor_id: str) -> tuple[Relationship, ...]:
        self.get_actor(actor_id)
        return tuple(
            relationship
            for relationship in self._relationships.values()
            if actor_id in (relationship.source_actor_id, relationship.target_actor_id)
        )

    def grant_authority(
        self,
        issuer_actor_id: str,
        subject_actor_id: str,
        capability: str,
        *,
        purpose: str | None = None,
        resource: str | None = None,
        not_before: datetime | None = None,
        expires_at: datetime | None = None,
    ) -> AuthorityGrant:
        self.get_actor(issuer_actor_id)
        self.get_actor(subject_actor_id)
        if not capability:
            raise ValueError("capability must be non-empty")
        if not_before and expires_at and expires_at <= not_before:
            raise ValueError("expires_at must be after not_before")
        grant = AuthorityGrant(
            grant_id=f"grant:{uuid4()}",
            issuer_actor_id=issuer_actor_id,
            subject_actor_id=subject_actor_id,
            capability=capability,
            purpose=purpose,
            resource=resource,
            not_before=not_before,
            expires_at=expires_at,
            issued_at=self._now(),
        )
        self._grants[grant.grant_id] = grant
        return grant

    def revoke_authority(self, grant_id: str) -> None:
        if grant_id not in self._grants:
            raise KeyError(f"unknown grant: {grant_id}")
        self._revoked_grants.add(grant_id)

    def authorize(
        self,
        subject_actor_id: str,
        capability: str,
        *,
        purpose: str | None = None,
        resource: str | None = None,
        issuer_actor_id: str | None = None,
    ) -> AuthorityDecision:
        self.get_actor(subject_actor_id)
        now = self._now()
        for grant in self._candidate_grants(subject_actor_id, capability, issuer_actor_id):
            if grant.grant_id in self._revoked_grants:
                continue
            if grant.not_before and now < self._normalize(grant.not_before):
                continue
            if grant.expires_at and now >= self._normalize(grant.expires_at):
                continue
            if grant.purpose is not None and grant.purpose != purpose:
                continue
            if grant.resource is not None and grant.resource != resource:
                continue
            return AuthorityDecision(True, "current grant permits effect", grant.grant_id, now)
        return AuthorityDecision(False, "no current grant permits effect", None, now)

    def _candidate_grants(
        self,
        subject_actor_id: str,
        capability: str,
        issuer_actor_id: str | None,
    ) -> Iterable[AuthorityGrant]:
        return (
            grant
            for grant in self._grants.values()
            if grant.subject_actor_id == subject_actor_id
            and grant.capability == capability
            and (issuer_actor_id is None or grant.issuer_actor_id == issuer_actor_id)
        )

    def _now(self) -> datetime:
        return self._normalize(self._clock())

    @staticmethod
    def _normalize(value: datetime) -> datetime:
        if value.tzinfo is None:
            raise ValueError("datetime values must be timezone-aware")
        return value.astimezone(timezone.utc)
