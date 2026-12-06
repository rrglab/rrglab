from __future__ import annotations

import base64
import hashlib
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Iterable

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey


ZERO_HASH = "0" * 64


def _canonical_json(value: dict[str, Any]) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii").rstrip("=")


def _unb64(value: str) -> bytes:
    return base64.urlsafe_b64decode(value + "=" * (-len(value) % 4))


@dataclass(frozen=True)
class SigningKey:
    key_id: str
    public_key_b64: str
    role: str = "operational"

    def public_key(self) -> Ed25519PublicKey:
        return Ed25519PublicKey.from_public_bytes(_unb64(self.public_key_b64))


@dataclass(frozen=True)
class StateSignature:
    key_id: str
    signature_b64: str


@dataclass(frozen=True)
class QuorumClause:
    role: str
    minimum: int

    def validate(self) -> None:
        if not self.role.strip():
            raise ValueError("quorum role is required")
        if self.minimum < 1:
            raise ValueError("quorum minimum must be positive")


@dataclass(frozen=True)
class TransitionPolicy:
    mutation_kind: str
    clauses: tuple[QuorumClause, ...]
    minimum_total: int = 1

    def validate(self) -> None:
        if not self.mutation_kind.strip():
            raise ValueError("mutation_kind is required")
        if self.minimum_total < 1:
            raise ValueError("minimum_total must be positive")
        if not self.clauses:
            raise ValueError("at least one quorum clause is required")
        seen: set[str] = set()
        for clause in self.clauses:
            clause.validate()
            if clause.role in seen:
                raise ValueError("duplicate quorum role")
            seen.add(clause.role)


@dataclass(frozen=True)
class CoreState:
    core_id: str
    handle: str
    entity_kind: str
    sequence: int
    previous_state_hash: str
    active_keys: tuple[SigningKey, ...]
    signature_threshold: int
    trust_policies: tuple[TransitionPolicy, ...]
    mutation_kind: str
    continuity_ref: str
    bindings: tuple[dict[str, str], ...]
    relationships: tuple[dict[str, str], ...]
    issued_at: str
    signatures: tuple[StateSignature, ...]

    def unsigned_payload(self) -> dict[str, Any]:
        return {
            "core_id": self.core_id,
            "handle": self.handle,
            "entity_kind": self.entity_kind,
            "sequence": self.sequence,
            "previous_state_hash": self.previous_state_hash,
            "active_keys": [
                {"key_id": key.key_id, "public_key_b64": key.public_key_b64, "role": key.role}
                for key in self.active_keys
            ],
            "signature_threshold": self.signature_threshold,
            "trust_policies": [
                {
                    "mutation_kind": policy.mutation_kind,
                    "minimum_total": policy.minimum_total,
                    "clauses": [
                        {"role": clause.role, "minimum": clause.minimum}
                        for clause in policy.clauses
                    ],
                }
                for policy in self.trust_policies
            ],
            "mutation_kind": self.mutation_kind,
            "continuity_ref": self.continuity_ref,
            "bindings": list(self.bindings),
            "relationships": list(self.relationships),
            "issued_at": self.issued_at,
        }

    @property
    def state_hash(self) -> str:
        signed = {
            **self.unsigned_payload(),
            "signatures": [
                {"key_id": sig.key_id, "signature_b64": sig.signature_b64}
                for sig in self.signatures
            ],
        }
        return _sha256(_canonical_json(signed))


@dataclass(frozen=True)
class VerificationResult:
    valid: bool
    reason: str


def generate_signing_key(key_id: str, *, role: str = "operational") -> tuple[Ed25519PrivateKey, SigningKey]:
    if not key_id.strip():
        raise ValueError("key_id is required")
    if not role.strip():
        raise ValueError("key role is required")
    private = Ed25519PrivateKey.generate()
    public = private.public_key().public_bytes_raw()
    return private, SigningKey(key_id=key_id, public_key_b64=_b64(public), role=role)


