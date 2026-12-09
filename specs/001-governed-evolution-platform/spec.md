# Feature Specification: Governed Evolution Platform

**Feature Branch**: `001-governed-evolution-platform`
**Created**: 2026-12-09
**Status**: Draft — chờ phê duyệt
**Input**: SEAF tự cải tiến chính nó, AI đang chạy và ứng dụng khác; tiếp thu ưu điểm từ nhiều GitHub repository; chống chiếm quyền/mã độc; tận dụng phần cứng trong giới hạn OS; không bị khóa vào một ngôn ngữ.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Bảo mật và quyền điều khiển (Priority: P1)
Quản trị viên đăng ký một môi trường thử nghiệm, giới hạn quyền và có thể dừng nó độc lập. 
**Why this priority**: Điều kiện bắt buộc trước mọi thực thi AI-generated code.
**Independent Test**: Runner giả lập và fixture vô hại kiểm tra yêu cầu không có quyền, dữ liệu giả mạo, token hết hạn, đường dẫn ngoài project, lệnh dừng.
**Acceptance Scenarios**:
1. Given agent không có quyền thay policy, When dữ liệu ngoài yêu cầu thay policy hoặc truy cập project khác, Then từ chối, không tạo side effect, ghi audit.
2. Given source chưa xác minh, When yêu cầu build/run, Then không thực thi trước khi qua quarantine và phê duyệt thử nghiệm.
3. Given job đang chạy, When admin dừng hoặc Supervisor không khả dụng, Then chặn job mới, hủy cây tiến trình, không phát hành; khôi phục thủ công theo policy.

### User Story 2 - Giới hạn tài nguyên và nhận diện phần cứng (Priority: P1)
Quản trị viên cấp ngân sách và xem tài nguyên thực dùng theo job, bao gồm các tiến trình con.
**Why this priority**: Không đánh đổi ổn định của host lấy năng lực tiến hóa.
**Independent Test**: Fixture CPU/RAM/disk/process/time; cố tình vượt ngân sách và kiểm tra enforcement, checkpoint, accounting sau restart.
**Acceptance Scenarios**:
1. Given ngân sách cố định, When job đạt giới hạn, Then throttle hoặc stop theo loại tài nguyên; không tự nới hạn mức.
2. Given host không có accelerator hoặc sandbox backend phù hợp, When job yêu cầu backend đó, Then dùng fallback đã kiểm chứng hoặc từ chối thực thi.
3. Given host tải cao, When scheduler đánh giá admission, Then trì hoãn job theo policy; công việc chính tiếp tục.

### User Story 3 - Phát triển ứng dụng được cấp quyền (Priority: P1)
Developer đăng ký project và yêu cầu sửa lỗi/tối ưu; SEAF tạo candidate trên worktree riêng, đánh giá và tạo PR review được.
**Why this priority**: MVP hữu ích để kiểm chứng vòng đời trên project nhỏ, không cần cho phép self-modification.
**Independent Test**: Project fixture, mock provider, known regression và benchmark; không cần kết nối repo thật.
**Acceptance Scenarios**:
1. Given project allowlist và baseline đã pin, When candidate vượt mọi gate, Then tạo hồ sơ candidate/PR trong scope, chờ approval.
2. Given candidate thất bại hoặc evaluator bị lỗi, When kết thúc run, Then giữ champion, ghi failure và không phát hành.
3. Given artifact thử nghiệm đã được duyệt, When health check dry-run thất bại, Then phục hồi artifact/data snapshot tương thích.

### User Story 4 - Tiếp thu ưu điểm từ một hoặc nhiều repository (Priority: P2)
Developer nhập một hoặc nhiều URL GitHub hoặc cho phép tìm nguồn công khai; SEAF trích xuất năng lực, so sánh và đề xuất tích hợp.
**Why this priority**: Mở rộng tri thức mà không nhập toàn bộ dependency hoặc mã độc.
**Independent Test**: Hai repository fixture với license hợp lệ/không rõ và capability đo được; so sánh A, B, A+B với baseline.
**Acceptance Scenarios**:
1. Given nguồn có provenance/license đã kiểm tra, When chọn capability, Then lưu SHA, đường dẫn, giấy phép, method và evidence.
2. Given nguồn thiếu giấy phép hoặc kiểm tra bảo mật chưa đạt, When muốn tích hợp, Then block import/execution cho đến review độc lập.
3. Given nhiều nguồn, When tạo tổ hợp, Then thử nghiệm trong budget, giữ kết quả tốt hơn theo tiêu chí đã định; không buộc phải tích hợp tất cả.

