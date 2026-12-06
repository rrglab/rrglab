from __future__ import annotations

from dataclasses import dataclass, field
from typing import Mapping

from .core import Actor, ActorKind, IdentityLayer
from .namespace import canonicalize_address


@dataclass(frozen=True)
class ChannelBinding:
    channel: str
    endpoint: str
    metadata: Mapping[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class AddressRecord:
    address: str
    actor_id: str
    kind: ActorKind
    continuity_ref: str
    channels: tuple[ChannelBinding, ...]


class JustYouAddressSpace:
    """Universal stable address space above replaceable infrastructure.

    The @address and canonical actor identity are stable. DNS, email, phone,
    usernames, accounts, payments, wallets, APIs, devices, networks and physical
    endpoints are replaceable channel bindings beneath that identity.
    Addressability never implies authority.
    """

    def __init__(self, identities: IdentityLayer) -> None:
        self._identities = identities
        self._address_to_actor: dict[str, str] = {}
        self._continuity: dict[str, str] = {}
        self._channels: dict[str, dict[str, ChannelBinding]] = {}

    def claim(self, address: str, actor_id: str, continuity_ref: str) -> AddressRecord:
        address = self._normalize(address)
        actor = self._identities.get_actor(actor_id)
        if not continuity_ref.strip():
            raise ValueError("continuity_ref is required")
        existing = self._address_to_actor.get(address)
        if existing is not None and existing != actor_id:
            raise ValueError(f"address already claimed: {address}")
        self._address_to_actor[address] = actor_id
        self._continuity[actor_id] = continuity_ref
        self._channels.setdefault(actor_id, {})
        return self.resolve(address)

    def bind_channel(
        self,
        address: str,
        channel: str,
        endpoint: str,
        *,
        metadata: Mapping[str, str] | None = None,
    ) -> AddressRecord:
        record = self.resolve(address)
        if not channel.strip():
            raise ValueError("channel is required")
        if not endpoint.strip():
            raise ValueError("endpoint is required")
        self._channels[record.actor_id][channel] = ChannelBinding(
            channel=channel,
            endpoint=endpoint,
            metadata=dict(metadata or {}),
        )
        return self.resolve(address)

    def unbind_channel(self, address: str, channel: str) -> AddressRecord:
        record = self.resolve(address)
        self._channels[record.actor_id].pop(channel, None)
        return self.resolve(address)

    def resolve(self, address: str) -> AddressRecord:
        address = self._normalize(address)
        try:
            actor_id = self._address_to_actor[address]
        except KeyError as exc:
            raise KeyError(f"unknown JustYou address: {address}") from exc
        actor: Actor = self._identities.get_actor(actor_id)
        continuity_ref = self._continuity.get(actor_id)
        if not continuity_ref:
            raise ValueError(f"missing continuity for actor: {actor_id}")
        return AddressRecord(
            address=address,
            actor_id=actor.actor_id,
            kind=actor.kind,
            continuity_ref=continuity_ref,
            channels=tuple(self._channels.get(actor_id, {}).values()),
        )

    def resolve_channel(self, channel: str, endpoint: str) -> AddressRecord:
        if not channel.strip() or not endpoint.strip():
            raise KeyError("unmapped channel")
        matches: list[str] = []
        for address, actor_id in self._address_to_actor.items():
            binding = self._channels.get(actor_id, {}).get(channel)
            if binding is not None and binding.endpoint == endpoint:
                matches.append(address)
        if len(matches) != 1:
            raise KeyError(f"unmapped channel: {channel}:{endpoint}")
        return self.resolve(matches[0])

    @staticmethod
    def _normalize(address: str) -> str:
        return canonicalize_address(address, require_prefix=True)


JUSTYOU_ADDRESS_INVARIANTS = (
    "one stable @address resolves to one canonical actor core",
    "security handles are canonical ASCII to reject Unicode homoglyph spoofing",
    "the same protocol applies to humans, organizations, AI, machines, services and objects",
    "channels and providers are replaceable commodity bindings beneath the core",
    "changing a channel must not change canonical actor identity or continuity",
    "addressability is not authority",
    "NO_DIRECT_AGENT_PATH: agent-to-agent communication requires service mediation",
    "unknown addresses and unmapped channels fail closed",
)
