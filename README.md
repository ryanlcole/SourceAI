# SourceAI
NC Pilot For Mandated AI Sourcing Prototype

# Source AI (SAI/0.2)
Independent North Carolina-oriented research prototype. Not government approved, not legal advice, not a production safety system. `.sai` is a proposed namespace, not an assertion of DNS delegation.

SAI distinguishes factual claims, fiction, hypotheses, opinions and unknowns. A label is not evidence; a hash is not a signature or proof of truth. ReLiC principles inform the design; this repository does not claim a live ReLiC integration or canon amendment.

## Run
Python 3.10+; standard library only.

    python -m unittest discover -s tests -v
    python sai.py

The example registry is synthetic and does not certify any real publisher. A trusted operator must load the registry independently of users and models. The demo checks record integrity, status, evidence presence, audience, scope and externally supplied policy decisions. It does not independently determine law, verify identity/age, establish truth, or inspect arbitrary generated text. Never use this as the sole safeguard for a live model.

## Next milestones
Signed credentials and revocation, trusted age assurance, jurisdiction-specific legal review, reviewer appeals, publisher tools, provenance records, adversarial testing, and a read-only MCP interface. Pilot in authorized environments before evaluating broader mandates.

## Proposed policy
Public source certification is scoped, challengeable, versioned, and independent of viewpoint. Preserve legitimate political/religious education and emergency safety resources. No automatic liability from a model response. All applicable legal requirements must be considered, including exceptions, preemption, and constitutional rights. No private communication or recipient details are included.

## 0.2 publisher and certification lifecycle
See [CERTIFICATION.md](CERTIFICATION.md). The in-memory registry requires two independent scope-qualified reviewers, records revisions and reviews, blocks pending/revoked/appealed records, and retains prior versions. It is an operator-only demonstration with synthetic identities; no real credentials or durable audit storage. The 0.1 record format is retained for compatibility. Local test suite: 27 tests.
