# SEAF Roadmap — governed evolution

Trạng thái: **Proposed**. Các phiên bản là mốc kế hoạch mới cho repository độc lập, không phải release đã tồn tại. Chi tiết: specs/001-governed-evolution-platform/tasks.md. Mỗi mốc tiếp theo cần spec feature riêng khi phạm vi mở rộng.

| Mốc | Phạm vi | Cổng nghiệm thu |
|---|---|---|
| v0.1.0 | Bootstrap Rust, Spec Kit, CI, toolchain pin | Build/test thực tế; branch rules được quản trị xác nhận |
| v0.2.0 | Supervisor, quarantine, sandbox, budget, kill switch | US1, US2: deny-by-default, giới hạn cây tiến trình, recovery |
| v0.3.0 | Project Registry, independent verification, champion/challenger | US3: một project demo, PR và rollback dry-run |
| v0.4.0 | GitHub assimilation đơn nguồn và đa nguồn | US4: provenance, license, so sánh tổ hợp bằng benchmark |
| v0.5.0 | AI Provider, memory, prompt/skill/routing evolution | US5: holdout, budget, rollback cấu hình |
| v0.6.0 | Self-Evolution ứng viên không thuộc TCB | US6: Supervisor từ chối sửa vùng bảo vệ |
| v0.7.0 | Hardware-aware, polyglot runtime | US7: WASM/IPC, portable fallback, benchmark end-to-end |
| v0.8.0 | Tối ưu thuật toán thích nghi, Pareto, checkpoint | US8: giới hạn thử nghiệm, convergence, cross-project knowledge có quyền |
| v0.9.0 | Desktop Iced, multi-project, Linux appliance thử nghiệm | UI audit, isolated deployments, admin-approved host changes |
| v1.0.0 | Unified Evolution Platform | Tất cả gate bắt buộc PASS; phê duyệt phát hành và kiểm thử phục hồi |

P0: an toàn và giới hạn tài nguyên trước khi chạy code AI. P1: development + assimilation + AI configuration + polyglot. P2: tối ưu model local có cấp quyền, nền tảng OS khác, nghiên cứu kiến trúc. Không xây kernel riêng hoặc huấn luyện foundation model trong MVP.

## Governance xuyên suốt milestone
ADR-0001 đề xuất Lightweight Solo Developer Governance: owner quyết định, PR theo L0/L1/L2, CI bắt buộc và verifier ngoài quyền candidate. T005 → T001 → T002 trước Foundation. Không giảm điều kiện bảo mật, ngân sách, quarantine, stop, rollback hay phê duyệt release ở bất kỳ phiên bản nào. Xem docs/github-governance.md.
