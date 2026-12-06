from dataclasses import replace

from identity_layer.immutable import (
    ZERO_HASH,
    QuorumClause,
    TransitionPolicy,
    append_state,
    generate_signing_key,
    sign_state,
    verify_chain,
    verify_state,
)


def _genesis():
    p1, k1 = generate_signing_key("root-1")
    p2, k2 = generate_signing_key("root-2")
    state = sign_state(
        signers=(("root-1", p1), ("root-2", p2)),
        core_id="jy:kite:001",
        handle="@kite",
        entity_kind="organization",
        sequence=0,
        previous_state_hash=ZERO_HASH,
        active_keys=(k1, k2),
        signature_threshold=2,
        continuity_ref="continuity:kite:v1",
        bindings=({"channel": "web", "endpoint": "kite.example"},),
    )
    return p1, k1, p2, k2, state


def test_signed_chain_accepts_valid_transition():
    p1, k1, p2, k2, genesis = _genesis()
    next_state = sign_state(
        signers=(("root-1", p1), ("root-2", p2)),
        core_id=genesis.core_id,
        handle=genesis.handle,
        entity_kind=genesis.entity_kind,
        sequence=1,
        previous_state_hash=genesis.state_hash,
        active_keys=(k1, k2),
        signature_threshold=2,
        continuity_ref="continuity:kite:v2",
        bindings=({"channel": "payment", "endpoint": "merchant-us"},),
    )
    assert verify_chain((genesis, next_state)).valid


def test_spoofed_content_invalidates_signature_quorum():
    *_, genesis = _genesis()
    spoofed = replace(genesis, handle="@kitе")  # final e is Cyrillic
    result = verify_state(spoofed)
    assert not result.valid
    assert result.reason == "signature quorum not met"


def test_one_stolen_active_key_cannot_take_over_core():
    p1, _, _, _, genesis = _genesis()
    attacker_private, attacker_public = generate_signing_key("attacker")
    candidate = sign_state(
        signers=(("root-1", p1), ("attacker", attacker_private)),
        core_id=genesis.core_id,
        handle=genesis.handle,
        entity_kind=genesis.entity_kind,
        sequence=1,
        previous_state_hash=genesis.state_hash,
        active_keys=(attacker_public,),
        signature_threshold=1,
        continuity_ref="continuity:hijacked",
    )
    result = verify_state(candidate, genesis)
    assert not result.valid
    assert result.reason == "signature quorum not met"


def test_replay_and_rollback_are_rejected():
    p1, k1, p2, k2, genesis = _genesis()
    state_1 = sign_state(
        signers=(("root-1", p1), ("root-2", p2)),
        core_id=genesis.core_id,
        handle=genesis.handle,
        entity_kind=genesis.entity_kind,
        sequence=1,
        previous_state_hash=genesis.state_hash,
        active_keys=(k1, k2),
        signature_threshold=2,
        continuity_ref="continuity:kite:v2",
    )
    chain = append_state((genesis,), state_1)
    try:
        append_state(chain, state_1)
    except ValueError as exc:
        assert "rollback or replay rejected" in str(exc)
    else:
        raise AssertionError("replay must fail closed")


def test_key_rotation_requires_old_quorum_then_new_quorum_is_authoritative():
    p1, _, p2, _, genesis = _genesis()
    np1, nk1 = generate_signing_key("root-3")
    np2, nk2 = generate_signing_key("root-4")
    rotated = sign_state(
        signers=(("root-1", p1), ("root-2", p2)),
        core_id=genesis.core_id,
        handle=genesis.handle,
        entity_kind=genesis.entity_kind,
        sequence=1,
        previous_state_hash=genesis.state_hash,
        active_keys=(nk1, nk2),
        signature_threshold=2,
        continuity_ref="continuity:kite:v2",
    )
    assert verify_state(rotated, genesis).valid

    next_state = sign_state(
        signers=(("root-3", np1), ("root-4", np2)),
        core_id=genesis.core_id,
        handle=genesis.handle,
        entity_kind=genesis.entity_kind,
        sequence=2,
        previous_state_hash=rotated.state_hash,
        active_keys=(nk1, nk2),
        signature_threshold=2,
        continuity_ref="continuity:kite:v3",
    )
    assert verify_chain((genesis, rotated, next_state)).valid


