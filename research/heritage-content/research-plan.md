# Kế hoạch thu thập nội dung 18 Hoàng Diệu

Ngày bắt đầu 19/12/2026. Phạm vi là khu khảo cổ 18 Hoàng Diệu, có bối cảnh từ Khu trung tâm Hoàng thành Thăng Long khi liên quan trực tiếp.

| Nhóm | Công việc | Hướng xác minh |
|---|---|---|
| A. Audit | Đọc AGENTS.md, docs/13, docs/06, docs/03-admin, docs/04; đọc hồ sơ nghiên cứu ngày 18/12 | D1–D7 và DTO hiện thực T-014/T-015 ưu tiên |
| B. Di tích, bản đồ, tổng quan, thời kỳ | Kế thừa POI, nguồn, tọa độ và kiểm chứng từng điểm | Cơ quan quản lý, UNESCO, hồ sơ POI; anchor ứng viên giữ nháp |
| C. Hiện vật, tài nguyên | Kiểm chứng từng hiện vật theo địa điểm phát hiện, ghi tình trạng quyền riêng bên nghiên cứu | Nguồn bảo tàng, quản lý di sản, Commons và file gốc |
| D. Bài viết, dòng thời gian, tham quan, FAQ | Tổng hợp tiếng Việt, ghi phạm vi thông tin tham quan | Nguồn chính thức, ghi ngày và mức độ xác minh |
| E. Chuẩn hóa | Danh mục sáu loại, mã, liên kết, trang chủ, kịch bản, QR | Kiểm tra khóa đối tượng, URL và trường DTO |
| F. AI | Tài liệu từ nội dung CMS có căn cứ, câu hỏi đánh giá và từ điển tìm kiếm | Cờ use_for_chatbot, giữ tham chiếu và phạm vi |
| G. Demo vận hành | Tài khoản hai vai trò, phản hồi, thống kê, audit, hội thoại | is_mock, địa chỉ email example.invalid, không lưu mật khẩu |
| H. Bàn giao | Tập demo, tập đủ điều kiện xuất bản, manifest, schema, kiểm tra quan hệ và file | Kiểm tra cục bộ, báo cáo độ bao phủ và giới hạn |

Các ID nghiên cứu là khóa nghiệp vụ ổn định. Khi cần khóa UUID để seed, chuyển bằng UUIDv5 theo namespace cố định, duy trì bảng ánh xạ. Không truy cập DB hay tài khoản. Các nhóm làm song song theo §29; checkpoint từng nhóm đặt trong `sources/` và tổng hợp vào hai tệp tiến độ chính.
