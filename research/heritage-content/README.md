# 18 Hoàng Diệu – Bộ dữ liệu nghiên cứu Phase 02

Ngày bàn giao 19/12/2026. Đây là dữ liệu nghiên cứu ngoài repository dự án. Sử dụng theo các quyết định D1–D7 và phần Điều chỉnh theo dự án trong `TASK.md`.

## Bắt đầu

- [Báo cáo bàn giao](deliverables/final-report.md) có tổng số và tình trạng từng nhóm.
- [Hướng dẫn import](deliverables/import-guide.md) và [seed manifest](deliverables/seed-manifest.json) mô tả khóa ổn định, trường DTO và thứ tự nạp.
- [Demo dataset](deliverables/demo-dataset.json) gồm bản ghi đã xác minh, nháp và dữ liệu vận hành giả lập.
- [Publishable dataset](deliverables/publishable-dataset.json) gồm ứng viên đủ điều kiện nội dung và quyền, chờ duyệt CMS.
- [Báo cáo quyền](sources/licensing-report.md) và [ma trận chức năng](reports/feature-data-matrix.md) ghi rõ giới hạn.

Các đường dẫn file tính từ thư mục này. Tài nguyên có file thật ở `raw/` và `processed/`. Phần chỉ tham khảo là metadata, với đường dẫn file null. `demo-only/` chứa dữ liệu giả lập. Danh mục nguồn, ID chính và alias nằm trong `sources/sources.json`.

## Tiếp tục nghiên cứu

Đọc `collection-progress.json`, `research-log.md` và `reports/missing-data.md`. Chỉ nghiên cứu các mục đang thiếu, giữ ID/mã ổn định. Khi bổ sung thành công một nhóm, cập nhật tiến độ và nhật ký. Kiểm tra và đóng gói lại bằng môi trường Python cục bộ:

```powershell
.venv/Scripts/python.exe -X utf8 scripts/seed-preparation/package_delivery.py
.venv/Scripts/python.exe -X utf8 scripts/dataset-validation/validate.py
.venv/Scripts/python.exe -X utf8 scripts/seed-preparation/build_reports.py
```

Các script thu thập và dẫn xuất được lưu để có thể tái tạo khi cần. `resume_collection.py` đồng bộ các nguồn và liên kết đến sau, không gọi mạng. Nếu thay đổi nội dung lịch sử, cập nhật dữ liệu tri thức, QR, tìm kiếm và hội thoại liên quan trước khi đóng gói. Không chạy lại script thu thập từ đầu nếu đã có file hoàn chỉnh của nhóm.