def test_valid_keys_cannot_rewrite_history_without_hash_linkage():
    p1, k1, p2, k2, genesis = _genesis()
    forged_history = sign_state(
        signers=(("root-1", p1), ("root-2", p2)),
        core_id=genesis.core_id,
        handle=genesis.handle,
        entity_kind=genesis.entity_kind,
        sequence=1,
        previous_state_hash="f" * 64,
        active_keys=(k1, k2),
        signature_threshold=2,
        continuity_ref="continuity:rewritten",
    )
    result = verify_state(forged_history, genesis)
    assert not result.valid
    assert result.reason == "previous state hash mismatch"


def test_sensitive_rotation_can_require_role_specific_quorum():
    r1p, r1 = generate_signing_key("root-1", role="root")
    r2p, r2 = generate_signing_key("root-2", role="root")
    g1p, g1 = generate_signing_key("guardian-1", role="guardian")
    o1p, o1 = generate_signing_key("ops-1", role="operational")
    policy = TransitionPolicy(
        mutation_kind="root_rotation",
        clauses=(
            QuorumClause("root", 2),
            QuorumClause("guardian", 1),
        ),
        minimum_total=3,
    )
    genesis = sign_state(
        signers=(("root-1", r1p), ("root-2", r2p)),
        core_id="jy:kite:secure",
        handle="@kite",
        entity_kind="organization",
        sequence=0,
        previous_state_hash=ZERO_HASH,
        active_keys=(r1, r2, g1, o1),
        signature_threshold=2,
        trust_policies=(policy,),
        continuity_ref="continuity:kite:v1",
    )

    stolen_root_attempt = sign_state(
        signers=(("root-1", r1p), ("ops-1", o1p)),
        core_id=genesis.core_id,
        handle=genesis.handle,
        entity_kind=genesis.entity_kind,
        sequence=1,
        previous_state_hash=genesis.state_hash,
        active_keys=(r1, r2, g1, o1),
        signature_threshold=2,
        trust_policies=(policy,),
        mutation_kind="root_rotation",
        continuity_ref="continuity:kite:v2",
    )
    denied = verify_state(stolen_root_attempt, genesis)
    assert not denied.valid
    assert denied.reason == "transition minimum total quorum not met"

    approved_rotation = sign_state(
        signers=(("root-1", r1p), ("root-2", r2p), ("guardian-1", g1p)),
        core_id=genesis.core_id,
        handle=genesis.handle,
        entity_kind=genesis.entity_kind,
        sequence=1,
        previous_state_hash=genesis.state_hash,
        active_keys=(r1, r2, g1, o1),
        signature_threshold=2,
        trust_policies=(policy,),
        mutation_kind="root_rotation",
        continuity_ref="continuity:kite:v2",
    )
    assert verify_state(approved_rotation, genesis).valid


def test_ten_of_fifteen_policy_can_be_verified_locally_from_one_state():
    private_keys = []
    public_keys = []
    for index in range(15):
        private, public = generate_signing_key(f"k-{index}", role="governance")
        private_keys.append(private)
        public_keys.append(public)

    policy = TransitionPolicy(
        mutation_kind="corporate_transfer",
        clauses=(QuorumClause("governance", 10),),
        minimum_total=10,
    )
    genesis = sign_state(
        signers=tuple((f"k-{i}", private_keys[i]) for i in range(10)),
        core_id="jy:corp:001",
        handle="@corp",
        entity_kind="organization",
        sequence=0,
        previous_state_hash=ZERO_HASH,
        active_keys=tuple(public_keys),
        signature_threshold=10,
        trust_policies=(policy,),
        continuity_ref="continuity:corp:v1",
    )

    candidate = sign_state(
        signers=tuple((f"k-{i}", private_keys[i]) for i in range(10)),
        core_id=genesis.core_id,
        handle=genesis.handle,
        entity_kind=genesis.entity_kind,
        sequence=1,
        previous_state_hash=genesis.state_hash,
        active_keys=tuple(public_keys),
        signature_threshold=10,
        trust_policies=(policy,),
        mutation_kind="corporate_transfer",
        continuity_ref="continuity:corp:v2",
    )
    assert verify_state(candidate, genesis).valid
