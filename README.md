# SEAF — Self-Evolving AI & Application Framework

Nền tảng Rust nghiên cứu và phát triển phần mềm có kiểm chứng, trong ngân sách phần cứng và quyền hạn do quản trị viên quy định.

## Trạng thái
Repository độc lập khởi tạo từ 6e44637e29e1b830aa0b3d4a087be7075281b3b7; hiện là giai đoạn thiết kế. Các module từ dự án khác chưa được nhập. Không tuyên bố đã build hoặc chạy test.

## Tài liệu
- [Constitution](.specify/memory/constitution.md) — nguyên tắc bắt buộc.
- [Roadmap](ROADMAP.md) — lộ trình theo cổng nghiệm thu.
- [Feature specification](specs/001-governed-evolution-platform/spec.md)
- [Implementation plan](specs/001-governed-evolution-platform/plan.md)
- [Research](specs/001-governed-evolution-platform/research.md)
- [Data model](specs/001-governed-evolution-platform/data-model.md)
- [Contracts](specs/001-governed-evolution-platform/contracts/control-plane.md)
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
