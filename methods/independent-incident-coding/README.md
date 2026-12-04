# Independent incident coding: a public method sample

A minimal procedure for separating source observations, interpretations and unresolved questions. The files here are newly written, and the only case is fictional. No incident corpus, archived source copies, unpublished findings, or papers are included.

## Procedure

1. **Prepare one evidence packet.** Assign a stable case ID and freeze the questions, source IDs and scope. Separate claims about what happened, what consequence was observed, and what caused it.
2. **Collect two independent codings.** Both reviewers see the same packet and rubric, but neither sees the other's ratings. Save both original submissions before comparing them. For each question choose `supported`, `contradicted`, or `unresolved`, record a reason, and cite the relevant source IDs. Missing evidence is not evidence of absence.
3. **Compare the same questions.** Report disagreements. Preserve source differences and rationales even when assessment labels match. Agreement does not certify a fact.
4. **Adjudicate without overwriting.** A separate reviewer addresses disagreements in a new record. Leave insufficiently evidenced claims unresolved. Do not silently convert unresolved or pending cases into supported observations, or use absence of reports to estimate frequency.

## Try it

```sh
python3 compare.py synthetic-case.json
python3 -m unittest -v test_compare.py
```

Python 3.11+, standard library only. The synthetic example records a stock-count mismatch, but one reviewer infers a changed order from a conditional note. The adjudicator leaves the consequence unresolved because no order receipt was supplied. The CLI preserves the original codings, reports the disagreement, and prints a SHA-256 fingerprint of its input. It checks structure and references, **not** reviewer identity, actual blinding, evidence quality or causation. See [License](LICENSE).
