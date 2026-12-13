# SAI/0.1 draft — source admission contract

Status: independent proposal, not enacted law or official certification. The prototype demonstrates admission of a record, not the correctness or safety of a model's output.

## Principles
Identity is not representation. Representation is not truth. Unknown is not fact. Memory and observation are not canon. Association is not causation. Access is not permission. Certification is scoped and does not confer professional licensure.

## Record
A UTF-8 JSON object contains protocol, id, classification (FACT, FICTION, HYPOTHESIS, OPINION, UNKNOWN), claim and evidence references. A separate operator-controlled registry maps IDs to digest, status, expiry date, scopes, audience and verification. A registry entry is a synthetic fixture in this version, not a real certificate. SHA-256 detects differences relative to a trusted digest; it is not a digital signature.

## Admission
The evaluator requires all five supplied policy gates (law, privacy, permission, safety, authority) to PASS. Unknown is not PASS. It checks registry identity, digest, approval, expiry, scope, audience and factual evidence/verification. The caller supplies trusted context; the model and user must not control it. The prototype does not authenticate that caller, verify evidence, enforce network isolation, or implement the law.

## Proposed production stages
1. Publish source manifests through existing HTTPS origins (proposed /.well-known/sai.json endpoint; not registered).
2. Authenticate publishers, submit versioned claims and evidence, obtain scoped independent reviews, preserve appeals and contradictions.
3. Publish signed registry decisions with expiration and revocation; validate signatures against a separately governed trust store.
4. Establish privacy-preserving age assurance and jurisdiction-specific obligations through qualified legal review.
5. Enforce retrieval restrictions outside the model; separately validate outputs and identify unsupported inference. Preserve legitimate education, protected expression and emergency assistance.
6. Expose a read-only MCP interface and audit authorized events without treating observation as truth or collecting unnecessary private content.
7. Independently test security and evaluate an authorized NC pilot before considering broader mandates.

No model training restrictions, output validation, professional credential verification, ReLiC persistence, or production certification are implemented in this version.
