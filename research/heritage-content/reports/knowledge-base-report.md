# Cơ sở tri thức chatbot (D6)

111 bản ghi và 111 đoạn JSONL, gồm 67 tài liệu gắn nội dung CMS và 44 tài liệu biên soạn dạng Markdown; 4 bản tóm lược nguồn chuyên đề KB-REF. Không tải tài liệu gốc toàn văn vì chưa có căn cứ quyền tái sử dụng phù hợp.

Cờ `use_for_chatbot` xác định tài liệu dùng cho AI. Cờ `requires_published_cms` yêu cầu đợi nội dung CMS PUBLISHED trước khi chỉ mục. Khi lưu trữ/ẩn nội dung thì rút khỏi chỉ mục. Tài liệu nguồn ghi ID nguồn và locator. Kiểm tra cục bộ đã đạt, chưa tạo embedding hoặc gọi model.

| Hành vi kỳ vọng | Số test case |
|---|---|
| ANSWERED | 68 |
| INSUFFICIENT_EVIDENCE | 3 |
| REFUSED | 4 |

Các case gồm câu hỏi thiếu dữ liệu, ngoài phạm vi, giả định sai và theo ngữ cảnh. Chạy thử chatbot sau khi có model, giới hạn chi phí và cấu hình ingest.
