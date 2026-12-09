# Phase 0 Research — design decisions

**Status**: desk research / hypotheses, chưa clone/build/benchmark các dependency.

| Decision | Rationale | Alternatives / validation |
|---|---|---|
| Rust core, typed versioned interfaces | Predictable resource management, memory safety cho safe Rust | Không coi Rust là sandbox; kiểm tra unsafe/FFI và dependencies |
| Supervisor separate identity/process, verifier separate runner | Agent không có authority tự ký/đánh giá | Prompt-only policy không đủ; kiểm tra deny, revocation, kill |
| Linux cgroups v2 + approved sandbox | Enforce process-tree resource budget; account riêng | KVM microVM nếu có; WASM cho component hạn quyền; container không mặc định tương đương VM |
| SQLite + content addressed artifacts | Đơn giản cho single-worker | PostgreSQL chỉ khi có multi-host nhu cầu; test crash/recovery |
| GitHub read broker + write broker | Tách discovery và PR quyền tối thiểu | Không dùng PAT rộng trong worker; kiểm tra expiry/ref scope |
| WASM/WIT và isolated IPC | Giảm phụ thuộc ngôn ngữ | Native FFI chỉ audited, ngoài Supervisor; benchmark overhead |
| Champion/Challenger + hard gates + Pareto | So sánh công bằng trong resource envelope | Không chọn bằng weighted score nếu security/correctness fail |
| Prompt/skill/routing evolution trước training | Phù hợp CPU-only | Fine-tuning/LoRA/quantization cần spec, approval, license và hardware benchmark riêng |
| Bounded search, checkpoint, stop condition | Giảm lãng phí, không chạy vô hạn | Successive halving có thể thử sau MVP, giữ holdout riêng |

## GitHub capability research backlog
Tất cả là nguồn tham khảo từ thảo luận, chưa được duyệt nhập mã; pin SHA, license, SBOM và benchmark trước mọi tích hợp.

| Source | Hypothesis to evaluate |
|---|---|
| https://github.com/yologdev/yoyo-evolve | Vòng lặp candidate code Rust, failure history |
| https://github.com/SakanaAI/ShinkaEvolve | Evolutionary algorithm search và budget |
| https://github.com/algorithmicsuperintelligence/openevolve | Population, diversity và multi-objective evaluation |
| https://github.com/gepa-ai/gepa | Feedback-driven prompt/config optimization |
| https://github.com/stanfordnlp/dspy | Eval-driven AI pipeline |
| https://github.com/skydiscover-ai/skydiscover | Adaptive search, chỉ nghiên cứu phương pháp trong phạm vi policy |
| https://github.com/OpenHands/OpenHands | Application agent workflows |
| https://github.com/ggml-org/llama.cpp | Local inference hardware backend |
| https://github.com/bytecodealliance/wasmtime | WASM isolation; test configured capabilities |
| https://github.com/firecracker-microvm/firecracker | Linux KVM isolation; validate host prerequisites |
| https://github.com/ossf/scorecard | Supply chain signals, không bảo đảm không malware |
| https://github.com/model-checking/kani | Bounded Rust model checking |
| https://github.com/leanprover/lean4 | Proofs for specified invariants |
| https://github.com/open-mpi/hwloc | Hardware topology |
| https://github.com/github/spec-kit | Specification-driven development |

## Spec Kit reference
Đã đọc trực tiếp upstream templates (blob SHA tại thời điểm tra cứu):
- https://github.com/github/spec-kit/blob/main/templates/spec-template.md — ceb28776215a098e977650ac090c785dcbf53651
- https://github.com/github/spec-kit/blob/main/templates/plan-template.md — 36f2eab16880bac670fe43cbe7ef2b9bc8c3aa2f
- https://github.com/github/spec-kit/blob/main/templates/tasks-template.md — 7fff087cc5a3c51a889d865fd9126607a032d233
Tài liệu được soạn thủ công theo cấu trúc mẫu; chưa cài hoặc chạy Specify CLI. Bootstrap phải pin version phù hợp, đọc hướng dẫn upstream tại version đó và không ghi đè constitution/specs đã review.

## Remaining validation
Admin xác nhận OS/CPU/RAM/disk, KVM/cgroup controllers, baseline workload, ngưỡng chất lượng, provider/data policy và quyền GitHub. Chưa xác nhận khả năng admin cấu hình branch protection hoặc chạy remote host. Chưa đánh giá license từng nguồn. Chặn thực thi thật nếu thiếu điều kiện.

## Governance decision
ADR-0001 proposes Lightweight Solo Developer Governance instead of multiple human reviews for every ordinary PR. Independent authority is established by distinct privileges, trusted verifier and externally controlled evidence, not additional AI personas. Actual required reviews and technical/runtime gates remain. Owner acceptance and effective configuration must be verified.
