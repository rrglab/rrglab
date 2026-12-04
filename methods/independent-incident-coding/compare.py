#!/usr/bin/env python3
"""Compare two independent coding records and retain an explicit review trail."""
import argparse
import hashlib
import json
from pathlib import Path

STATES = {"supported", "contradicted", "unresolved"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def validate_finding(value, source_ids):
    require(isinstance(value, dict), "finding must be an object")
    require(value.get("assessment") in STATES, "unknown assessment")
    refs = value.get("sources")
    require(isinstance(refs, list) and all(isinstance(x, str) for x in refs), "invalid source list")
    require(len(refs) == len(set(refs)) and set(refs) <= source_ids, "unknown or duplicate source")
    require(value["assessment"] == "unresolved" or bool(refs), "decisive assessment needs a source")
    require(isinstance(value.get("reason"), str) and value["reason"].strip(), "finding needs a reason")


def review(packet):
    require(packet.get("version") == 1, "unsupported packet version")
    require(isinstance(packet.get("case_id"), str) and packet["case_id"].strip(), "missing case ID")
    questions = packet.get("questions")
    require(isinstance(questions, list) and questions and all(isinstance(k, str) and k for k in questions), "invalid questions")
    require(len(set(questions)) == len(questions), "duplicate question")
    sources = packet.get("source_registry")
    require(isinstance(sources, list) and all(isinstance(s, dict) and isinstance(s.get("id"), str) and s["id"] for s in sources), "invalid source registry")
    source_ids = {s["id"] for s in sources}
    require(len(sources) == len(source_ids), "duplicate source identifier")
    codings = packet.get("codings")
    require(isinstance(codings, list) and len(codings) == 2, "exactly two original codings required")
    actors = set()
    for entry in codings:
        require(isinstance(entry, dict), "invalid coding")
        coder = entry.get("coder")
        require(isinstance(coder, str) and coder.strip() and coder not in actors, "distinct coder identifiers required")
        actors.add(coder)
        findings = entry.get("findings")
        require(isinstance(findings, dict) and set(findings) == set(questions), "every coder must address every question")
        for finding in findings.values():
            validate_finding(finding, source_ids)
    left, right = (entry["findings"] for entry in codings)
    disagreements = [q for q in questions if left[q]["assessment"] != right[q]["assessment"]]
    adjudication = packet.get("adjudication")
    decisions = {}
    if adjudication is not None:
        require(isinstance(adjudication, dict), "invalid adjudication")
        reviewer = adjudication.get("reviewer")
        require(isinstance(reviewer, str) and reviewer.strip() and reviewer not in actors, "adjudicator must be distinct from both coders")
        decisions = adjudication.get("findings")
        require(isinstance(decisions, dict) and set(decisions) <= set(disagreements), "decisions must address a disagreement only")
        for v in decisions.values():
            validate_finding(v, source_ids)
    return {
        "case_id": packet["case_id"],
        "synthetic": packet.get("synthetic") is True,
        "disagreements": disagreements,
        "pending_review": [q for q in disagreements if q not in decisions],
        "assessments": {
            q: {
                "status": (decisions[q]["assessment"] if q in decisions else
                           "unresolved" if q in disagreements else left[q]["assessment"]),
                "route": "adjudicated" if q in decisions else "pending" if q in disagreements else "agreement",
            } for q in questions
        },
        "original_codings": codings,
        "adjudication": adjudication,
        "limitation": "Structural checks only; neither coder independence nor evidential truth is established by the validator.",
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("packet", type=Path)
    arg = ap.parse_args()
    try:
        data = arg.packet.read_bytes()
        report = review(json.loads(data))
    except (OSError, UnicodeError, TypeError, ValueError, AttributeError) as exc:
        ap.exit(2, f"Invalid packet: {exc}\n")
    report["input_sha256"] = hashlib.sha256(data).hexdigest()
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
