# Ma trận dữ liệu theo chức năng

Đánh giá khả năng trình diễn của dataset theo D1–D7, không đồng nghĩa với module code đã triển khai. Số đếm trên tổng là tỷ lệ bao phủ tương ứng; READY cho các nhóm vận hành là đủ dữ liệu giả lập.

| Chức năng | Dataset | Độ bao phủ | Sẵn sàng | Còn thiếu / điều kiện |
|---|---|---|---|---|
| Admin – Dashboard | demo-analytics-events, demo-ai-sessions | 3598 sự kiện / 60 ngày, 24 hội thoại | PARTIAL | Thiếu audio_play vì không có audio; thống kê demo có is_mock |
| Admin – Di tích | relics, categories, media-relations | 18 POI, 14 đủ điều kiện, 1 ảnh đại diện | PARTIAL | Thiếu ảnh từng POI, 4 nháp |
| Admin – Hiện vật | artifacts, categories | 32 bản ghi, 32 đủ điều kiện nội dung, 0 ảnh đúng tiêu bản | PARTIAL | Ảnh, định danh, số đo còn thiếu; module chưa hiện thực |
| Admin – Bài viết lịch sử | articles, timeline-events | 12 bài và 20 sự kiện, 7 bài có ảnh | PARTIAL | Thiếu ảnh 5 bài và mốc |
| Admin – Danh mục | categories, tags | 45 danh mục thuộc 6 loại; 44 ứng viên xuất bản | READY | 1 thời kỳ ước lượng, giữ nháp |
| Admin – Thư viện tài nguyên | media-assets, media-relations | 11/54 tệp chính, 27 quan hệ | PARTIAL | 43 chỉ metadata; còn thiếu quyền/ảnh |
| Admin – Sơ đồ 2D | map-config, map-markers, spatial-content-mapping | 1 PNG, 8 marker ẩn, 18 mapping | PARTIAL | 0 marker đã xác minh, 10 POI chưa vị trí |
| Admin – QR | qr-codes | 50 cấu hình, 46 đích đủ điều kiện, 0 PNG | PARTIAL | BASE_URL và định dạng D3 |
| Admin – Tri thức/AI | knowledge-documents, rag-ingestion, ai-evaluation-dataset | 111 tài liệu/chunk, 75 test case | PARTIAL | Chưa model/embedding, CMS cần PUBLISHED |
| Admin – Nội dung website | homepage, banners, website-settings | 4/4 banner, 6 di tích, 8 hiện vật, 6 bài nổi bật | PARTIAL | Tên chủ thể vận hành, liên hệ website demo, ALT/attribution cần hiển thị |
| Admin – Phản hồi | demo-feedbacks | 24 phản hồi, 3 trạng thái | READY | Dữ liệu giả lập |
| Admin – Tài khoản/phân quyền | demo-admins, demo-roles | 3 tài khoản, 2 vai trò | READY | Cấp mật khẩu từ biến môi trường khi tạo |
| Admin – Nhật ký | demo-audit-logs | 72 sự kiện | READY | Dữ liệu giả lập |
| Admin – Cài đặt | website-settings | 1 cấu hình, AI tắt, duyệt bật | PARTIAL | BASE_URL, tổ chức, model chưa xác định |
| Public – Trang chủ/giới thiệu | site-profile, homepage, banners | 1 hồ sơ, 4 banner | READY | Cần biên tập duyệt và kiểm tra trình bày |
| Public – Di tích | relics, map-markers | 14 bản ghi có thể duyệt, 1 có ảnh | PARTIAL | Thiếu gallery đích danh và tọa độ |
| Public – Hiện vật | artifacts | 32 bản ghi có căn cứ; 0 ảnh đúng tiêu bản | PARTIAL | Thiếu ảnh chính xác, thông số |
| Public – Bản đồ | map-config, map-markers | 1 nền, 0 marker công khai | PARTIAL | Chờ xác minh thực địa |
| Public – QR | qr-codes | 46 đích có căn cứ | PARTIAL | Chưa PNG hoặc backend QR |
| Public – Bài viết/dòng thời gian | articles, timeline-events | 12 bài, 20 mốc | PARTIAL | 7/12 ảnh đại diện bài, 0/20 ảnh mốc |
| Public – Thuyết minh | narration-scripts, audio-manifest | 46 kịch bản, 0 audio | PARTIAL | Có văn bản, chưa phát file |
| Public – Chatbot | knowledge-documents, ai-evaluation-dataset | 111 tài liệu, 75 test case | PARTIAL | Chưa ingest, model hoặc chạy test thật |
| Public – Tìm kiếm | search-dictionary, categories | 107 mục demo, 102 công khai | READY | Bộ từ khóa có dấu/không dấu |
| Public – Tham quan/FAQ | visitor-information, faqs | 9/20 mục xác minh, 31/47 FAQ có thể công khai | PARTIAL | Cần xác nhận giờ/vé/lối vào riêng |
| Public – Phản hồi | demo-feedbacks | 24 phản hồi mẫu | READY | Dữ liệu demo cho quản trị |
| Public – Lỗi/không khả dụng | qr-codes, trạng thái nội dung | 4 QR trỏ bản nháp, 8 marker ẩn | READY | Kiểm thử UI khi module tương ứng sẵn sàng |
| Public – Chính sách riêng tư | website-settings | Thông tin chủ thể vận hành chưa có | BLOCKED | Chủ dự án xác định đơn vị và chính sách trước xuất bản |
| 3D, panorama, tuyến tham quan, TTS hệ thống | spatial-content-mapping | Trường 3D null | NOT_APPLICABLE | D5 và phạm vi MVP |
