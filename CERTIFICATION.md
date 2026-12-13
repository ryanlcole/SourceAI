# SAI/0.2 — certification lifecycle demonstrator

Status: independent proposal. No state authorization, live credentials or real source certification.

A trusted operator constructs the in-memory Registry with synthetic publisher and reviewer identities, active flags, affiliations and reviewer scopes. A publisher submits a versioned claim with its requested scope, audience and expiry. The record is copied and hashed. The submission remains PENDING until two distinct reviewers from separate organizations (neither affiliated with the publisher) approve it in their designated scope. A single rejection closes the pending submission. Each review requires a reason. Factual submissions require evidence references; the presence of references does not establish their truth.

Approved revisions pass through the existing SAI/0.1 admission gate. A replacement approval supersedes prior approved revisions; revocation and appeal block admission. Appeals are recorded but adjudication is not implemented. No rollback to an older approved revision after a newer certification is revoked. History is append-only through the public class methods during the process lifetime; this is not durable or tamper-evident storage and is not ReLiC persistence.

The caller must authenticate actors and supply trusted scope, date, age and legal/policy decisions. No credential checks, conflict-of-interest investigation, actual evidence review, database, external API, signatures, concurrency protection or independent security boundary exists. Direct Python object access can bypass the simulation. No production use.

Run: python -m unittest discover -s tests -v

Next: durable versioned storage, independent appeal adjudication, signed credentials, revocation distribution, and a read-only service boundary. The two-reviewer rule is a proposed prototype policy, not legislation.
