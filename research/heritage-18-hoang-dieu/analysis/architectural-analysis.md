# Phân tích kiến trúc

UNESCO/ICOMOS khảo sát 7/7/2023 ghi nhận hai mái che tạm và lối đi trên cao. Ảnh Isabell Schulz 2018 cho thấy cột đứng kim loại sẫm, giàn thanh chéo, tấm mái xanh lam và dải sáng, một số trụ màu trắng (công năng chưa rõ), nền đất/gạch, lan can tối. [DOC-04](https://whc.unesco.org/document/206229#page=26), [IMG-01](https://www.flickr.com/photos/isapisa/44506687740/).

| Thành phần | Thông tin có căn cứ | Cần khảo sát |
|---|---|---|
| Mái A/B | Footprint 4.846,9/5.702,5 m², MBR 141,5×38,5/147,1×51,2 m (ESTIMATED); quan hệ song song | Chiều cao mép/đỉnh, độ dốc, vật liệu tấm, số nhịp |
| Cột và giàn | Thanh cột sẫm, giàn chéo dưới mái theo IMG-01 | Vị trí chân cột, tiết diện, bản vẽ cấu kiện, loại trụ trắng |
| Sàn cao | Centerline bridge/layer=1; ảnh và report cho thấy lối quan sát | Cao độ và bề rộng sàn, bậc, vật liệu chống trượt |
| Lan can, tường | Ảnh IMG-01 lan can sẫm; OSM wall line | Kích thước, cấu tạo, màu hiện tại |
| Kiến trúc phụ | 11 polygon building thường (gồm D) | Tên, chức năng, 4 mặt, dáng mái, chiều cao |
| Cổng số 18 | Địa chỉ vào chính thức, node OSM ứng viên | Mặt trước/sau, profile, màu, khoảng mở, biển tên |

Số đo chiều cao thực tế UNKNOWN. Mức 5 m xuất hiện trong đồ án quy hoạch là giới hạn thiết kế, không dùng làm cao độ thực của mái tạm.

## Dấu tích khảo cổ

| Đối tượng | Dữ liệu lịch sử có nguồn | Cách dựng |
|---|---|---|
| Nhiều gian bắc A | DOC-01: dài hơn 70 m, rộng 18 m, 40 móng sỏi thành 10 hàng × 4, 9 gian Lý–Trần | Kiểm tra tỷ lệ tổng, lấy lưới hố được georef và mặt cắt; không tự gán tọa độ từng móng |
| Nam A | Hai đơn nguyên có chân tảng đá hoa sen, sân, thềm gạch | Mesh theo ranh nền còn lộ |
| B16 | Chân tảng kiến trúc Trần, đường kính cột khoảng 52 cm | Không đồng nhất kích thước cột và chân tảng; ảnh/đo riêng |
| C3 | Móng lớn vuông, sỏi/gạch, cọc gỗ | Chỉ nội dung nếu phần dấu tích hiện nay chưa xác minh |
| D4–D6 | Nền Lý–Trần gần 450 m², 7 gian (5 gian 2 chái), chồng nhiều lớp | Cần polygon hố và xác minh tiếp cận |
| Giếng Trần | UNESCO p.27 chụp vành phiến đá, thành giếng tròn gạch nâu đỏ, nước, biển XIII–XIV. DOC-19/20 nêu sâu 2,4 m, gạch xương cá (CORROBORATED) | Geometry vòng gạch, vành đá; cần đo đường kính, cao độ miệng, độ sâu hiện thấy; marker chưa định vị |
| Giếng Đại La | DOC-16 ghi dấu tích hệ giếng lớp sớm | Từng giếng phải có vị trí và ảnh xác minh |
| Rãnh, nền, tường gạch | Tư liệu khảo cổ và IMG-01 | Tạo mesh mép nền, phân lớp đất/gạch; tránh phỏng dựng phần đã mất |
| Lapidarium | DOC-04 trước lối vào, IMG-02 nhiều chân tảng 2010 | Đá hình bất quy tắc, sỏi, vị trí từng khối chờ ảnh mới |
| Thuyền cổ | DOC-13 phát hiện 2006; DOC-04 2023 ghi bảo tồn tại chỗ dưới lớp phủ | Chỉ nội dung diễn giải, không mô hình thuyền hiện lộ |
| Cống nước thời Lý, hồ Trần | DOC-19, IMG-18/19 có caption xác định tên | Tạo lớp dấu tích sau định vị; hồ Trần không mặc nhiên là dải nước giữa A/B |
| Mô hình khung nhà 13 gian | DOC-20 nêu mô hình cột/khung tại phần trong A/B, diện tích kiến trúc lịch sử khoảng 565 m² | Chụp và đo cấu tạo mô hình trưng bày thực tế, không gán chiều cao cột từ số diện tích lịch sử |

Nguồn [DOC-01](https://hoangthanhthanglong.vn/di-tich-khao-co-hoc-18-hoang-dieu/), [DOC-16](https://hoangthanhthanglong.vn/tang-van-hoa-thoi-tien-thang-long/), [DOC-13](https://www.sggp.org.vn/phat-hien-giua-hoang-thanh-mot-con-thuyen-co-post170748.html), [DOC-04](https://whc.unesco.org/document/206229#page=26).

Nguồn đối chiếu về giếng và mô hình trưng bày [DOC-19](https://www.vietnam.vn/anh-can-canh-bau-vat-ngan-nam-tuoi-tai-khu-khao-co-hoang-thanh-thang-long), [DOC-20](https://danviet.vn/hinh-anh-quy-ve-hien-vat-tai-khu-khao-co-hoang-thanh-thang-long-20230504105827862-d1091537.html); ảnh đăng 2023, bản đăng lại 2025 không phải ngày chụp mới.

## Vật liệu tham chiếu

| Nhóm | Màu/kiểu quan sát | PBR mục tiêu đề xuất |
|---|---|---|
| Gạch khảo cổ | Đỏ nâu, nâu xám, mạch không đều | Roughness 0,75–0,95, metalness 0; variation albedo |
| Đất/sỏi | Nâu be, xám, thô, mép hố gồ ghề | Roughness 0,85–1; geometry cho rìa |
| Chân tảng | Đá xám/nâu, cạnh mòn | Roughness 0,65–0,9 |
| Khung và lan can | Sẫm, có lớp sơn | Roughness 0,4–0,7; kiểm tra specular |
| Tấm mái | Lam và trắng/sáng trong ảnh 2018 | Material mái riêng, double side nếu cần; giản hóa truyền sáng |
| Mặt đường | Paving stones, asphalt, metal theo tag OSM | Gạch/đá lát be xám, kim loại chống trượt theo ảnh xác minh |

Giá trị PBR là giả định kỹ thuật thẩm mỹ, không phải thông số vật lý đo được. Texture phải là tự chụp hoặc asset có phép. Ảnh từ năm 2010, 2018 cần kiểm tra lại màu và bố trí hiện hành.