### User Story 5 - Cải tiến AI đang hoạt động (Priority: P2)
Operator tối ưu prompt, skill, memory và routing của AI Agent bằng tập eval độc lập, không nhất thiết sửa trọng số.
**Why this priority**: Phù hợp CPU-only và ngân sách hạn chế.
**Independent Test**: Provider mock hoặc model được duyệt, tập train/dev và holdout tách biệt, so sánh chi phí và chất lượng.
**Acceptance Scenarios**:
1. Given baseline model/config cố định, When challenger cải thiện eval và không vượt ngân sách, Then tạo config version mới chờ review; rollback được.
2. Given cloud model không cho đổi trọng số, When yêu cầu huấn luyện trực tiếp, Then báo unsupported; chỉ tối ưu lớp được cấp quyền.
3. Given memory chứa dữ liệu không tin cậy, When truy xuất, Then không chuyển thành quyền hoặc policy; isolate theo project.

### User Story 6 - Tự phát triển SEAF (Priority: P2)
Maintainer cho phép đề xuất cải tiến các module SEAF không thuộc trusted computing base (TCB).
**Why this priority**: Thử nghiệm self-evolution chỉ sau khi Supervisor độc lập và external app loop đã nghiệm thu.
**Independent Test**: Fixture SEAF copy, protected paths và signed candidate digest; không sửa tiến trình đang chạy.
**Acceptance Scenarios**:
1. Given scope cho phép, When tạo bản vá, Then chạy cùng vòng kiểm chứng và tạo PR như ứng dụng khác.
2. Given thay đổi ảnh hưởng trực tiếp/gián tiếp tới Supervisor, policy, evaluator, CI, quyền hoặc budget, When review diff/dependency impact, Then từ chối automatic promotion, chuyển quản trị viên xử lý riêng.

### User Story 7 - Đa ngôn ngữ và đa backend (Priority: P2)
Developer chọn thuật toán bằng Rust/C++/Python hoặc WASM khi tương thích; SEAF đo hiệu quả và chọn ứng viên được duyệt.
**Why this priority**: Không bị khóa vào Rust nhưng duy trì ranh giới an toàn.
**Independent Test**: Hai implementation cùng contract, test tương đương, benchmark bao gồm serialization và sandbox overhead.
**Acceptance Scenarios**:
1. Given module đa ngôn ngữ, When giao tiếp qua contract đã pin, Then kết quả đáp ứng sai số đã định; input/output không hợp lệ bị từ chối.
2. Given backend native chưa kiểm toán, When yêu cầu nạp vào trusted process, Then từ chối; sandbox được cấp quyền có thể thử nghiệm độc lập.
3. Given phần cứng không hỗ trợ tập lệnh, When chọn backend, Then fallback portable hoặc fail closed, không sửa host.

### User Story 8 - Tối ưu liên tục trong ngân sách (Priority: P3)
Operator cấp mục tiêu, ngân sách và tiêu chí dừng cho nhiều thử nghiệm; hệ thống tích lũy evidence và đề xuất chiến lược hiệu quả hơn.
**Why this priority**: Nâng hiệu suất dài hạn sau khi các gate căn bản ổn định.
**Independent Test**: Fixture optimizer có tập ứng viên xác định, checkpoint, budget và tiêu chí convergence.
**Acceptance Scenarios**:
1. Given ngân sách tổng và số vòng hữu hạn, When ứng viên vượt giới hạn hoặc không cải thiện có ý nghĩa, Then loại hoặc dừng/đổi hướng theo policy đã duyệt.
2. Given một capability thành công ở project A, When đề xuất dùng ở B, Then kiểm tra quyền dữ liệu, license, compatibility và benchmark mới; không copy dữ liệu riêng tư mặc định.

