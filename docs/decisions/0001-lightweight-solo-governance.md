# ADR-0001 — Lightweight Solo Developer Governance

Date: 2026-12-09
Status: model requested by owner; exact amendment and enforcement pending owner acceptance.
Baseline: 4bd67533db6b1480e42593f4974b935fc4df5a6c, PR #1.

## Context and decision
A single human develops SEAF with AI assistance. Previous proposed routine review assumed multiple human participants. AI-assisted review from the PR author's account is not independent human approval. Use L0/L1/L2, one concise acceptance record, manual owner merge and advisory AI review. Maintain separated credentials, trusted verifier/evidence and actual required reviews. Independence from a candidate does not necessarily require another employee for ordinary PRs; it does require independently controlled authority and evidence. L2 remains blocked if those cannot be established.

## Alternatives
- Multi-person review on every PR: overhead for solo work; retain where actual rules require it.
- CI-only automatic merge: rejected; candidate-controlled CI cannot grant authority.
- Solo owner with independent trusted gate: chosen proposal.

## Impact and activation
Constitution v2.0.0 proposes a breaking change to routine review process, not seven Core Principles. FR/SC, all task completion flags, CI checks and runtime restrictions unchanged. Owner reviews exact amendment and verifies actual Ruleset, credential separation and evidence. Do not weaken existing rules or fabricate approval. SEC-01/02 remain open until real remediation; T005 then T001/T002 before Foundation. Revert through owner-reviewed PR if needed; never weaken runtime controls for rollback.
