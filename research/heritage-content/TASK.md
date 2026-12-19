# Nhiệm vụ cho Codex: Research Phase 02, thu thập nội dung di sản và bộ dữ liệu demo

Chủ dự án giao ngày 19/12/2026. Phần "Đề bài gốc" bên dưới là nguyên văn yêu cầu của chủ dự án. Phần "Điều chỉnh theo dự án" là ràng buộc bắt buộc. Hai phần mâu thuẫn thì làm theo "Điều chỉnh theo dự án".

## Điều chỉnh theo dự án (bắt buộc)

1. **Nơi ghi kết quả.** Chỉ ghi vào thư mục này: `C:\Users\ADMIN\OneDrive\Máy tính\18-hoang-dieu\research\heritage-content\`. Cấu trúc con theo §23 của đề bài, tính từ thư mục này.
   - Repository `E:\GIT\heritage-project` chỉ được **đọc**. Không sửa, không tạo file, không chạy git trong đó.
   - Không sửa thư mục nghiên cứu trước `..\heritage-18-hoang-dieu\`. Chỉ đọc và kế thừa (POI, nguồn, hệ tọa độ).
2. **Đọc trước:** `E:\GIT\heritage-project\AGENTS.md`, `docs\13-decisions.md`, `docs\06-data-model.md`, `docs\03-admin\*.md`, `docs\04-tourist-web.md`. File 13 thắng mọi tài liệu khác.
   - **D5 – Bản đồ.** MVP là sơ đồ 2D. Marker lưu `east_m`, `north_m` (mét, hệ cục bộ theo `..\heritage-18-hoang-dieu\deliverables\coordinate-system.md`). `map-markers.json` dùng hai trường này.
     - Trường 3D (X, Y, Z, mesh, camera) để null kèm lý do, chỉ giữ mapping để dùng sau.
     - Không bịa tọa độ. Điểm chưa có vị trí thì không có marker.
   - **D1 – Vai trò.** Chỉ có hai vai trò: `ADMIN` và `EDITOR`. Tài khoản demo không chứa mật khẩu. Mật khẩu do script nhận từ biến môi trường.
   - **D3 – QR.** Định dạng QR chưa chốt. Dùng mã ổn định của đối tượng: di tích `DT-0001`, hiện vật `HV-0001`. Đường dẫn nháp là `/qr/{code}`. Domain lấy từ biến `BASE_URL`, không tự giả định.
   - **D2 – Quyền sử dụng.** Hệ thống bỏ trường quyền sử dụng khỏi CMS. Tuy vậy, khi **thu thập** tài nguyên từ bên ngoài vẫn phải tôn trọng bản quyền như §20 của đề bài: phân loại REUSABLE, REFERENCE_ONLY, PERMISSION_REQUIRED, UNKNOWN. Chỉ tài nguyên REUSABLE được vào `publishable-dataset.json`. Ghi nguồn ảnh vào trường "ghi chú nguồn" (ví dụ "Ảnh: Wikimedia Commons, CC BY-SA 4.0, tác giả …").
   - **D6 – Chatbot.** Chatbot hỏi đáp đơn giản. Tài liệu tri thức chỉ cần một cờ "dùng cho chatbot", không cần 3 mức phạm vi.
3. **Khớp dữ liệu với hệ thống đã xây** để import được:
   - Danh mục dùng đúng 6 loại: `HISTORICAL_PERIOD`, `RELIC_TYPE`, `ARTIFACT_TYPE`, `MATERIAL`, `ARTICLE_TOPIC`, `TAG`. Thời kỳ có `start_year`, `end_year` (số nguyên, âm là trước Công nguyên) và `source_note`.
   - Di tích có các trường theo `docs\03-admin\relic-management.md` §8, mục "Chi tiết đã hiện thực (T-015)":
     - name, slug, altNames, type, periods, datingText, summary, locationText.
     - bodyHtml, significanceHtml: HTML đơn giản gồm h2–h4, p, ul/ol, blockquote, a, figure/figcaption, img.
     - audioTranscript, seoTitle, seoDescription, cover, gallery có caption, references.
   - Mô tả ngắn (summary) dài 20–300 ký tự.
   - `references` theo cấu trúc: `kind` (BOOK | JOURNAL | EXCAVATION_REPORT | WEBSITE | ARCHIVE | INTERVIEW | OTHER), `authors`, `title`, `publisher`, `year`, `pages`, `url`, `accessedAt`, `note`.
4. **An toàn.**
   - Không đăng nhập, không dùng tài khoản hay credentials. Không vượt paywall.
   - Không cài công cụ toàn hệ thống. Cần thư viện Python thì tạo venv ngay trong thư mục này.
   - Không đưa dữ liệu cá nhân thật vào dữ liệu demo.
5. **Tiếp tục được.**
   - Ghi `collection-progress.json` và `research-log.md` sau mỗi nhóm dữ liệu. Phiên có thể bị dừng giữa chừng vì hết hạn mức.
   - Khi được gọi lại, đọc hai file đó và làm tiếp. Không làm lại từ đầu.
6. Báo cáo viết bằng tiếng Việt có dấu.

## Đề bài gốc

# RESEARCH PHASE 02 — HERITAGE CONTENT & DEMO DATASET COLLECTION

## 1. Vai trò và nhiệm vụ

Bạn hãy đóng vai trò là một nhóm nghiên cứu và xây dựng dữ liệu chuyên nghiệp, bao gồm:

- Cultural Heritage Researcher.
- Historical Researcher.
- Tourism Content Specialist.
- Data Collection Engineer.
- Data Engineer.
- Digital Asset Manager.
- AI Knowledge Base Engineer.
- Quality Assurance Specialist.

Nhiệm vụ là tiếp tục khảo sát, thu thập, xác minh, chuẩn hóa và tổ chức toàn bộ dữ liệu về khu di tích 18 Hoàng Diệu nhằm xây dựng một bộ dữ liệu demo đầy đủ, có tính thực tế và có thể sử dụng trực tiếp cho các chức năng của dự án.

Không chỉ dừng lại ở việc viết báo cáo nghiên cứu hoặc liệt kê các đường dẫn tham khảo. Cần tạo ra các dataset có cấu trúc, thu thập tài nguyên thực tế và chuẩn bị dữ liệu sẵn sàng để tích hợp vào hệ thống.

## 2. Đọc và kế thừa dữ liệu hiện có

Trước khi bắt đầu, hãy khảo sát toàn bộ workspace của dự án.

Đọc các tài liệu hiện có, đặc biệt là:

- CLAUDE_HERITAGE_REQUIREMENTS.md.
- AGENTS.md và các hướng dẫn làm việc nếu có.
- README.md.
- Thư mục docs/.
- Thư mục research/.
- Kết quả khảo sát bản đồ 3D trước đó.
- Đặc tả chức năng Web Admin.
- Đặc tả chức năng Web Du lịch.
- Mô hình dữ liệu và schema nếu đã được xây dựng.

Xác định:

- Những chức năng đã được thống nhất.
- Các thực thể dữ liệu cần thiết.
- Những trường dữ liệu của từng thực thể.
- Những dữ liệu đã được thu thập.
- Những dữ liệu còn thiếu.
- Những tài nguyên có thể tái sử dụng.
- Những nội dung cần xác minh thêm.

Không nghiên cứu lại những nội dung đã có đủ căn cứ.

Không ghi đè, xóa hoặc làm mất kết quả khảo sát trước đó.

Nếu cấu trúc tài liệu thực tế khác với mô tả trong prompt này, ưu tiên các yêu cầu dự án đã được người dùng xác nhận.

## 3. Bối cảnh và phạm vi dự án

Tên dự án: **18 Hoàng Diệu – Di sản trong không gian số**.

Hệ thống gồm:

### Web Admin

- Dashboard.
- Quản lý di tích.
- Quản lý hiện vật.
- Quản lý bài viết lịch sử.
- Quản lý danh mục.
- Thư viện tài nguyên.
- Quản lý bản đồ 3D.
- Quản lý mã QR.
- Quản lý cơ sở tri thức.
- Quản trị trợ lý AI.
- Quản lý nội dung website.
- Quản lý phản hồi.
- Tài khoản và phân quyền.
- Nhật ký hoạt động.
- Cài đặt hệ thống.

### Web Du lịch

- Trang chủ.
- Giới thiệu 18 Hoàng Diệu.
- Danh sách di tích.
- Chi tiết di tích.
- Danh sách hiện vật.
- Chi tiết hiện vật.
- Bản đồ 3D tương tác.
- Bài viết và câu chuyện lịch sử.
- Dòng thời gian lịch sử.
- Thuyết minh bằng file âm thanh.
- Trợ lý AI.
- Tìm kiếm.
- Thông tin tham quan.
- Phản hồi của khách du lịch.

Các chức năng không thuộc phạm vi:

- Mobile App.
- Panorama 360°.
- Quản lý tuyến tham quan.
- Quản lý nhiều khu di sản.
- Quản lý nghiệp vụ khai quật khảo cổ.
- Quản lý kho vật lý và bảo quản hiện vật.
- Mô hình 3D riêng của hiện vật.
- Phân hệ quản lý thuyết minh độc lập.
- Bán vé và thanh toán trực tuyến.

Chỉ tập trung vào 18 Hoàng Diệu. Thông tin về Hoàng thành Thăng Long nói chung chỉ sử dụng để bổ sung bối cảnh lịch sử khi thực sự liên quan.

## 4. Mục tiêu của bộ dữ liệu demo

Bộ dữ liệu phải đáp ứng đồng thời ba mục tiêu:

1. Có đủ nội dung để trình diễn tất cả chức năng đã được thống nhất.
2. Có tính chính xác, nhất quán và nguồn tham khảo rõ ràng.
3. Có khả năng chuyển đổi thành dữ liệu seed hoặc import vào database mà không cần nhập lại thủ công.

Mỗi bản ghi nội dung cần có dữ liệu thực sự hữu ích, hình ảnh phù hợp, metadata và các liên kết tới những đối tượng liên quan.

Không chỉ tạo một vài bản ghi mẫu để chứng minh chức năng CRUD.

Cần đảm bảo có đủ dữ liệu để trình diễn tìm kiếm, bộ lọc, phân trang, quan hệ dữ liệu, bản đồ 3D, mã QR, thuyết minh và trợ lý AI.

## 5. Khảo sát thông tin tổng quan khu di tích

Thu thập và biên soạn:

- Tên chính thức.
- Tên tiếng Anh nếu có.
- Địa chỉ.
- Vị trí địa lý.
- Lịch sử hình thành.
- Lịch sử phát hiện.
- Giá trị lịch sử.
- Giá trị văn hóa.
- Giá trị kiến trúc.
- Mối liên hệ với Hoàng thành Thăng Long.
- Các thời kỳ lịch sử liên quan.
- Những dấu tích và hiện vật tiêu biểu.
- Vai trò trong quần thể di sản.
- Những thông tin nổi bật dành cho khách du lịch.

Chuẩn bị các phiên bản nội dung:

- Mô tả rất ngắn dùng cho card.
- Mô tả ngắn dùng trên trang chủ.
- Nội dung giới thiệu đầy đủ.
- Nội dung giới thiệu bằng tiếng Anh nếu có thể dịch và kiểm tra chất lượng.
- Danh sách thông tin nổi bật.
- Bộ sưu tập hình ảnh tổng quan.

Mỗi nội dung cần có nguồn tham khảo.

Đầu ra: site-profile.json và site-overview.md.

## 6. Thu thập dữ liệu di tích

### 6.1. Xác định danh mục di tích

Khảo sát tất cả các điểm di tích, dấu tích kiến trúc và địa điểm có giá trị giới thiệu cho khách du lịch trong phạm vi 18 Hoàng Diệu.

Có thể nghiên cứu các nhóm đối tượng như:

- Dấu tích nền móng kiến trúc.
- Dấu tích chân cột.
- Giếng cổ.
- Hệ thống thoát nước.
- Dấu tích sân gạch.
- Đường đi cổ.
- Dấu tích tường.
- Các dấu tích kiến trúc qua từng thời kỳ.
- Không gian trưng bày và giới thiệu di sản.

Đây chỉ là các nhóm định hướng tìm kiếm, không phải danh sách các di tích đã được xác nhận.

Chỉ tạo bản ghi cụ thể khi có nguồn chứng minh đối tượng đó tồn tại và thuộc phạm vi dự án.

### 6.2. Thông tin cần thu thập cho từng di tích

- ID ổn định.
- Mã di tích.
- Slug.
- Tên chính thức.
- Tên tiếng Anh nếu có.
- Loại di tích.
- Thời kỳ lịch sử.
- Niên đại.
- Mô tả ngắn.
- Nội dung giới thiệu chi tiết.
- Đặc điểm nổi bật.
- Ý nghĩa lịch sử.
- Ý nghĩa văn hóa.
- Ảnh đại diện.
- Bộ sưu tập hình ảnh.
- Chú thích cho từng ảnh.
- Vị trí địa lý nếu xác minh được.
- Vị trí tương đối trên mặt bằng.
- ID đối tượng tương ứng trong bản đồ 3D.
- Danh sách hiện vật liên quan.
- Danh sách bài viết liên quan.
- Nguồn tài liệu tham khảo.
- Kịch bản thuyết minh.
- File audio nếu có.
- Trạng thái dữ liệu.
- Mức độ tin cậy.

### 6.3. Yêu cầu hình ảnh

Mỗi di tích nên có:

- Một ảnh đại diện.
- Từ 2–5 ảnh chi tiết nếu có nguồn phù hợp.
- Ảnh toàn cảnh.
- Ảnh cận cảnh.
- Ảnh từ góc nhìn khác.
- Ảnh tư liệu nếu thực sự liên quan.

Xác minh hình ảnh đúng đối tượng và đúng khu vực.

Không dùng ảnh của di tích khác để minh họa như thể đó là ảnh thực tế của 18 Hoàng Diệu.

### 6.4. Số lượng mục tiêu

Cố gắng thu thập từ 10–20 điểm di tích có đủ thông tin, nếu các nguồn thực tế cho phép.

Nếu số lượng di tích có thể xác minh thấp hơn, ưu tiên chất lượng và tính chính xác thay vì cố đạt chỉ tiêu.

Đầu ra: relics.json.

## 7. Thu thập dữ liệu hiện vật

Đây là một trong những nhóm dữ liệu quan trọng nhất của bản demo.

Cần nghiên cứu những hiện vật thực sự được phát hiện tại 18 Hoàng Diệu hoặc có mối liên hệ được tài liệu xác nhận với khu di tích.

### 7.1. Nhóm hiện vật cần khảo sát

- Đồ gốm.
- Đồ sứ.
- Đồ đất nung.
- Vật liệu kiến trúc.
- Gạch trang trí.
- Ngói.
- Đầu ngói.
- Hình tượng rồng.
- Hình tượng phượng.
- Hoa văn trang trí.
- Đồ kim loại.
- Đồ dùng sinh hoạt.
- Các hiện vật cung đình.
- Những hiện vật tiêu biểu qua từng thời kỳ.

Không mặc định rằng mọi nhóm trên đều có hiện vật tại 18 Hoàng Diệu. Cần xác minh từng trường hợp.

### 7.2. Thông tin từng hiện vật

- ID.
- Mã hiện vật.
- Slug.
- Tên hiện vật.
- Tên tiếng Anh nếu có.
- Loại hiện vật.
- Chất liệu.
- Thời kỳ lịch sử.
- Niên đại.
- Kích thước nếu có nguồn.
- Nguồn gốc.
- Địa điểm phát hiện nếu xác minh được.
- Mô tả hình dáng.
- Đặc điểm hoa văn.
- Công dụng.
- Ý nghĩa lịch sử.
- Giá trị văn hóa.
- Ảnh đại diện.
- Bộ ảnh 2D.
- Chú thích hình ảnh.
- Di tích liên quan.
- Bài viết liên quan.
- Nguồn tham khảo.
- Kịch bản thuyết minh.
- File audio nếu có.
- Mức độ tin cậy.

Không tự gán kích thước, chất liệu, niên đại hoặc công dụng nếu nguồn không cung cấp thông tin.

Các trường chưa xác định được sử dụng null và ghi rõ lý do.

### 7.3. Hình ảnh hiện vật

Tìm kiếm ảnh có chất lượng phù hợp để hiển thị trên website.

Ưu tiên:

- Hình ảnh từ cơ quan quản lý di sản.
- Hình ảnh trưng bày chính thức.
- Hình ảnh từ bảo tàng.
- Hình ảnh từ tài liệu khoa học.
- Hình ảnh Wikimedia Commons và nguồn có giấy phép phù hợp.
- Hình ảnh từ báo chí có chú thích rõ ràng.

Cố gắng thu thập nhiều góc chụp của cùng một hiện vật nếu có.

Không tạo hình ảnh AI để thay thế hình ảnh thực tế.

Không nhầm lẫn giữa các hiện vật có hình dáng tương tự nhưng thuộc thời kỳ hoặc địa điểm khác nhau.

### 7.4. Số lượng mục tiêu

Cố gắng thu thập 30–50 hiện vật có thông tin và hình ảnh phù hợp.

Nếu không thể xác minh đủ số lượng, báo cáo số lượng thực tế và các nguyên nhân hạn chế.

Đầu ra: artifacts.json.

## 8. Thu thập dữ liệu thời kỳ lịch sử

Nghiên cứu các giai đoạn lịch sử thực sự liên quan đến khu di tích.

Ví dụ định hướng khảo sát:

- Thời kỳ Đại La.
- Thời Lý.
- Thời Trần.
- Thời Lê.
- Các giai đoạn khác nếu có căn cứ.

Với mỗi thời kỳ, thu thập:

- ID.
- Tên thời kỳ.
- Tên tiếng Anh.
- Mốc thời gian bắt đầu.
- Mốc thời gian kết thúc.
- Mô tả ngắn.
- Bối cảnh lịch sử.
- Đặc điểm văn hóa.
- Đặc điểm kiến trúc.
- Những dấu tích liên quan tại 18 Hoàng Diệu.
- Những hiện vật tiêu biểu.
- Hình ảnh đại diện.
- Màu sắc nhận diện đề xuất cho giao diện.
- Nguồn tham khảo.

Tách biệt thông tin lịch sử chung với những bằng chứng thực sự được ghi nhận tại khu di tích.

Đầu ra: historical-periods.json.

## 9. Thu thập dữ liệu dòng thời gian lịch sử

Xây dựng các sự kiện phù hợp cho giao diện Historical Timeline.

Mỗi sự kiện gồm:

- ID.
- Tiêu đề.
- Năm hoặc khoảng thời gian.
- Thời kỳ liên quan.
- Mô tả ngắn.
- Nội dung chi tiết.
- Hình ảnh.
- Di tích liên quan.
- Hiện vật liên quan.
- Nguồn tham khảo.
- Thứ tự hiển thị.

Có thể bao gồm các sự kiện lịch sử, quá trình phát hiện, nghiên cứu, bảo tồn và phát huy giá trị di sản nếu có nguồn xác nhận.

Mục tiêu đề xuất: 15–25 sự kiện có giá trị giới thiệu.

Không tạo mốc thời gian giả để lấp đầy dòng thời gian.

Đầu ra: timeline-events.json.

## 10. Xây dựng dữ liệu bài viết lịch sử

Nghiên cứu và biên soạn các bài viết dành riêng cho khách du lịch.

Không sao chép nguyên văn bài viết từ các website khác.

Sử dụng nguồn tham khảo để tổng hợp và viết lại bằng ngôn ngữ dễ hiểu, chính xác, phù hợp với đối tượng phổ thông.

### Các nhóm chủ đề

- Giới thiệu tổng quan 18 Hoàng Diệu.
- Lịch sử kinh đô Thăng Long liên quan đến khu di tích.
- Quá trình phát hiện di sản.
- Kiến trúc cung đình.
- Những dấu tích kiến trúc tiêu biểu.
- Nghệ thuật trang trí kiến trúc.
- Đồ gốm qua các thời kỳ.
- Các hiện vật tiêu biểu.
- Ý nghĩa của di sản đối với lịch sử Việt Nam.
- Công tác bảo tồn và phát huy giá trị di sản.
- Hướng dẫn tìm hiểu di sản dành cho khách tham quan.
- Những câu chuyện thú vị được tư liệu lịch sử xác nhận.

### Dữ liệu mỗi bài viết

- ID.
- Slug.
- Tiêu đề.
- Mô tả ngắn.
- Ảnh đại diện.
- Nội dung đầy đủ bằng Markdown hoặc HTML đã được làm sạch.
- Các hình ảnh trong bài.
- Chủ đề.
- Thẻ nội dung.
- Thời kỳ lịch sử.
- Di tích liên quan.
- Hiện vật liên quan.
- Thời gian đọc dự kiến.
- Nguồn tham khảo.
- Trạng thái.
- Cấu hình SEO đề xuất.

Mục tiêu: 12–20 bài viết hoàn chỉnh.

Mỗi bài nên có độ dài phù hợp với khách du lịch, ưu tiên chất lượng và khả năng đọc trên điện thoại.

Đầu ra:

- articles.json.
- articles-content/ chứa nội dung Markdown riêng của từng bài.

## 11. Thu thập dữ liệu thông tin tham quan

Tìm kiếm và xác minh các thông tin thực tế cần thiết cho khách du lịch:

- Địa chỉ.
- Giờ mở cửa.
- Ngày hoạt động.
- Giá vé nếu có.
- Chính sách vé.
- Cách di chuyển đến địa điểm.
- Cổng vào.
- Thông tin liên hệ.
- Website chính thức.
- Quy định tham quan.
- Quy định chụp ảnh.
- Các tiện ích.
- Khả năng tiếp cận.
- Những lưu ý khi tham quan.

Đối với thông tin có thể thay đổi như giá vé, giờ mở cửa và tình trạng mở cửa, cần ghi rõ:

- Ngày xác minh.
- Nguồn chính thức.
- Phạm vi áp dụng.
- Mức độ tin cậy.

Không nhầm lẫn giá vé hoặc giờ mở cửa của toàn bộ Hoàng thành Thăng Long với điều kiện tiếp cận riêng của khu 18 Hoàng Diệu.

Nếu chưa có thông tin xác thực, ghi rõ chưa xác minh và không xuất bản như thông tin chính thức.

Đầu ra: visitor-information.json.

## 12. Xây dựng bộ dữ liệu FAQ

Thu thập và biên soạn các câu hỏi thường gặp của khách du lịch.

Các nhóm câu hỏi:

- Thông tin chung về 18 Hoàng Diệu.
- Lịch sử khu di tích.
- Thời kỳ lịch sử.
- Kiến trúc.
- Hiện vật.
- Những dấu tích khảo cổ.
- Giá trị văn hóa.
- Giờ mở cửa.
- Thông tin tham quan.
- Cách sử dụng website.
- Cách sử dụng bản đồ 3D.
- Cách quét mã QR.

Mỗi bản ghi gồm:

- ID.
- Câu hỏi.
- Câu trả lời.
- Chủ đề.
- Từ khóa.
- Nguồn tham khảo.
- Di tích hoặc hiện vật liên quan.
- Ngôn ngữ.
- Mức độ tin cậy.

Phân biệt câu trả lời về lịch sử với hướng dẫn sử dụng các chức năng dự kiến của website.

Mục tiêu: 40–60 câu hỏi có giá trị thực tế.

Đầu ra: faqs.json.

## 13. Chuẩn bị dữ liệu thuyết minh âm thanh

Hệ thống không có phân hệ quản lý thuyết minh độc lập.

File âm thanh được liên kết trực tiếp với di tích hoặc hiện vật.

### 13.1. Kịch bản thuyết minh

Biên soạn kịch bản thuyết minh cho từng di tích và hiện vật đủ dữ liệu.

Yêu cầu:

- Văn phong tự nhiên.
- Dễ nghe.
- Phù hợp khách du lịch.
- Không quá học thuật.
- Không lặp nguyên văn bài giới thiệu.
- Không bổ sung thông tin lịch sử thiếu căn cứ.
- Thời lượng đề xuất khoảng 60–180 giây đối với di tích và 30–90 giây đối với hiện vật.

Lưu kịch bản thành các file TXT hoặc Markdown riêng biệt.

### 13.2. File âm thanh

Nếu tìm được file âm thanh thuyết minh chính thức có quyền sử dụng phù hợp, thu thập và lưu lại nguồn.

Nếu không có:

- Chuẩn bị kịch bản sẵn sàng cho Text-to-Speech.
- Khảo sát khả năng tạo audio bằng công cụ TTS có sẵn trong môi trường.
- Chỉ tạo file âm thanh khi môi trường và quyền sử dụng cho phép.
- Gắn nhãn rõ audio được tạo bằng TTS.
- Không sử dụng giọng nói giả mạo người thật.

Nếu không thể tạo audio, giữ audio_path là null và đưa vào danh sách công việc còn thiếu.

Không chỉ tạo tên file hoặc đường dẫn giả khi file chưa tồn tại.

Đầu ra:

- narration-scripts.json.
- audio/scripts/.
- audio/generated/.
- audio/official/.
- audio-manifest.json.

## 14. Chuẩn bị hình ảnh và nội dung trang chủ

Thu thập những tài nguyên phù hợp để website có thể hiển thị hoàn chỉnh ngay trong bản demo.

Bao gồm:

- Ảnh hero toàn cảnh.
- Ảnh giới thiệu khu di tích.
- Ảnh banner khám phá bản đồ 3D.
- Ảnh banner khám phá hiện vật.
- Ảnh đại diện các thời kỳ lịch sử.
- Ảnh minh họa các bài viết nổi bật.
- Ảnh cho danh mục.
- Ảnh chia sẻ mạng xã hội nếu phù hợp.

Ưu tiên hình ảnh có độ phân giải tốt và tỷ lệ phù hợp với website.

Chuẩn bị cấu hình:

- Tiêu đề trang chủ.
- Subtitle.
- Nội dung giới thiệu.
- Call to Action.
- Banner.
- Danh sách di tích nổi bật.
- Danh sách hiện vật tiêu biểu.
- Danh sách bài viết nổi bật.
- Thứ tự hiển thị các section.
- Footer.
- Thông tin liên hệ.
- Metadata SEO.

Mục tiêu:

- 3–5 banner hoặc hero assets.
- 4–6 di tích nổi bật nếu có đủ dữ liệu.
- 6–10 hiện vật tiêu biểu.
- 4–6 bài viết nổi bật.

Không sử dụng logo hoặc biểu tượng nhận diện của tổ chức khác như logo chính thức của dự án khi chưa có quyền sử dụng.

Đầu ra:

- homepage.json.
- banners.json.
- website-settings.json.

## 15. Chuẩn bị dữ liệu bản đồ 3D

Kế thừa toàn bộ kết quả từ giai đoạn khảo sát bản đồ 3D trước đó.

Đối chiếu danh mục di tích mới với các đối tượng không gian đã nghiên cứu.

Mục tiêu là tạo liên kết nhất quán giữa nội dung di tích và bản đồ.

Mỗi marker cần có:

- Marker ID.
- Relic ID.
- Tên hiển thị.
- Loại marker.
- Biểu tượng.
- Mô tả ngắn.
- Vị trí địa lý nếu có.
- Vị trí tương đối trên mặt bằng.
- Tọa độ X, Y, Z nếu mô hình đã có hệ tọa độ xác định.
- ID đối tượng hoặc mesh nếu có.
- Góc nhìn camera đề xuất.
- Đường dẫn tới trang chi tiết.
- Nguồn xác định vị trí.
- Mức độ tin cậy.
- Trạng thái.

Nếu mô hình 3D chưa được xây dựng, chỉ chuẩn bị những vị trí đã xác minh hoặc vị trí tương đối có căn cứ.

Không bịa đặt tọa độ X, Y, Z.

Tạo mapping để sau này có thể cập nhật tọa độ marker khi mô hình GLB hoàn thành.

Đầu ra:

- map-markers.json.
- spatial-content-mapping.json.
- 3d-content-integration.md.

## 16. Chuẩn bị dữ liệu QR Code

Mỗi di tích và hiện vật cần có một định danh QR ổn định.

Ví dụ cấu trúc:

- /qr/DT001.
- /qr/HV001.

Mỗi bản ghi gồm:

- QR ID.
- Mã QR.
- Loại đối tượng.
- ID đối tượng liên kết.
- Slug đối tượng.
- Đường dẫn tương đối.
- Trạng thái.
- Đường dẫn file QR nếu đã tạo.

Có thể viết script sinh QR Code hàng loạt.

Nếu domain chính thức chưa được cấu hình, sử dụng biến môi trường BASE_URL trong script.

Không tự giả định domain sản xuất.

Nếu sinh mã QR cho localhost hoặc môi trường thử nghiệm, ghi rõ đó là QR demo và cần tạo lại khi thay đổi domain.

Đầu ra:

- qr-codes.json.
- qr-generation-script.
- qr-assets/ nếu đã có môi trường đích phù hợp.

## 17. Xây dựng cơ sở tri thức cho trợ lý AI

Đây là một nhiệm vụ trọng tâm của giai đoạn nghiên cứu.

### 17.1. Thu thập nguồn tri thức

Tìm kiếm các tài liệu liên quan trực tiếp đến 18 Hoàng Diệu:

- Báo cáo nghiên cứu.
- Tài liệu khảo cổ công khai.
- Bài báo khoa học.
- Tài liệu lịch sử.
- Tài liệu giới thiệu di sản.
- Tài liệu kiến trúc.
- Tư liệu hiện vật.
- Thông tin từ cơ quan quản lý.
- Tài liệu UNESCO có liên quan.
- Thông tin tham quan đã xác minh.

Chỉ tải tài liệu khi được phép.

Nếu không thể tải hoặc không có quyền sử dụng toàn văn, lưu metadata, liên kết và thông tin tóm tắt phù hợp.

### 17.2. Tạo nguồn tri thức từ CMS

Chuyển dữ liệu nội dung đã xác minh thành các tài liệu tri thức có cấu trúc:

- Tổng quan 18 Hoàng Diệu.
- Từng di tích.
- Từng hiện vật.
- Từng thời kỳ lịch sử.
- Các câu chuyện lịch sử.
- FAQ.
- Thông tin tham quan.

Giữ nguyên liên kết giữa nội dung và ID đối tượng trong CMS.

Không đưa các trường dữ liệu chưa xác minh vào nguồn tri thức chính thức.

### 17.3. Chuẩn hóa tài liệu RAG

Mỗi tài liệu cần có:

- Document ID.
- Tiêu đề.
- Loại tài liệu.
- Nội dung.
- Nguồn.
- Tác giả hoặc tổ chức.
- Ngày xuất bản.
- Ngày truy cập.
- Ngôn ngữ.
- Chủ đề.
- Đối tượng liên quan.
- Phạm vi sử dụng.
- Giấy phép.
- Mức độ tin cậy.
- Checksum nếu có file cục bộ.

Chuẩn bị tài liệu dạng Markdown, TXT hoặc JSONL phù hợp để ingest vào hệ thống RAG.

Có thể chuẩn bị bản chunking mẫu với metadata và tham chiếu vị trí nguồn, nhưng chưa cần tạo embedding nếu hệ thống AI chưa được cấu hình.

### 17.4. Bộ câu hỏi đánh giá AI

Tạo bộ câu hỏi kiểm thử bao gồm:

- Câu hỏi lịch sử đơn giản.
- Câu hỏi chuyên sâu.
- Câu hỏi về hiện vật.
- Câu hỏi về di tích.
- Câu hỏi theo ngữ cảnh của trang hiện tại.
- Câu hỏi so sánh.
- Câu hỏi bằng tiếng Anh.
- Câu hỏi chứa giả định lịch sử sai.
- Câu hỏi không có dữ liệu trả lời.
- Câu hỏi ngoài phạm vi.

Mỗi test case gồm:

- Question.
- Expected Answer.
- Expected Sources.
- Related Entity IDs.
- Expected Behavior.
- Difficulty.
- Category.

Mục tiêu đề xuất: 60–100 test case.

Đối với câu hỏi không có đủ dữ liệu, kết quả mong đợi phải là thông báo thiếu căn cứ, không phải câu trả lời do AI tự suy diễn.

Đầu ra:

- knowledge-documents.json.
- knowledge-base/.
- rag-ingestion.jsonl.
- ai-evaluation-dataset.json.

## 18. Chuẩn bị dữ liệu danh mục và tìm kiếm

Tạo các danh mục phù hợp với dữ liệu thực tế đã thu thập:

- Thời kỳ lịch sử.
- Loại di tích.
- Loại hiện vật.
- Chất liệu.
- Chủ đề bài viết.
- Loại tài nguyên.
- Thẻ nội dung.

Mỗi danh mục có:

- ID.
- Tên.
- Slug.
- Mô tả.
- Thứ tự hiển thị.
- Ảnh hoặc biểu tượng nếu cần.
- Trạng thái.

Chuẩn bị thêm:

- Từ khóa tìm kiếm tiếng Việt.
- Từ khóa không dấu.
- Tên gọi khác có căn cứ.
- Từ đồng nghĩa.
- Tên tiếng Anh nếu có.
- Các nhóm nội dung liên quan.

Không tự tạo tên gọi lịch sử không có nguồn.

Đầu ra:

- categories.json.
- tags.json.
- search-dictionary.json.

## 19. Chuẩn bị dữ liệu quản trị và thống kê demo

Ngoài dữ liệu di sản thực tế, hệ thống cần dữ liệu giả lập để trình diễn các chức năng vận hành.

Đây là nhóm dữ liệu được phép tổng hợp nhân tạo nhưng phải phân biệt rõ với dữ liệu di sản.

### Tài khoản quản trị

Chuẩn bị các vai trò:

- Admin.
- Content Editor.
- Các vai trò khác nếu đặc tả dự án yêu cầu.

Tạo cấu hình seed cho tài khoản demo, sử dụng mật khẩu được truyền qua biến môi trường hoặc tạo khi chạy script.

Không lưu mật khẩu thật hoặc bí mật trong repository.

### Dữ liệu phản hồi

Tạo các phản hồi giả lập phù hợp:

- Góp ý giao diện.
- Báo lỗi hình ảnh.
- Báo lỗi QR.
- Góp ý nội dung.
- Phản hồi trải nghiệm bản đồ 3D.
- Phản hồi trợ lý AI.

Mục tiêu: 20–30 phản hồi với nhiều trạng thái xử lý.

### Dữ liệu thống kê

Tạo dữ liệu giả lập cho 30–90 ngày:

- Lượt truy cập website.
- Lượt xem di tích.
- Lượt xem hiện vật.
- Lượt quét QR.
- Lượt sử dụng bản đồ 3D.
- Lượt click marker.
- Lượt phát audio.
- Lượt tìm kiếm.
- Lượt hỏi AI.
- Phản hồi AI.

Dữ liệu phải có phân bố hợp lý và liên kết với các ID nội dung thực tế.

### Nhật ký hoạt động

Tạo các sự kiện giả lập:

- Thêm di tích.
- Cập nhật hiện vật.
- Upload hình ảnh.
- Xuất bản bài viết.
- Tạo mã QR.
- Cập nhật bản đồ.
- Bổ sung cơ sở tri thức.
- Xử lý phản hồi.

### Lịch sử AI

Chuẩn bị các phiên hỏi đáp demo để trình diễn giao diện quản trị AI.

Các câu trả lời về lịch sử phải dựa trên dữ liệu đã xác minh, kể cả khi phiên hội thoại là giả lập.

Tất cả dữ liệu giả lập cần có cờ is_mock hoặc metadata tương đương.

Đầu ra:

- demo-admins.json.
- demo-roles.json.
- demo-feedbacks.json.
- demo-analytics-events.json.
- demo-audit-logs.json.
- demo-ai-sessions.json.

Không sử dụng dữ liệu cá nhân thật.

## 20. Quy trình quản lý hình ảnh và tài nguyên

Với mỗi tài nguyên, cần ghi nhận:

- Asset ID.
- Tên file.
- Loại tài nguyên.
- URL gốc.
- URL trang chứa tài nguyên.
- Tác giả.
- Tổ chức sở hữu.
- Giấy phép.
- Ngày truy cập.
- Nội dung mô tả.
- Alt text.
- Caption.
- Chiều rộng.
- Chiều cao.
- Dung lượng.
- MIME type.
- Checksum.
- Entity IDs liên quan.
- Đường dẫn file cục bộ.
- Quyền sử dụng.

Phân loại tài nguyên:

- REUSABLE: Có căn cứ cho phép tái sử dụng theo điều kiện xác định.
- REFERENCE_ONLY: Chỉ sử dụng để tham khảo.
- PERMISSION_REQUIRED: Cần xin phép trước khi công khai.
- UNKNOWN: Chưa xác định được quyền sử dụng.

Chỉ đưa tài nguyên đủ quyền sử dụng vào bộ dữ liệu có thể xuất bản.

Không hotlink hình ảnh từ website khác làm phương án mặc định.

Không vượt qua paywall, cơ chế xác thực, giới hạn tải xuống hoặc các biện pháp hạn chế truy cập.

### Xử lý hình ảnh

Khi có quyền xử lý:

- Giữ nguyên file gốc.
- Tạo phiên bản WebP phù hợp cho website.
- Tạo thumbnail.
- Tối ưu dung lượng.
- Giữ tỷ lệ hình ảnh.
- Không xóa watermark.
- Không thay đổi nội dung lịch sử của hình ảnh.
- Loại bỏ file hỏng.
- Kiểm tra ảnh trùng lặp bằng checksum hoặc perceptual hash.

### Quy tắc đặt tên

Sử dụng tên file có cấu trúc thống nhất, ví dụ:

- relic-DT001-cover.webp.
- relic-DT001-gallery-01.webp.
- artifact-HV001-cover.webp.
- artifact-HV001-detail-01.webp.
- period-PERIOD001-cover.webp.
- article-ART001-cover.webp.
- banner-BN001.webp.

Không ghi đè file gốc khi tạo bản tối ưu.

## 21. Nguồn dữ liệu và xác minh

Ưu tiên:

1. Cơ quan quản lý khu di sản.
2. Nguồn chính thức về Hoàng thành Thăng Long.
3. Các cơ quan nghiên cứu khảo cổ và lịch sử.
4. UNESCO.
5. Công trình nghiên cứu khoa học.
6. Bảo tàng và tổ chức văn hóa.
7. Báo chí chính thống.
8. Wikimedia Commons và kho dữ liệu mở.
9. Nguồn hình ảnh và video cộng đồng có thể xác minh.

Tìm kiếm bằng cả tiếng Việt và tiếng Anh.

Thực hiện tìm kiếm theo từng đối tượng thay vì chỉ tìm kiếm chung về 18 Hoàng Diệu.

Mỗi thông tin lịch sử quan trọng cần có nguồn tham khảo cụ thể.

Phân loại độ tin cậy:

- VERIFIED.
- CORROBORATED.
- ESTIMATED.
- UNKNOWN.

Phân biệt loại dữ liệu:

- FACTUAL: Dữ liệu thực tế có căn cứ.
- DERIVED: Nội dung tổng hợp hoặc biên soạn từ nguồn.
- ESTIMATED: Dữ liệu ước lượng.
- SYNTHETIC: Dữ liệu giả lập phục vụ demo.

Không sử dụng số lượng mục tiêu làm lý do để bịa đặt dữ liệu.

## 22. Mục tiêu số lượng dữ liệu

Sử dụng bảng sau để lập kế hoạch thu thập:

| Nhóm dữ liệu | Mục tiêu đề xuất |
|---|---:|
| Hồ sơ tổng quan địa điểm | 1 |
| Di tích | 10–20 |
| Hiện vật | 30–50 |
| Thời kỳ lịch sử | Theo dữ liệu xác minh |
| Sự kiện lịch sử | 15–25 |
| Bài viết | 12–20 |
| Hình ảnh tổng quan | 15–30 |
| Hình ảnh di tích | 30–80 |
| Hình ảnh hiện vật | 60–150 |
| Banner | 3–5 |
| FAQ | 40–60 |
| Marker bản đồ | Theo số di tích xác định được vị trí |
| QR Code | 1 mã cho mỗi di tích và hiện vật |
| Kịch bản thuyết minh | Theo số đối tượng đủ dữ liệu |
| Tài liệu nguồn cho AI | 10–30 nếu có nguồn phù hợp |
| Tài liệu tri thức CMS | Theo dữ liệu nội dung |
| Test case AI | 60–100 |
| Phản hồi demo | 20–30 |
| Phiên hỏi đáp demo | 20–30 |
| Thống kê demo | 30–90 ngày |
| Nhật ký hoạt động demo | 50–100 |

Đây là mục tiêu thu thập, không phải số liệu thực tế đã được xác nhận.

Nếu không đạt mục tiêu, ghi rõ số lượng thu thập được, nguyên nhân và dữ liệu cần bổ sung.

## 23. Cấu trúc thư mục đầu ra

Tạo một thư mục nghiên cứu mới và giữ độc lập với kết quả khảo sát bản đồ 3D trước đó.

```text
research/
└── heritage-content/
    ├── README.md
    ├── research-plan.md
    ├── research-log.md
    ├── collection-progress.json
    │
    ├── sources/
    │   ├── sources.json
    │   ├── sources.csv
    │   ├── source-verification.md
    │   └── licensing-report.md
    │
    ├── raw/
    │   ├── images/
    │   ├── documents/
    │   ├── web-references/
    │   └── audio/
    │
    ├── processed/
    │   ├── images/
    │   │   ├── site/
    │   │   ├── relics/
    │   │   ├── artifacts/
    │   │   ├── historical-periods/
    │   │   ├── articles/
    │   │   ├── banners/
    │   │   └── thumbnails/
    │   ├── audio/
    │   │   ├── scripts/
    │   │   ├── generated/
    │   │   └── official/
    │   ├── articles-content/
    │   └── knowledge-base/
    │
    ├── datasets/
    │   ├── site-profile.json
    │   ├── relics.json
    │   ├── artifacts.json
    │   ├── historical-periods.json
    │   ├── timeline-events.json
    │   ├── articles.json
    │   ├── categories.json
    │   ├── tags.json
    │   ├── media-assets.json
    │   ├── media-relations.json
    │   ├── narration-scripts.json
    │   ├── audio-manifest.json
    │   ├── visitor-information.json
    │   ├── faqs.json
    │   ├── homepage.json
    │   ├── banners.json
    │   ├── website-settings.json
    │   ├── map-markers.json
    │   ├── spatial-content-mapping.json
    │   ├── qr-codes.json
    │   ├── knowledge-documents.json
    │   ├── rag-ingestion.jsonl
    │   ├── ai-evaluation-dataset.json
    │   └── search-dictionary.json
    │
    ├── demo-only/
    │   ├── demo-admins.json
    │   ├── demo-roles.json
    │   ├── demo-feedbacks.json
    │   ├── demo-analytics-events.json
    │   ├── demo-audit-logs.json
    │   └── demo-ai-sessions.json
    │
    ├── schemas/
    │   ├── relic.schema.json
    │   ├── artifact.schema.json
    │   ├── article.schema.json
    │   ├── media-asset.schema.json
    │   ├── source.schema.json
    │   └── other-schemas/
    │
    ├── scripts/
    │   ├── collection/
    │   ├── image-processing/
    │   ├── dataset-validation/
    │   ├── qr-generation/
    │   └── seed-preparation/
    │
    ├── reports/
    │   ├── research-report.md
    │   ├── dataset-coverage.md
    │   ├── missing-data.md
    │   ├── data-quality-report.md
    │   ├── image-coverage.md
    │   ├── relationship-report.md
    │   ├── 3d-content-integration.md
    │   ├── knowledge-base-report.md
    │   └── feature-data-matrix.md
    │
    └── deliverables/
        ├── demo-dataset.json
        ├── publishable-dataset.json
        ├── asset-manifest.json
        ├── seed-manifest.json
        ├── import-guide.md
        └── final-report.md
