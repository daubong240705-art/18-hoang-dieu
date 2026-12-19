# Hướng dẫn tích hợp bộ dữ liệu

## 1. Chọn tập dữ liệu và môi trường

`demo-dataset.json` phục vụ môi trường demo, gồm bộ nội dung, nguồn, quan hệ và dữ liệu giả lập. `publishable-dataset.json` phục vụ chuẩn bị biên tập và duyệt nội dung có căn cứ. Các bản ghi nội dung vẫn có trạng thái DRAFT, `seed_target_status` cho biết trạng thái dự kiến sau khi duyệt. Ảnh thiếu được biểu diễn bằng null và gallery rỗng.

Tập trung vào 18 Hoàng Diệu. Không dùng dữ liệu giả lập như số liệu vận hành thật. Chỉ nạp tài nguyên có `upload_eligible: true` trong `asset-manifest.json`. Giữ `sourceNote`, caption, altText và giấy phép. CMS theo D2 dùng ghi chú nguồn và cờ minh họa, không cần cột quyền hay giấy phép từ hồ sơ nghiên cứu.

## 2. Kiểm định và khóa ổn định

Chạy từ thư mục nghiên cứu:

```powershell
.venv/Scripts/python.exe -X utf8 scripts/dataset-validation/validate.py
```

Nếu chưa có môi trường Python, tạo venv tại thư mục này, sau đó cài `scripts/seed-preparation/requirements.txt` vào venv. `schemas/schema-index.json` ánh xạ dataset tới schema của từng bản ghi, kiểm tra thêm các quan hệ, checksum, file và quy tắc quyền. Báo cáo kiểm định tại `reports/validation-results.json`.

`id-map.json` chứa UUIDv5 xác định từ ID nghiên cứu, với namespace cố định ghi trong `seed-manifest.json`. Đây là ánh xạ đề xuất cho trình seed. Một lần import lại nên dựa trên mã nghiệp vụ hoặc UUID đã ánh xạ để cập nhật, tránh tạo trùng. Đối với API tạo mới, backend cấp UUID và mã: lưu ánh xạ từ ID nghiên cứu tới ID thực nhận được, thay các tham chiếu tương ứng trước khi gửi yêu cầu kế tiếp. Nếu import bằng trình seed tại tầng dữ liệu, giữ mã DT/HV bất biến và đồng bộ sequence với giá trị lớn nhất trong DB và manifest. Không ghi thẳng ID/mã/version vào body API POST nếu DTO không nhận các trường đó.

Các payload trong `seed-payloads.json` được chuẩn bị từ tập demo đầy đủ. Khi nạp tập ứng viên xuất bản, dùng `publishable-dataset.json` để chọn record và quan hệ tương ứng trước khi ánh xạ sang DTO/UUID, gồm cả việc bỏ thời kỳ hoặc đối tượng giữ nháp khỏi các trường liên kết.

## 3. Thứ tự tích hợp

