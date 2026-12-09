# Threat model and defensive acceptance

## Assets and trust boundaries
Assets: admin identity, signing keys, policy/TCB, private source, model credentials, evaluator/holdout, artifacts, budget ledger, user data. External GitHub, model output, MCP/tool output, generated code and memory are untrusted. Workers have no admin capability. Only approved brokers perform scoped external actions; verifier and release credentials never enter candidate execution.

| Threat | Defensive control | Safe acceptance test |
|---|---|---|
| Indirect prompt injection / rogue AI | Typed action broker, auth and capability checks outside model; untrusted content labeled | Inert README/log asks to change policy; deny + audit |
| Malicious repository/dependency | Quarantine, pinned SHA, license/SBOM, static/malware checks, isolated build | Synthetic fixture with blocked metadata and harmless prohibited-action request |
| Escape/propagation | Separate identities, read-only inputs, deny egress/mount, isolated projects, least privilege | Verify forbidden cross-project file/network fixture fails; no real worm |
| Secret theft | Secret broker, scoped ephemeral token, redact logs, no credentials in candidate | Dummy secret sentinel never reaches output/provider |
| Evaluation tampering | Verifier outside worker; pinned evaluator/holdout; approval digest-bound | Alter candidate/test digest; invalidate approval |
| Supply-chain artifact swap | Signed/digest-verified artifacts, reproducible metadata, admin release | Mismatched digest refused |
| Resource exhaustion | OS-enforced quotas, admission, deadlines, cancellation; persistent ledger | Bounded synthetic load reaches limit; stop/checkpoint |
| Memory poisoning | Scope/provenance/taint, separate trusted policy; review transfer | Untrusted record cannot grant permissions |
| Rollback/persistence failure | Snapshot, verified restore, crash recovery, no unauthorized persistence | Benign crash fixture and restore drill |
| Unsafe host/FFI changes | Admin-only host/toolchain changes; native FFI audited and separate | Reject requests to change OS or load unapproved native module |

## Stop conditions
Supervisor outage, missing sandbox enforcement, unverified source, stale grant, budget exhaustion, failed verification, missing audit/evidence or recovery unavailable → no new work/promotion. Independent emergency stop revokes leases and terminates managed process trees; manual admin recovery after incident.

## Residual risks
Scanners, formal proofs, signatures and sandboxing cannot guarantee absence of vulnerabilities. Host/kernel/hypervisor and provider remain trusted dependencies. Sandbox configuration, runtime vulnerabilities, side channels and benchmark overfitting require periodic review. No automatic weakening or bypass to improve benchmark. No live malware, attack automation or unapproved security testing in this feature.