def sign_state(
    *,
    signers: Iterable[tuple[str, Ed25519PrivateKey]],
    core_id: str,
    handle: str,
    entity_kind: str,
    sequence: int,
    previous_state_hash: str,
    active_keys: Iterable[SigningKey],
    signature_threshold: int,
    continuity_ref: str,
    trust_policies: Iterable[TransitionPolicy] = (),
    mutation_kind: str = "state_update",
    bindings: Iterable[dict[str, str]] = (),
    relationships: Iterable[dict[str, str]] = (),
    issued_at: datetime | None = None,
) -> CoreState:
    keys = tuple(active_keys)
    policies = tuple(trust_policies)
    signer_items = tuple(signers)
    if sequence < 0:
        raise ValueError("sequence must be non-negative")
    if sequence == 0 and previous_state_hash != ZERO_HASH:
        raise ValueError("genesis state must use ZERO_HASH")
    if sequence > 0 and previous_state_hash == ZERO_HASH:
        raise ValueError("non-genesis state requires previous state hash")
    if not keys:
        raise ValueError("at least one active key is required")
    if len({key.key_id for key in keys}) != len(keys):
        raise ValueError("active key ids must be unique")
    if signature_threshold < 1 or signature_threshold > len(keys):
        raise ValueError("signature_threshold must be within active key count")
    if not mutation_kind.strip():
        raise ValueError("mutation_kind is required")
    if not handle.startswith("@") or len(handle) == 1:
        raise ValueError("handle must be a non-empty @address")
    if not core_id.strip() or not continuity_ref.strip() or not entity_kind.strip():
        raise ValueError("core_id, continuity_ref and entity_kind are required")
    if len({key_id for key_id, _ in signer_items}) != len(signer_items):
        raise ValueError("duplicate signer key ids are not allowed")
    policy_kinds: set[str] = set()
    roles = {key.role for key in keys}
    for policy in policies:
        policy.validate()
        if policy.mutation_kind in policy_kinds:
            raise ValueError("duplicate transition policy")
        policy_kinds.add(policy.mutation_kind)
        for clause in policy.clauses:
            if clause.role not in roles:
                raise ValueError(f"policy references unavailable key role: {clause.role}")

    timestamp = (issued_at or datetime.now(timezone.utc)).astimezone(timezone.utc).isoformat()
    unsigned = {
        "core_id": core_id,
        "handle": handle,
        "entity_kind": entity_kind,
        "sequence": sequence,
        "previous_state_hash": previous_state_hash,
        "active_keys": [
            {"key_id": key.key_id, "public_key_b64": key.public_key_b64, "role": key.role}
            for key in keys
        ],
        "signature_threshold": signature_threshold,
        "trust_policies": [
            {
                "mutation_kind": policy.mutation_kind,
                "minimum_total": policy.minimum_total,
                "clauses": [
                    {"role": clause.role, "minimum": clause.minimum}
                    for clause in policy.clauses
                ],
            }
            for policy in policies
        ],
        "mutation_kind": mutation_kind,
        "continuity_ref": continuity_ref,
        "bindings": list(bindings),
        "relationships": list(relationships),
        "issued_at": timestamp,
    }
    payload = _canonical_json(unsigned)
    signatures = tuple(
        StateSignature(key_id=key_id, signature_b64=_b64(private.sign(payload)))
        for key_id, private in signer_items
    )
    return CoreState(
        core_id=core_id,
        handle=handle,
        entity_kind=entity_kind,
        sequence=sequence,
        previous_state_hash=previous_state_hash,
        active_keys=keys,
        signature_threshold=signature_threshold,
        trust_policies=policies,
        mutation_kind=mutation_kind,
        continuity_ref=continuity_ref,
        bindings=tuple(unsigned["bindings"]),
        relationships=tuple(unsigned["relationships"]),
        issued_at=timestamp,
        signatures=signatures,
    )


def _policy_for(previous: CoreState, mutation_kind: str) -> TransitionPolicy | None:
    return next(
        (policy for policy in previous.trust_policies if policy.mutation_kind == mutation_kind),
        None,
    )


def _quorum_satisfied(
    *,
    valid_signers: set[str],
    trusted_keys: dict[str, SigningKey],
    required: int,
    policy: TransitionPolicy | None,
) -> VerificationResult:
    if policy is None:
        if len(valid_signers) < required:
            return VerificationResult(False, "signature quorum not met")
        return VerificationResult(True, "verified")

    if len(valid_signers) < policy.minimum_total:
        return VerificationResult(False, "transition minimum total quorum not met")
    by_role: dict[str, int] = {}
    for key_id in valid_signers:
        role = trusted_keys[key_id].role
        by_role[role] = by_role.get(role, 0) + 1
    for clause in policy.clauses:
        if by_role.get(clause.role, 0) < clause.minimum:
            return VerificationResult(False, f"transition quorum not met for role: {clause.role}")
    return VerificationResult(True, "verified")


def verify_state(state: CoreState, previous: CoreState | None = None) -> VerificationResult:
    if previous is None:
        if state.sequence != 0 or state.previous_state_hash != ZERO_HASH:
            return VerificationResult(False, "invalid genesis linkage")
        trusted_keys = {key.key_id: key for key in state.active_keys}
        required = state.signature_threshold
        policy = None
    else:
        if state.core_id != previous.core_id:
            return VerificationResult(False, "core id changed")
        if state.handle != previous.handle:
            return VerificationResult(False, "handle changed without alias transition")
        if state.entity_kind != previous.entity_kind:
            return VerificationResult(False, "entity kind changed")
        if state.sequence != previous.sequence + 1:
            return VerificationResult(False, "sequence is not monotonic")
        if state.previous_state_hash != previous.state_hash:
            return VerificationResult(False, "previous state hash mismatch")
        trusted_keys = {key.key_id: key for key in previous.active_keys}
        required = previous.signature_threshold
        policy = _policy_for(previous, state.mutation_kind)

    payload = _canonical_json(state.unsigned_payload())
    valid_signers: set[str] = set()
    for signature in state.signatures:
        if signature.key_id in valid_signers:
            continue
        key = trusted_keys.get(signature.key_id)
        if key is None:
            continue
        try:
            key.public_key().verify(_unb64(signature.signature_b64), payload)
        except (InvalidSignature, ValueError):
            continue
        valid_signers.add(signature.key_id)

    return _quorum_satisfied(
        valid_signers=valid_signers,
        trusted_keys=trusted_keys,
        required=required,
        policy=policy,
    )


def verify_chain(states: Iterable[CoreState]) -> VerificationResult:
    items = tuple(states)
    if not items:
        return VerificationResult(False, "empty chain")
    previous: CoreState | None = None
    seen_hashes: set[str] = set()
    for state in items:
        if state.state_hash in seen_hashes:
            return VerificationResult(False, "replay detected")
        result = verify_state(state, previous)
        if not result.valid:
            return result
        seen_hashes.add(state.state_hash)
        previous = state
    return VerificationResult(True, "verified")


def append_state(current_chain: tuple[CoreState, ...], candidate: CoreState) -> tuple[CoreState, ...]:
    if not current_chain:
        result = verify_state(candidate, None)
    else:
        current = current_chain[-1]
        if candidate.sequence <= current.sequence:
            raise ValueError("rollback or replay rejected")
        result = verify_state(candidate, current)
    if not result.valid:
        raise ValueError(result.reason)
    return current_chain + (candidate,)
