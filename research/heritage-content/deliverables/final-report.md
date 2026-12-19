# Bàn giao nghiên cứu 18 Hoàng Diệu

**Hoàn tất đóng gói và kiểm định cục bộ, còn dữ liệu thực địa/quyền cần bổ sung.** 86 nguồn (85 xác minh), 18 POI, 32 hiện vật hoặc nhóm, 9 thời kỳ, 20 mốc, 12 bài, 47 FAQ. 9 ảnh chụp + 1 ảnh vệ tinh + 1 sơ đồ 2D (1,945,112 byte tệp chính). 0 tài liệu khảo cổ gốc toàn văn đã tải; 111 file tri thức biên soạn, gồm 4 tóm lược nguồn chuyên đề.

46 kịch bản, 0 audio; 8 marker ứng viên và 10 POI chưa vị trí; 50 cấu hình QR (46 đích đủ điều kiện, 0 PNG); 111 tài liệu tri thức và 111 chunk, 75 test case AI. Vận hành demo gồm 24 phản hồi, 24 hội thoại, 3,598 sự kiện/60 ngày và 72 nhật ký. Có 11 phản hồi câu trả lời AI trong hội thoại giả lập.

Kiểm định **PASS** (32 schema, 18,395 lượt kiểm tra, 0 lỗi). Dữ liệu source/content có tham chiếu hợp lệ, file tồn tại, checksum khớp, không trùng ID trong từng bảng. Các bản ghi xuất bản là ứng viên DRAFT.

| Nhóm dữ liệu | Target | Collected | Verified | Publishable | Missing / công việc còn lại |
|---|---|---|---|---|---|
| Hồ sơ tổng quan | 1 | 1 | 1 | 1 | Bổ sung ảnh tổng quan và kiểm tra bản dịch; hiện có ảnh đại diện và gallery. |
| Di tích/POI | 10–20 | 18 | 16 | 14 | Thiếu ảnh riêng cho từng điểm; 4 bản ghi nháp cần xác nhận thêm; đo thực địa. |
| Hiện vật/nhóm | 30–50 | 32 | 32 | 32 | Thiếu ảnh đúng tiêu bản có quyền sử dụng, kích thước và định danh kiểm kê ở nhiều bản ghi. |
| Thời kỳ | Theo chứng cứ | 9 | 8 | 8 | Đối chiếu lớp Đinh–Tiền Lê và bổ sung ảnh theo thời kỳ. |
| Dòng thời gian | 15–25 | 20 | 20 | 20 | Bổ sung ảnh được cấp phép cho các mốc. |
| Bài viết | 12–20 | 12 | 12 | 12 | Bổ sung ảnh đúng chủ đề cho bài chưa có ảnh. |
| Tài nguyên (metadata) | 15–30 tổng quan, 30–80 di tích, 60–150 hiện vật | 54 | 11 | 11 | Còn 43 mục metadata chưa có tệp; 1 ảnh có giấy phép cần tải/kiểm tra, các ảnh khác cần quyền hoặc xác minh. Ảnh Commons còn bị giới hạn tải 429. |
| Thông tin tham quan | Mục xác minh được | 20 | 9 | 9 | Cần xác nhận trực tiếp 11 mục: giờ, vé, lối vào, tiện ích, tiếp cận và quy định riêng. |
| FAQ | 40–60 | 47 | 40 | 31 | 16 FAQ giữ nháp vì thiếu căn cứ hiện hành hoặc thuộc thiết kế/demo. |
| Marker 2D | 8 anchor đã có | 8 | 0 | 0 | 8 tọa độ ứng viên giữ ẩn, 10 POI chưa có marker. Cần xác nhận vị trí thực địa. |
| Banner | 3–5 banner | 4 | 4 | 4 | — |
| Kịch bản audio | Mỗi đối tượng đủ căn cứ | 46 | 46 | 46 | Cần thu âm hợp lệ hoặc giọng tiếng Việt phù hợp. Hiện 0 file audio. |
| QR (cấu hình) | 1 mã/đối tượng | 50 | 50 | 46 | Chờ BASE_URL để tạo file PNG. |
| Tài liệu tri thức | Từ CMS và tài liệu phù hợp | 111 | 111 | 111 | Nguồn CMS chỉ kích hoạt chỉ mục khi nội dung thực tế PUBLISHED; chưa ingest/embedding. |
| Test case AI | 60–100 | 75 | 75 | 0 | Bộ kỳ vọng kiểm thử cục bộ; chưa chạy qua chatbot thật vì chưa cấu hình model. |
| Nguồn khảo sát | Nguồn theo đối tượng | 86 | 85 | 12 | — |
| Danh mục | 6 loại danh mục | 45 | 44 | 44 | Một danh mục thời kỳ còn ước lượng, chỉ dùng nháp. |
| Từ điển tìm kiếm | Mỗi thực thể và danh mục | 107 | 107 | 102 | Chỉ mục công khai lọc các đối tượng đủ điều kiện; 107 mục trong demo. |
| Tài khoản demo | 2 vai trò | 3 | 0 | 0 | — |
| Vai trò demo | 2 vai trò | 2 | 0 | 0 | — |
| Phản hồi demo | 20–30 | 24 | 0 | 0 | — |
| Phiên AI demo | 20–30 | 24 | 0 | 0 | — |
| Sự kiện analytics demo | 60 ngày | 3598 | 0 | 0 | Chưa giả lập audio_play khi chưa có tệp audio. |
| Nhật ký demo | 50–100 | 72 | 0 | 0 | — |

Verified là có căn cứ theo hồ sơ nghiên cứu; đối với media, là có file đã kiểm tra. Publishable là đủ điều kiện để đưa vào tập ứng viên xuất bản, vẫn phải duyệt CMS. Dữ liệu vận hành giả lập có số verified/publishable bằng 0 theo quy ước phân loại. QR là bản định danh, audio là kịch bản.

## Tệp sử dụng

- `demo-dataset.json` gồm nội dung, bản ghi nháp, danh mục nguồn và dữ liệu vận hành demo.
- `publishable-dataset.json` gồm ứng viên nội dung đủ điều kiện và 11 tài nguyên REUSABLE có file.
- `asset-manifest.json`, `seed-manifest.json`, `seed-payloads.json`, `id-map.json` và `import-guide.md` dùng khi tạo importer.
- Xem `../sources/licensing-report.md` để biết tài nguyên được phép và chỉ tham khảo; `../reports/missing-data.md` và `../reports/feature-data-matrix.md` để kiểm tra giới hạn và độ bao phủ theo chức năng.