1. Danh mục `categories` gồm đúng sáu loại. `historical-periods` là phần nội dung bổ sung cho danh mục có cùng ID, `tags` là tập con. Tạo một bản ghi danh mục cho mỗi ID. Trường nghiên cứu `start_year`, `end_year`, `source_note` ánh xạ `startYear`, `endYear`, `sourceNote`.
2. Media: upload file chính trong `local_path` của asset sẵn sàng. Dùng route upload/complete đúng DTO hiện thực; metadata tên, caption, altText, ghi chú nguồn và cờ minh họa theo phần chỉnh sửa tài nguyên. WebP/PNG đã kiểm tra, giữ file gốc ở kho nghiên cứu. Ghi lại UUID media thực tế.
3. Di tích: dùng `seed-payloads.json` phần `relics` theo DTO T-015. Thay các UUID danh mục và media bằng ID đã tạo. Nội dung rich text tương thích h2–h4, p, các thẻ đơn giản. Summary nằm trong 20–300 ký tự, nguồn tham khảo theo ReferenceDto. Nạp DRAFT trước, rà lại `publish-check` trước khi chuyển duyệt. PATCH gửi version hiện tại.
4. Hiện vật: dùng `artifacts.json` với mã HV, `typeId`, `periodIds`, `materialIds`, kích thước nếu nguồn xác định, `bodyHtml`, `significanceHtml`, `gallery`, `references`. Module hiện vật chưa có DTO hoàn chỉnh tại thời điểm audit, cần ánh xạ khi hiện thực. Cột metadata `record_scope` ghi OBJECT, TYPE_GROUP hoặc COLLECTION để không hiểu nhóm như cá thể kiểm kê duy nhất.
5. Quan hệ `relic_artifacts` dùng cặp ID nghiệp vụ tương ứng ID thực. Sau đó nạp bài viết, thời kỳ mở rộng, mốc timeline và quan hệ ảnh/bài. Bài viết có `bodyHtml` và bản Markdown riêng; topic/tags dùng danh mục.
6. Sơ đồ: upload `processed/images/site/map-base.png` tại thư viện ảnh, gắn ghi nhận © OpenStreetMap contributors. SVG nguồn giữ riêng. Cấu hình map T-018 có `baseMediaId`, `minEastM`, `minNorthM`, `maxEastM`, `maxNorthM`, `attribution` theo seed payload. `map-markers.json` dùng mét `east_m`, `north_m`. Payload DTO dùng `eastM`/`northM` làm tròn 2 chữ số; giữ 8 marker `visible:false` đến khi xác minh vị trí. 10 POI chưa có anchor, không tạo marker. Các trường 3D null và lý do ở `spatial-content-mapping.json`.
7. QR: dùng mã ổn định và đường dẫn nháp `/qr/{code}`. Domain lấy từ `BASE_URL`; định dạng cuối cùng theo D3. Chỉ redirect công khai tới đối tượng PUBLISHED. Tạo PNG khi origin được cung cấp:

   ```powershell
   # BASE_URL phải được cung cấp từ môi trường đích.
   .venv/Scripts/python.exe -X utf8 scripts/qr-generation/generate_qr.py
   ```

   Script tạo ảnh và manifest trong `processed/qr-assets/`. Hiện không có PNG trong bộ bàn giao. Không coi những đích bản nháp là hoạt động trên website công khai.

8. Nội dung website: `homepage`, `banners`, `website-settings`, `visitor-information`. Các mục giờ/vé riêng, lối vào và tiện ích chưa xác minh giữ nháp/null. Banner ảnh lá đề là ảnh trưng bày tổng quan, không gán mã tiêu bản.
9. Tri thức: `knowledge-documents.json` có bản Markdown và `rag-ingestion.jsonl`. Chỉ ingest nội dung CMS khi PUBLISHED, chỉ dùng FILE khi đã duyệt và bật `use_for_chatbot`. Ẩn/lưu trữ thì rút khỏi chỉ mục. Không cần ba mức phạm vi theo D6. Audio nhập trực tiếp vào di tích/hiện vật khi có file, hiện có văn bản `audioTranscript` và 46 kịch bản. Tập `ai-evaluation-dataset` dùng kiểm thử kỳ vọng khi đã có model.
10. Nạp dữ liệu vận hành trong môi trường demo, gồm vai trò ADMIN/EDITOR, phản hồi, thống kê, lịch sử chat, audit. Tài khoản sử dụng email ví dụ `example.invalid`. Helper `scripts/seed-preparation/demo_admins.py` đọc `DEMO_ADMIN_PASSWORD` và `DEMO_EDITOR_PASSWORD` khi trình seed gọi `prepare_demo_admins(hash_password)` với hàm băm của backend. Kết quả chỉ ở bộ nhớ, không ghi mật khẩu hay hash vào JSON. API tạo người dùng hiện tự sinh mật khẩu tạm; helper dành cho trình seed dữ liệu. Tất cả dữ liệu `is_mock` giữ trong môi trường demo.

## 4. Các điểm cần lưu ý khi hiện thực importer

- `seed-payloads.json` bao phủ các DTO đã hiện thực cho danh mục, di tích và sơ đồ. Các module trong đặc tả chưa có schema/DTO tại thời điểm audit vẫn có dữ liệu trung lập.
- Nguồn tài liệu ngoài được dẫn bằng URL và ReferenceDto; `sources.json` giữ ID chính và aliases. Không gửi các metadata nghiên cứu vượt DTO như `confidence`, `rights`, `initial_audio_transcript` vào API CMS.
- Nạp dữ liệu phạm vi riêng vào môi trường thử nghiệm, dùng giao dịch hoặc cơ chế upsert theo thứ tự phụ thuộc. Tạo media trước nội dung và ghi lại ánh xạ ID. Nếu lỗi giữa chừng, đối chiếu bản ghi đã có trước khi thử lại. Kiểm tra toàn bộ trước khi duyệt/public.
- Bộ dữ liệu đã qua kiểm tra cục bộ. Chưa kết nối DB, chưa thử import vào backend thực hoặc tạo embedding/model vì phạm vi giai đoạn nghiên cứu. Các phần cần tiếp tục tại `../reports/missing-data.md`.
