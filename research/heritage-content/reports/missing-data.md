# Dữ liệu còn thiếu

- **Hồ sơ tổng quan** — Bổ sung ảnh tổng quan và kiểm tra bản dịch; hiện có ảnh đại diện và gallery.
- **Di tích/POI** — Thiếu ảnh riêng cho từng điểm; 4 bản ghi nháp cần xác nhận thêm; đo thực địa.
- **Hiện vật/nhóm** — Thiếu ảnh đúng tiêu bản có quyền sử dụng, kích thước và định danh kiểm kê ở nhiều bản ghi.
- **Thời kỳ** — Đối chiếu lớp Đinh–Tiền Lê và bổ sung ảnh theo thời kỳ.
- **Dòng thời gian** — Bổ sung ảnh được cấp phép cho các mốc.
- **Bài viết** — Bổ sung ảnh đúng chủ đề cho bài chưa có ảnh.
- **Tài nguyên (metadata)** — Còn 43 mục metadata chưa có tệp; 1 ảnh có giấy phép cần tải/kiểm tra, các ảnh khác cần quyền hoặc xác minh. Ảnh Commons còn bị giới hạn tải 429.
- **Thông tin tham quan** — Cần xác nhận trực tiếp 11 mục: giờ, vé, lối vào, tiện ích, tiếp cận và quy định riêng.
- **FAQ** — 16 FAQ giữ nháp vì thiếu căn cứ hiện hành hoặc thuộc thiết kế/demo.
- **Marker 2D** — 8 tọa độ ứng viên giữ ẩn, 10 POI chưa có marker. Cần xác nhận vị trí thực địa.
- **Kịch bản audio** — Cần thu âm hợp lệ hoặc giọng tiếng Việt phù hợp. Hiện 0 file audio.
- **QR (cấu hình)** — Chờ BASE_URL để tạo file PNG.
- **Tài liệu tri thức** — Nguồn CMS chỉ kích hoạt chỉ mục khi nội dung thực tế PUBLISHED; chưa ingest/embedding.
- **Test case AI** — Bộ kỳ vọng kiểm thử cục bộ; chưa chạy qua chatbot thật vì chưa cấu hình model.
- **Danh mục** — Một danh mục thời kỳ còn ước lượng, chỉ dùng nháp.
- **Từ điển tìm kiếm** — Chỉ mục công khai lọc các đối tượng đủ điều kiện; 107 mục trong demo.
- **Sự kiện analytics demo** — Chưa giả lập audio_play khi chưa có tệp audio.

## Thông tin tham quan cần xác nhận trực tiếp

| ID | Mục | Lý do |
|---|---|---|
| VIS-0005 | Giờ mở cửa khu khảo cổ 18 Hoàng Diệu | Trang chủ đăng khung giờ chung, chưa xác nhận khung giờ riêng khu khảo cổ. |
| VIS-0006 | Ngày hoạt động riêng 18 Hoàng Diệu | Thông báo đặc biệt ngày 28–29/11/2025 hoặc 23–24/11/2026 đã hết hiệu lực. |
| VIS-0008 | Giá vé riêng hoặc điều kiện vé vào khu 18 Hoàng Diệu | Chưa có điều khoản xác nhận trực tiếp phí riêng, việc bao gồm khu khảo cổ hoặc quy tắc áp dụng hiện tại. |
| VIS-0010 | Đối tượng miễn, giảm vé tại khu khảo cổ | Đề nghị xác nhận chính sách đang hiệu lực và phạm vi áp dụng với đơn vị quản lý. Không áp dụng sự kiện miễn vé đã kết thúc. |
| VIS-0011 | Cổng vào đang sử dụng | Nguồn năm 2013 nêu cổng số 18, trang chủ nêu địa chỉ cơ quan 19C. Không xác nhận cổng vào hiện tại. |
| VIS-0012 | Cách tiếp cận và phương tiện | Chưa có tuyến tiếp cận, điểm xuống xe và chỉ dẫn cổng vào được xác nhận hiện hành. |
| VIS-0014 | Quy định chụp ảnh cá nhân tại khu khảo cổ | Nội quy chung đề cập quay/dựng phim và flycam, chưa nói đầy đủ điều kiện chụp ảnh cá nhân tại mọi điểm. |
| VIS-0016 | Tiện ích tại khu khảo cổ | Chưa xác minh nhà vệ sinh, ghế nghỉ, nước uống hay điểm gửi xe riêng khu 18 Hoàng Diệu. |
| VIS-0017 | Khả năng tiếp cận xe lăn | Chưa có khảo sát kích thước lối đi, độ dốc, thang và tuyến xe lăn đang hoạt động. |
| VIS-0018 | Tình trạng mở cửa từng khu A, B, C, D | Không dùng quan sát năm 2023 hay thông báo 2025 để khẳng định tình trạng mở cửa chung hiện nay. |
| VIS-0019 | Email liên hệ tham quan | Chưa xác minh email dành riêng cho khách tham quan. |

## Nội dung/điểm giữ nháp

| ID | Nội dung | Độ tin cậy |
|---|---|---|
| DT-0002 | Cổng số 18 đường Hoàng Diệu | CORROBORATED |
| DT-0016 | Dấu tích hồ nước thời Trần | ESTIMATED |
| DT-0017 | Dòng sông cổ đào đầu thời Lê sơ | CORROBORATED |
| DT-0018 | Mô hình khung nhà gỗ 13 gian thời Lý | ESTIMATED |
| PER-0009 | Đinh–Tiền Lê | ESTIMATED |

Đối chiếu vị trí, cổng và khả năng tiếp cận với Trung tâm Bảo tồn. Chủ dự án cung cấp BASE_URL cho QR, audio ghi âm phù hợp quyền và cấu hình model AI. Các module chưa hiện thực cần adapter khi tích hợp.
