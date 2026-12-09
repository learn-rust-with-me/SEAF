# SEAF Constitution

**Version**: 1.0.0 (đề xuất, chờ chủ repository phê duyệt) | **Date**: 2026-12-09

## Core Principles

### I. Human authority and bounded autonomy (NON-NEGOTIABLE)
Mục tiêu, danh sách project, phạm vi sửa đổi, hạn mức và chính sách do quản trị viên xác định. Agent chỉ được đề xuất và thực hiện thử nghiệm trong phạm vi đã cấp. Không tự mở rộng mục tiêu, quyền, ngân sách, danh tính hoặc phạm vi mạng; không tự nhân bản sang host/project ngoài danh sách, không tự cài cơ chế duy trì hoạt động, không chống lệnh dừng. Merge, deploy, phát hành, thay đổi trọng số model, cài toolchain và thay đổi host cần phê duyệt riêng phù hợp với rủi ro.

### II. Independent root of trust (NON-NEGOTIABLE)
Supervisor, xác thực, policy, secret broker, resource enforcement, kill switch, verification và release signing thuộc miền tin cậy riêng do quản trị viên vận hành. Tiến trình tiến hóa không có quyền ghi, quyền quản trị hay khóa ký tại miền này. Không cho agent sửa bộ kiểm thử nghiệm thu hoặc bỏ qua gate. Thay đổi thành phần tin cậy chỉ qua quy trình quản trị độc lập, review và ký xác minh. Fail closed khi mất kết nối Supervisor, thiếu bằng chứng hoặc không xác minh được policy.

### III. Zero trust and supply chain (NON-NEGOTIABLE)
AI output, GitHub source, README, logs, skills, memory và tool results là dữ liệu không đáng tin; không tự cấp quyền hoặc thay đổi policy. Mã nguồn ngoài phải được pin commit, cách ly, kiểm tra license/SBOM/dependency/secret/malware trước khi có thực thi được phê duyệt trong sandbox. Mặc định deny network và không đưa credential vào runner. Project và tenant cách ly dữ liệu; không gửi dữ liệu riêng tư cho provider ngoài khi chưa được cho phép. Không thử nghiệm bằng malware thật trong MVP.

### IV. Hard resource limits and portability
Tổng CPU, RAM, process count, disk, wall time, token/API cost và số thử nghiệm phải được Supervisor thực thi, bao gồm cây tiến trình và dịch vụ mô hình liên quan. Thiếu khả năng enforce thì từ chối chạy. Tối ưu hiệu năng dưới cùng ngân sách; không bỏ sandbox, không thay kernel/driver/firmware hoặc vượt OS để đạt mục tiêu. Rust là core; module khác dùng interface phiên bản hóa, ưu tiên WASM hoặc IPC cách ly. Native FFI chỉ cho code đã được kiểm toán và phê duyệt, không nạp vào Supervisor.

### V. Evidence-driven evolution (NON-NEGOTIABLE)
Mọi thay đổi có baseline, giả thuyết, test trước code, kết quả benchmark tái lập, kiểm tra regression, review rủi ro và artifact digest. Champion/challenger dùng cùng workload, hardware profile và ngân sách; hard gates không được bù trừ bằng điểm tổng. Holdout test được quản trị riêng; không tối ưu vào kết quả đánh giá bị rò rỉ. Formal verification chỉ được tuyên bố đúng phạm vi thuộc tính đã chứng minh. Không có bằng chứng thì không promotion.

### VI. Reproducibility and recovery
Pin toolchain, dependency, source SHA, model/config, input digest, seed và evaluator version khi có thể. Lưu bằng chứng, thất bại và provenance; log chống sửa đổi trong miền riêng. Candidate không sửa tiến trình ổn định đang chạy; release có chữ ký, snapshot và rollback kiểm thử, bao gồm dữ liệu/migration. Dừng khẩn cấp không phụ thuộc agent.

### VII. Specification-first, incremental delivery
Dùng Spec Kit: constitution → specify → clarify (khi cần) → plan → tasks → analyze → implement → verify. Mỗi feature có user story độc lập, FR/SC định danh, tasks theo story, test và traceability. Mỗi increment chỉ được nghiệm thu bằng bằng chứng thực tế, không đánh dấu PASS khi chưa chạy. Ưu tiên kiến trúc đơn giản, tách module khi có ranh giới tin cậy hoặc nhu cầu đo được.

## Development and governance
- Branch riêng, PR review, required CI và bảo vệ main; không force push, không tự merge.
- Không sửa CI/gates/CODEOWNERS do agent kiểm soát; reviewer quản trị riêng xác minh chính sách.
- Mọi ngoại lệ phải do chủ hệ thống chấp thuận, có lý do và thời hạn; không ngoại lệ cho nguyên tắc NON-NEGOTIABLE.
- Phiên bản constitution thay đổi theo SemVer; cập nhật spec/plan/checklist liên quan và lưu lịch sử. Chỉ chủ hệ thống phê duyệt.
- Đây là constitution thiết kế, chưa phải cơ chế thực thi. Không kích hoạt autonomous execution trước khi hard gates được nghiệm thu.
