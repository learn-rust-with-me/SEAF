# Implementation Plan: Governed Evolution Platform

**Branch**: `001-governed-evolution-platform` | **Date**: 2026-12-09 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from /specs/001-governed-evolution-platform/spec.md
**Status**: Draft; Bootstrap CI PASS trên source efe72ea (run 48244643313); chưa chạy Spec Kit CLI/analyze, chưa nghiệm thu quản trị hoặc runtime.

## Summary
Rust control plane + Supervisor độc lập + worker cách ly + verifier riêng. Ba đối tượng tiến hóa dùng chung job lifecycle, GitHub assimilation là pipeline nguồn có kiểm chứng. MVP bắt đầu bằng fixture/mocked provider, sau đó mới mở quyền repo và model theo approval. Mọi promotion được quản trị chấp thuận.

## Technical Context
- **Language/Version**: Rust 1.99.0, edition 2024 (pinned and verified in Bootstrap CI); Python/C++ qua IPC/WASM khi được duyệt.
- **Primary Dependencies**: Tokio, serde, tracing, SQLite (driver chọn sau audit); Wasmtime/WIT cho plugin; Linux cgroups v2/systemd và microVM hoặc sandbox backend có policy. Không tự tải/cài dependency theo đề xuất AI.
- **Storage**: SQLite transactional ledger/registry; content-addressed artifact store, log và verification evidence nằm ngoài quyền ghi worker; secret broker riêng.
- **Testing**: cargo fmt/check/clippy/test --locked sau khi lockfile thật được tạo; property tests, safe adversarial fixtures, audit/deny/Gitleaks, benchmark Criterion; Lean 4/Kani theo thuộc tính có spec.
- **Target Platform**: Linux CPU-only MVP; Windows/macOS qua adapter, không tuyên bố parity. KVM backend chỉ khi host hỗ trợ và admin cấp.
- **Project Type**: Rust workspace, CLI/control service, isolated worker; Iced desktop sau.
- **Performance Goals**: p50/p95 latency, throughput, peak RSS, CPU time, energy nếu đo được; same-host/same-budget benchmark; mục tiêu cụ thể theo project baseline.
- **Constraints**: 2 CPU logic, 4 GiB RAM, 20 GiB disk, 30 phút/job, 4 CPU-core-hours/day, 1 worker mặc định đề xuất. Supervisor enforce kể cả child process. API limit mặc định 0 đến khi cấp.
- **Scale/Scope**: 1 fixture project và 1 worker MVP, nhiều project/nguồn tuần tự sau. Không cần cluster hoặc GPU.

## Constitution Check
| Gate | Pre-research | Post-design |
|---|---|---|
| Human authority / TCB separation | PASS về thiết kế | PASS thiết kế; triển khai chưa kiểm chứng |
| Zero trust / quarantine / no secrets | PASS thiết kế | PASS thiết kế; cần US1 test |
| Resource limits / no host bypass | PASS thiết kế | PASS thiết kế; cần US2 test |
| Independent evaluation / rollback | PASS thiết kế | PASS thiết kế; cần US3 test |
| Provenance / license / spec-first | PASS thiết kế | PASS thiết kế; cần US4 test |
| Autonomous permissions | DENIED by default | Chưa bật; cần admin phê duyệt |
Mọi PASS ở đây là review tài liệu, không phải kết quả chạy code. Không có ngoại lệ constitution được yêu cầu.

## Project Structure
### Documentation
- spec.md, plan.md, research.md, data-model.md, quickstart.md, contracts/control-plane.md, threat-model.md, tasks.md, checklists/requirements.md.
### Source Code (repository root; dự kiến)
```text
Cargo.toml
rust-toolchain.toml
crates/
  seaf-contracts/src/lib.rs
  seaf-supervisor/src/{main,policy,budget,stop}.rs
  seaf-runtime/src/{lib,linux,hardware,wasm,process}.rs
  seaf-store/src/lib.rs
  seaf-orchestrator/src/{lib,application,assimilation,ai,self_evolution,search}.rs
  seaf-worker/src/main.rs
  seaf-verifier/src/main.rs
  seaf-cli/src/main.rs
interfaces/capability.wit
migrations/0001_init.sql
tests/{contract,security,integration,fixtures}/
benchmarks/
policies/
proofs/
docs/
.github/workflows/ci.yml
```
**Structure Decision**: bắt đầu 8 crate vì ranh giới tiến trình và trách nhiệm; không tạo hàng chục crate trước khi cần. TCB artifacts deploy riêng, account riêng, policy read-only đối với worker. Source path separation đơn thuần không đủ để cách ly.

## Phases & gates
1. Setup: workspace, toolchain, lockfile và CI đã kiểm chứng tại baseline; T005 solo governance/effective rules/credential separation, T001 host/owner acceptance, T002 pinned Specify workflow, theo thứ tự.
2. Foundation: contract typed theo [validation matrix](contracts/validation-matrix.md), persistence, threat model, Supervisor/broker/runner handshake, deny default; chỉ bắt đầu implementation khi Setup được nghiệm thu.
3. US1/US2: kiểm thử cách ly/hạn mức trên Linux test host; gate fail closed.
4. US3: project fixture → spec → candidate → independent evaluation → draft PR/approval dry-run → rollback drill.
5. US4: phân tích nguồn chỉ đọc; thử nghiệm 2 nguồn đã kiểm tra license và provenance.
6. US5: mock/provider được cấp, offline eval, memory and config versioning.
7. US6: chỉ target SEAF non-TCB trên copy, independent diff and dependency review.
8. US7: runtime WIT/IPC, hardware discovery, portable vs optimized benchmark.
9. US8: bounded search, Pareto, failure memory, convergence; không tự chỉnh policy.
10. Polish: security review, recovery drill, reproducible artifacts, docs; tách feature specs tiếp theo.

## Solo governance
Áp dụng ADR-0001 cho mọi phase. Owner kiêm developer nhưng phiên/quyền quản trị và verifier/evidence tách khỏi AI/Worker. L0/L1 dùng acceptance record ngắn; L2 yêu cầu owner-controlled review, independent evidence và rollback. Giữ CI và actual required reviews; không tự chứng nhận gate. Amendment v2.0.0 chưa có hiệu lực.

## Release strategy
CI xác minh exact commit và artifact. Verifier tin cậy ghi evidence ngoài candidate. Approval gắn digest, baseline, policy/evaluator version và expiry. Thay đổi bất kỳ đầu vào làm mất hiệu lực approval. Release broker có credential riêng, mặc định dry-run; production release do quản trị viên duyệt, rollback kiểm thử cả schema/data. Không dùng PR workflow chứa mã chưa tin cậy để ký release hoặc đọc secret.

## Complexity Tracking
Không có vi phạm constitution được chấp nhận. Linux-first và mock provider giảm complexity; OS khác/model training là follow-up feature.
