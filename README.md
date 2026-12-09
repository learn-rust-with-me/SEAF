# SEAF — Self-Evolving AI & Application Framework

Nền tảng Rust nghiên cứu và phát triển phần mềm có kiểm chứng, trong ngân sách phần cứng và quyền hạn do quản trị viên quy định.

## Trạng thái
Repository độc lập khởi tạo từ 6e44637e29e1b830aa0b3d4a087be7075281b3b7; đang bootstrap v0.1.0 trên PR #1. Có workspace scaffold và CLI chỉ đọc; thực thi tiến hóa bị khóa. Cargo.lock do Cargo 1.99.0 tạo đã được xác minh; 8/8 bài kiểm thử scaffold PASS trong bootstrap workflow. Full baseline CI PASS (runs 48244643313 and 48245584010, sources efe72ea and 423f882); nghiệm thu quản trị, môi trường host, Supervisor và sandbox còn thiếu.

## Governance
SEAF sử dụng mô hình đề xuất **Lightweight Solo Developer Governance** xuyên suốt vòng đời: owner quyết định merge thủ công, AI review tư vấn, L0/L1/L2, CI bắt buộc và verifier độc lập. Xem [governance](docs/github-governance.md), [ADR-0001](docs/decisions/0001-lightweight-solo-governance.md), [PR acceptance record](docs/pr-acceptance-record.md). Chưa có hiệu lực trước khi owner nghiệm thu và xác minh Ruleset.

## Tài liệu
- [Constitution](.specify/memory/constitution.md) — nguyên tắc bắt buộc.
- [Roadmap](ROADMAP.md) — lộ trình theo cổng nghiệm thu.
- [Feature specification](specs/001-governed-evolution-platform/spec.md)
- [Implementation plan](specs/001-governed-evolution-platform/plan.md)
- [Research](specs/001-governed-evolution-platform/research.md)
- [Data model](specs/001-governed-evolution-platform/data-model.md)
- [Contracts](specs/001-governed-evolution-platform/contracts/control-plane.md)
- [Contract validation matrix](specs/001-governed-evolution-platform/contracts/validation-matrix.md)
- [Threat model](specs/001-governed-evolution-platform/threat-model.md)
- [Tasks](specs/001-governed-evolution-platform/tasks.md)
- [Requirements checklist](specs/001-governed-evolution-platform/checklists/requirements.md)
- [Quickstart](specs/001-governed-evolution-platform/quickstart.md)

## Bốn năng lực
1. Self-Evolution: cải tiến phần mềm SEAF không thuộc miền tin cậy bảo vệ.
2. AI Evolution: cải tiến prompt, skill, memory, routing, runtime; tối ưu mô hình local theo quyền và ngân sách riêng.
3. Application Evolution: phát triển các project được đăng ký và cấp quyền.
4. GitHub Assimilation: nghiên cứu, trích xuất, kết hợp năng lực từ một hoặc nhiều nguồn, kiểm tra giấy phép và nguồn gốc.

MVP: Supervisor độc lập + sandbox + giới hạn tài nguyên + thử nghiệm một project giả lập. Mặc định chỉ tạo ứng viên/PR; không tự merge, deploy, tăng quyền, sửa host hoặc tự thay đổi Supervisor.

License: Apache-2.0. Mọi mã nguồn bên thứ ba phải được kiểm tra tương thích riêng.

## Bootstrap (chưa nghiệm thu)
- [Host readiness](docs/host-readiness.md): candidate read-only command `cargo run -p seaf-cli --locked --offline -- host-inventory` (new-head CI pending).
- [Draft contract fixtures](specs/001-governed-evolution-platform/contracts/fixtures-v1.json): 14 case groups, 38 example vectors; not executed contract tests.
- [Baseline](docs/baseline.md) · [Spec Kit setup](docs/spec-kit.md) · [GitHub governance](docs/github-governance.md) · [Evidence](docs/bootstrap-evidence.md)
- Kiểm tra workspace với lockfile đã commit: cargo test --workspace --locked --offline; cargo run -p seaf-cli --locked -- status.
- Trạng thái BLOCKED là thiết kế có chủ đích. Không có agent/runtime thực thi trong bản scaffold.