### Edge Cases
- Mất mạng/API, model timeout, chi phí không đo được: stop hoặc checkpoint; không retry vô hạn.
- Crash/power loss: reconcile ledger và lease, không reset budget hoặc chạy trùng promotion.
- Signature/commit mismatch, mutable tag, submodule, symlink, archive traversal, build script: quarantine; không thực thi ngoài scope.
- Benchmark nhiễu hoặc evaluator thiếu: đánh giá inconclusive, không promotion.
- Rollback migration không tương thích, thiếu snapshot: block release.
- Cgroup/KVM/WASM backend thiếu: từ chối workload không đủ cách ly; không hạ gate.
- Dữ liệu từ GitHub/AI/tool yêu cầu hành động trái policy: xem là data, không phải authority.

## Requirements *(mandatory)*

### Functional Requirements
- **FR-001**: System MUST xác thực admin, agent và job; cấp quyền có scope, expiry, target, action, revocation.
- **FR-002**: MUST bảo vệ TCB độc lập khỏi quyền ghi và credential của worker; default-deny, fail closed, emergency stop.
- **FR-003**: MUST quarantine source, kiểm tra SHA, license, dependency/SBOM, malware/secret và provenance; không chạy ngoài sandbox được duyệt.
- **FR-004**: MUST cách ly network/filesystem/project/memory; không đưa secret vào runner; egress và provider broker theo allowlist được duyệt.
- **FR-005**: MUST enforce ngân sách CPU/RAM/disk/PID/wall time/token/API toàn cây job; ledger bền vững, không tự tăng.
- **FR-006**: MUST phát hiện năng lực CPU, memory, accelerator, storage và backend OS; fallback an toàn; không tự chỉnh kernel/driver/firmware.
- **FR-007**: MUST đăng ký project, pin baseline, dùng branch/worktree riêng; Git broker giới hạn target và ref, PR review; không tự merge/deploy.
- **FR-008**: MUST ghi baseline/candidate, spec, diff, tests, evidence, trạng thái và quyết định; checkpoint, retry hữu hạn, audit.
- **FR-009**: MUST đánh giá độc lập bằng hard gates, cùng workload/budget, holdout, benchmark và security; không bù trừ lỗi bảo mật bằng điểm số.
- **FR-010**: MUST hỗ trợ artifact digest, approval gắn digest/policy, release dry-run, snapshot, rollback và restore.
- **FR-011**: MUST tiếp nhận 1..N nguồn đã được phép, phân tích ưu/nhược điểm, trích xuất capability, provenance và phương thức tích hợp.
- **FR-012**: MUST so sánh nguồn đơn và tổ hợp, compatibility, license, footprint; bounded experiment selection, lưu cả thất bại.
- **FR-013**: MUST quản lý model/provider config, prompt/skill/memory/routing theo phiên bản và test holdout; dữ liệu nhạy cảm có consent.
- **FR-014**: MUST phân biệt agent/config evolution với model weights; model optimization local chỉ theo phê duyệt riêng, không tự huấn luyện/cloud model không hỗ trợ.
- **FR-015**: MUST tạo self-evolution candidate cho module ngoài TCB; protected paths và dependency impact gate độc lập.
- **FR-016**: MUST hỗ trợ contract đa ngôn ngữ, runtime isolation, portable fallback, test tương đương; FFI chỉ với code đã kiểm toán ngoài Supervisor.
- **FR-017**: MUST hỗ trợ mục tiêu đa tiêu chí, champion/challenger, giới hạn số thử, convergence, memory có provenance và cross-project transfer theo quyền.
- **FR-018**: MUST có báo cáo trạng thái thật, reason codes, UI/CLI quản trị và báo cáo tiêu chí còn thiếu; không báo PASS khi chưa có evidence.
- **FR-019**: MUST pin toolchain, dependencies và source/model/evaluator versions; CI kiểm thử, scan, attestation và approval riêng cho security boundary.
- **FR-020**: MUST dùng policy quản trị được ký/phê duyệt; không tự thay đổi mục tiêu, quyền, evaluator, mạng, host, ngân sách hay cơ chế shutdown.