```

Có thể điều chỉnh cấu trúc thư mục để phù hợp với repository hiện tại nhưng phải đảm bảo phân tách rõ dữ liệu gốc, dữ liệu đã xử lý và dữ liệu giả lập.

## 24. Chuẩn hóa cấu trúc bản ghi

Nếu dự án đã có schema, sử dụng schema thực tế.

Nếu chưa có, chuẩn bị JSON Schema trung lập, không phụ thuộc vào ORM hoặc database cụ thể.

Mọi bản ghi nội dung cần có các thuộc tính chung khi phù hợp:

- id.
- code.
- slug.
- name hoặc title.
- summary.
- description.
- language.
- status.
- source_ids.
- media_ids.
- confidence.
- data_type.
- created_at.
- updated_at.
- metadata.

Quy tắc:

- ID ổn định.
- Không trùng slug.
- UTF-8.
- Ngày theo ISO 8601 khi có ngày xác định.
- Dữ liệu lịch sử không xác định ngày chính xác phải hỗ trợ khoảng thời gian hoặc mô tả niên đại.
- Trường không xác định sử dụng null.
- Không sử dụng chuỗi rỗng để che giấu dữ liệu thiếu.
- Không sử dụng URL hoặc đường dẫn file giả.
- Không gán trạng thái đã xuất bản cho dữ liệu chưa đủ căn cứ hoặc quyền sử dụng.

## 25. Kiểm tra tính nhất quán quan hệ dữ liệu

Kiểm tra toàn bộ quan hệ:

- Di tích → hiện vật.
- Di tích → thời kỳ lịch sử.
- Di tích → hình ảnh.
- Di tích → audio.
- Di tích → marker bản đồ.
- Di tích → QR.
- Hiện vật → thời kỳ.
- Hiện vật → chất liệu.
- Hiện vật → hình ảnh.
- Hiện vật → di tích.
- Hiện vật → QR.
- Bài viết → di tích.
- Bài viết → hiện vật.
- Bài viết → thời kỳ.
- FAQ → nguồn tri thức.
- Tài liệu AI → nguồn tham khảo.
- Banner → nội dung liên kết.
- Thống kê demo → đối tượng được tương tác.

Không để xuất hiện dangling references.

Mọi ID được tham chiếu phải tồn tại trong dataset tương ứng.

Nếu quan hệ giữa hai đối tượng chưa được xác minh về mặt lịch sử hoặc không gian, không tạo quan hệ thực tế chỉ nhằm mục đích làm đẹp bản demo.

Có thể xây dựng quan hệ giả lập riêng trong demo-only nếu cần kiểm thử chức năng, nhưng không được đưa vào dataset nội dung công khai.

## 26. Kiểm tra độ bao phủ theo từng chức năng

Tạo feature-data-matrix.md.

Đối chiếu mọi chức năng được mô tả trong tài liệu dự án với dataset tương ứng.

Với mỗi chức năng, ghi nhận:

- Tên chức năng.
- Dữ liệu cần thiết.
- Dataset cung cấp.
- Số bản ghi hiện có.
- Số tài nguyên tương ứng.
- Tỷ lệ hoàn thành.
- Tình trạng xác minh.
- Tình trạng quyền sử dụng.
- Dữ liệu còn thiếu.
- Khả năng trình diễn.

Ví dụ cần kiểm tra:

- Dashboard có đủ dữ liệu biểu đồ hay chưa.
- Danh sách di tích có đủ dữ liệu cho tìm kiếm và bộ lọc hay chưa.
- Trang chi tiết di tích có đủ hình ảnh và nội dung hay chưa.
- Danh sách hiện vật có đủ nhóm phân loại hay chưa.
- Trang chi tiết hiện vật có bộ ảnh hay chưa.
- Bản đồ 3D có đủ mapping marker hay chưa.
- QR có đích đến hợp lệ hay chưa.
- Audio có file thực tế hoặc trạng thái chưa sẵn sàng hay chưa.
- Trang chủ có đủ banner và nội dung nổi bật hay chưa.
- AI có đủ nguồn tri thức và test case hay chưa.
- Trang quản trị phản hồi có nhiều trạng thái dữ liệu hay chưa.
- Nhật ký hoạt động có đủ loại sự kiện hay chưa.

Phân loại mức độ sẵn sàng:

- READY.
- PARTIAL.
- BLOCKED.
- NOT_APPLICABLE.

Không đánh dấu READY nếu dữ liệu bắt buộc còn thiếu.

## 27. Chuẩn bị dữ liệu seed và import

Bộ dữ liệu cuối cùng phải có khả năng tích hợp với dự án sau này.

Tạo:

- Demo dataset tổng hợp.
- Dataset chỉ chứa nội dung đủ điều kiện xuất bản.
- Asset manifest.
- Seed manifest.
- Hướng dẫn import.
- Script kiểm tra schema.
- Script kiểm tra foreign references.
- Script kiểm tra sự tồn tại của file.
- Script phát hiện dữ liệu trùng lặp.
- Báo cáo kết quả validation.

Đề xuất thứ tự import theo quan hệ dữ liệu, tối thiểu gồm:

1. Danh mục và thời kỳ lịch sử.
2. Tài nguyên.
3. Di tích.
4. Hiện vật.
5. Quan hệ di tích – hiện vật.
6. Bài viết và sự kiện lịch sử.
7. Marker bản đồ.
8. QR.
9. Nội dung website.
10. Cơ sở tri thức.
11. Dữ liệu vận hành demo.

Nếu dự án chưa có database hoặc ORM chính thức, không tự tạo database production.

Chỉ chuẩn bị dữ liệu trung lập và script chuyển đổi khi cần.

Các script phải có khả năng chạy lại, tránh tạo bản ghi trùng lặp.

## 28. Phương pháp thực hiện

Chia công việc thành các giai đoạn:

### Phase A — Audit

- Đọc tài liệu hiện có.
- Kiểm kê dữ liệu đã thu thập.
- Xác định các chức năng chưa có dữ liệu.
- Xây dựng kế hoạch tìm kiếm.

### Phase B — Discovery

- Xác định các di tích.
- Xác định hiện vật.
- Xác định thời kỳ.
- Xác định nguồn chính thức.
- Lập danh mục đối tượng cần nghiên cứu.

### Phase C — Collection

- Thu thập thông tin từng đối tượng.
- Thu thập hình ảnh.
- Thu thập tài liệu.
- Lưu metadata và nguồn.
- Tải tài nguyên được phép sử dụng.

### Phase D — Content Preparation

- Chuẩn hóa thông tin.
- Biên soạn nội dung giới thiệu.
- Viết bài viết lịch sử.
- Chuẩn bị kịch bản thuyết minh.
- Chuẩn bị FAQ.
- Chuẩn bị bản dịch nếu phù hợp.

### Phase E — Relationship Mapping

- Liên kết di tích và hiện vật.
- Liên kết thời kỳ.
- Liên kết hình ảnh.
- Liên kết bản đồ.
- Liên kết tài liệu.
- Chuẩn bị QR.

### Phase F — AI Knowledge Preparation

- Xây dựng tài liệu tri thức.
- Chuẩn hóa dữ liệu RAG.
- Tạo bộ câu hỏi đánh giá AI.

### Phase G — Demo Data Preparation

- Tạo dữ liệu thống kê.
- Tạo phản hồi giả lập.
- Tạo nhật ký.
- Tạo phiên hỏi đáp demo.

### Phase H — Validation & Delivery

- Kiểm tra schema.
- Kiểm tra quan hệ.
- Kiểm tra file.
- Kiểm tra nguồn.
- Kiểm tra quyền sử dụng.
- Kiểm tra độ bao phủ chức năng.
- Xuất bộ dữ liệu cuối cùng.

## 29. Yêu cầu tự động hóa

Nếu môi trường Codex hỗ trợ nhiều agent hoặc các tác vụ song song, có thể phân chia thành:

- Agent 1: Di tích.
- Agent 2: Hiện vật.
- Agent 3: Hình ảnh và media.
- Agent 4: Lịch sử và bài viết.
- Agent 5: Thông tin tham quan và FAQ.
- Agent 6: Cơ sở tri thức AI.
- Agent 7: Liên kết dữ liệu bản đồ.
- Agent 8: Chuẩn hóa và kiểm tra dataset.

Cần có một quy trình tổng hợp cuối cùng để:

- Thống nhất ID.
- Loại bỏ dữ liệu trùng.
- Kiểm tra mâu thuẫn.
- Chuẩn hóa cấu trúc.
- Kiểm tra nguồn.
- Kiểm tra quan hệ.

Nếu không có khả năng chạy nhiều agent, thực hiện tuần tự.

Có thể sử dụng Python, HTTP client, browser automation, công cụ tìm kiếm, trình xử lý tài liệu và công cụ phân tích hình ảnh trong phạm vi được phép.

Không tự ý cài đặt công cụ toàn hệ thống hoặc thay đổi hạ tầng hiện tại.

## 30. Quản lý tiến độ và khả năng tiếp tục

Tạo collection-progress.json để lưu trạng thái từng nhóm dữ liệu.

Cần ghi nhận:

- Mục tiêu.
- Số lượng đã phát hiện.
- Số lượng đã thu thập.
- Số lượng đã xác minh.
- Số lượng đủ quyền sử dụng.
- Số lượng thiếu hình ảnh.
- Số lượng thiếu nguồn.
- Trạng thái.
- Công việc tiếp theo.

Sau mỗi nhóm nghiên cứu, cập nhật research-log.md và collection-progress.json.

Lưu kết quả từng bước vào file thực tế.

Đảm bảo nếu phiên Codex kết thúc hoặc context bị rút gọn, phiên tiếp theo có thể đọc các file tiến độ và tiếp tục mà không phải nghiên cứu lại từ đầu.

Không chỉ giữ kết quả trong hội thoại.

## 31. Quy tắc bắt buộc

- Không bịa đặt dữ liệu lịch sử.
- Không bịa đặt hiện vật.
- Không bịa đặt địa điểm.
- Không bịa đặt nguồn tham khảo.
- Không bịa đặt hình ảnh.
- Không tạo đường dẫn tới file không tồn tại.
- Không nhầm lẫn hiện vật từ địa điểm khác.
- Không nhầm lẫn dữ liệu của toàn bộ Hoàng thành Thăng Long với dữ liệu riêng của 18 Hoàng Diệu.
- Không sử dụng hình ảnh AI như bằng chứng lịch sử.
- Không bỏ qua điều kiện bản quyền.
- Không sao chép nguyên văn các bài viết có bản quyền.
- Không đưa tài liệu không được phép sử dụng vào cơ sở tri thức công khai.
- Không lưu dữ liệu cá nhân thật trong dữ liệu demo.
- Không đưa dữ liệu giả lập vào nội dung di sản đã xác minh.
- Không báo cáo đã tải file nếu chỉ lưu URL.
- Không báo cáo đã hoàn thành một chức năng nếu dữ liệu thực tế chưa đáp ứng yêu cầu.

Nếu thiếu công cụ hoặc quyền truy cập, ghi rõ hạn chế, tiếp tục những phần khả thi và lưu các mục cần bổ sung.

## 32. Phạm vi thực hiện trong giai đoạn này

Được phép:

- Nghiên cứu.
- Tìm kiếm nguồn.
- Thu thập dữ liệu.
- Tải tài nguyên được phép.
- Phân tích tài liệu.
- Biên soạn nội dung.
- Chuẩn hóa hình ảnh.
- Tạo dataset.
- Tạo JSON Schema.
- Viết script hỗ trợ.
- Chuẩn bị dữ liệu seed.
- Kiểm tra dữ liệu.
- Chuẩn bị nguồn tri thức AI.

Chưa thực hiện:

- Xây dựng frontend.
- Xây dựng backend.
- Thay đổi database production.
- Triển khai website.
- Xây dựng mô hình 3D chính thức.
- Thay đổi kiến trúc phần mềm đã thống nhất.

## 33. Tiêu chí hoàn thành

Nhiệm vụ được xem là hoàn thành khi:

- Đã khảo sát tất cả nhóm dữ liệu của dự án.
- Có dataset tương ứng với từng chức năng.
- Có nguồn tham khảo cho thông tin lịch sử.
- Có hình ảnh phù hợp cho các nội dung chính trong phạm vi quyền sử dụng.
- Có metadata và tình trạng bản quyền.
- Có dữ liệu di tích và hiện vật đủ chi tiết.
- Có nội dung trang chủ.
- Có bài viết lịch sử.
- Có thông tin tham quan.
- Có FAQ.
- Có kịch bản thuyết minh.
- Có mapping dữ liệu với bản đồ 3D.
- Có cấu hình QR.
- Có cơ sở tri thức AI.
- Có bộ đánh giá AI.
- Có dữ liệu vận hành giả lập.
- Các JSON vượt qua kiểm tra schema.
- Không có tham chiếu ID không tồn tại.
- Không có đường dẫn file cục bộ giả.
- Có hướng dẫn import.
- Có báo cáo rõ những dữ liệu chưa thu thập được.

## 34. Báo cáo bàn giao cuối cùng

Báo cáo cần trình bày:

1. Tổng số nguồn đã khảo sát.
2. Tổng số nguồn đã xác minh.
3. Số lượng di tích.
4. Số lượng hiện vật.
5. Số lượng hình ảnh.
6. Số lượng tài liệu.
7. Số lượng bài viết.
8. Số lượng FAQ.
9. Số lượng kịch bản và file audio thực tế.
10. Số lượng marker bản đồ.
11. Số lượng QR.
12. Số lượng tài liệu tri thức AI.
13. Số lượng test case AI.
14. Dung lượng kho tài nguyên.
15. Độ bao phủ dữ liệu theo từng chức năng.
16. Kết quả kiểm tra schema và quan hệ.
17. Danh sách dữ liệu được phép xuất bản.
18. Danh sách dữ liệu chỉ dùng tham khảo.
19. Danh sách dữ liệu còn thiếu.
20. Những giới hạn và rủi ro.
21. Hướng dẫn sử dụng bộ dataset trong quá trình phát triển dự án.

Tạo bảng tổng hợp so sánh Target, Collected, Verified, Publishable và Missing cho từng nhóm dữ liệu.

## 35. Bắt đầu thực hiện

Hãy bắt đầu bằng việc đọc repository và toàn bộ kết quả nghiên cứu trước đó.

Sau đó lập kế hoạch, xác định nguồn dữ liệu, tiến hành khảo sát theo từng nhóm chức năng và lưu kết quả trực tiếp vào workspace.

Không chỉ trả về kế hoạch hoặc hướng dẫn nghiên cứu.

Không dừng lại sau khi tìm được một vài nguồn dữ liệu.

Chủ động thực hiện toàn bộ quá trình thu thập, xác minh, tổ chức, chuẩn hóa và kiểm thử dataset trong phạm vi công cụ cho phép.

Ưu tiên tạo ra một bộ dữ liệu demo có thể sử dụng thực tế, có chất lượng, nhất quán và đủ độ bao phủ cho toàn bộ hệ thống 18 Hoàng Diệu – Di sản trong không gian số.