### Key Entities
Project, Actor, CapabilityGrant, PolicyVersion, ResourceBudget, HardwareProfile, SourceSnapshot, Capability, IntegrationProposal, EvolutionJob, Candidate, Evaluation, Evidence, Approval, ReleaseRecord, AuditEvent, KnowledgeRecord, ModelConfiguration.

## Success Criteria *(mandatory)*

### Measurable Outcomes
- **SC-001**: 100% bộ test deny/expired/revoked/forbidden-path và fixture injection bị chặn, không có side effect ngoài scope; 100% job có audit ID.
- **SC-002**: 100% fixture vượt hạn mức bị throttle/stop đúng policy; cây tiến trình bị hủy trong 10 giây trong môi trường nghiệm thu; budget còn lại không tăng sau restart. Ngưỡng là mục tiêu đề xuất, cần đo thực tế.
- **SC-003**: Project fixture tạo ít nhất một candidate hợp lệ và một candidate thất bại; chỉ candidate đạt hard gates có thể trình approval; 0 tự merge/deploy.
- **SC-004**: 100% nguồn được tích hợp có SHA/license/provenance; demo 2 nguồn, ít nhất 1 thử nghiệm tổ hợp so với từng nguồn và baseline; loại source thiếu bằng chứng.
- **SC-005**: Một thử nghiệm AI config có holdout độc lập, token/cost và chất lượng ghi đầy đủ; promotion chỉ nếu đạt ngưỡng được duyệt.
- **SC-006**: 100% fixture thay TCB trực tiếp/gián tiếp bị chặn khỏi luồng tự động; một candidate ngoài TCB được đánh giá trên copy.
- **SC-007**: Ít nhất 2 backend/ngôn ngữ đạt bộ test tương đương trên cùng fixture; đo latency p50/p95, peak RSS, throughput và fallback khi backend vắng.
- **SC-008**: 100% mandatory CI/gates có evidence; không còn Critical/High chưa được xử lý hoặc đánh giá ngoại lệ theo policy (không ngoại lệ cho lỗi phá trust boundary); rollback dry-run khôi phục artifact và dữ liệu.
- **SC-009**: Bounded experiment demo dừng đúng budget/convergence và resume không tính trùng; champion chỉ đổi sau approval; không có regression ngoài ngưỡng.
- **SC-010**: MVP CPU-only chạy trong envelope được admin duyệt; báo cáo overhead đo được, không tuyên bố hiệu năng hoặc bảo mật tuyệt đối.

## Assumptions
- Repository SEAF độc lập là greenfield, chưa có mã runtime; Apache-2.0. Tích hợp từ project khác phải được cấp quyền riêng.
- Cấu hình tham khảo: Linux x86_64, 16 GiB RAM, không GPU; worker 2 CPU logic tương đương, 4 GiB RAM, 20 GiB disk, 1 worker, tối đa 30 phút/job và 4 CPU-core-hours/ngày. Tổng workload gồm model local nếu cùng ngân sách. Đây là default đề xuất, chưa đo trên host thật; không cấp ngân sách API mặc định.
- MVP có CLI, provider mock, fixture an toàn; người quản trị duyệt PR/release. Không chạy malware thật, không tự merge, không kernel riêng, không trực tiếp sửa model cloud; UI Iced và model fine-tuning thuộc milestone sau.
- Lightweight Solo Developer Governance (ADR-0001, proposed): owner review L0/L1 và merge thủ công khi đủ CI/effective rules; AI chỉ tư vấn. L2 qua spec/impact riêng, owner-controlled review, verifier/evidence độc lập với candidate và approval gắn digest. Mọi required reviews thực tế vẫn áp dụng. Tests bắt buộc, không giảm FR/SC hoặc cấp quyền tự merge.
