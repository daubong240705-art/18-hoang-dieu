# Điểm tương tác

[points-of-interest.json](../datasets/points-of-interest.json) chứa 18 mục, gồm tên, lịch sử, mức tin cậy, ảnh, source ID, artifact nếu có căn cứ, vị trí tương đối và anchor ứng viên (8 điểm). Cao độ chưa biết.

| ID | Tên | Vị trí | Trạng thái, ưu tiên |
|---|---|---|---|
| POI-01 | Khu di tích 18 Hoàng Diệu | Point-on-surface polygon | Overview P0 |
| POI-02 | Cổng số 18 đường Hoàng Diệu | Node 6638972473 đông nam | P0 xác nhận cổng khách |
| POI-03 | Khu A / Zone A | Way 185531402 | P0 |
| POI-04 | Khu B / Zone B | Way 185531403 | P0 |
| POI-05 | Chân Tảng Bằng Đá Thời Lý - Trần | Node 6539667033 | P0 |
| POI-06 | Giếng nước thời Trần | Ảnh biển UNESCO, vị trí UNKNOWN | P0 chưa gắn |
| POI-07 | Di tích nhà bát giác | Way 696389287 | P1, đóng tạm năm 2023, xác nhận lại |
| POI-08 | Khu D / Zone D | Way 1162175499 (footprint nhà) | P1 trì hoãn điều hướng |
| POI-09 | Khu C / Zone C | Cạnh B, chưa polygon | P2 unplaced |
| POI-10 | Dấu tích kiến trúc nhiều gian Khu A | Bắc A | P1 unplaced |
| POI-11 | Hố B16 | Bắc B | P1 unplaced |
| POI-12 | Dấu tích thuyền gỗ cổ | Tái lấp theo 2023 | P2 nội dung |
| POI-13 | Giếng Đại La | Chưa có tọa độ | P1 unplaced |
| POI-14 | Hố D4–D6 | Trong khu D lịch sử | P2 unplaced |
| POI-15 | Đường cống nước thời Lý | Vị trí chưa biết | P1 unplaced |
| POI-16 | Dấu tích hồ Trần | Vị trí chưa biết | P1 unplaced |
| POI-17 | Dòng sông cổ đào đầu Lê sơ | Giữa A/B, water polygon ứng viên | P1, xác nhận tên biển và ranh |
| POI-18 | Mô hình khung nhà 13 gian thời Lý | Phần trong A/B theo bài ảnh 2023 | P1 unplaced, chỉ dựng cấu trúc trưng bày |

Tên biển chân tảng và nhà bát giác theo OSM, cần đối chiếu biển chính thức. English null khi chưa có tên xác thực. Nền móng, hố và các liên hệ hiện vật từ hồ sơ khảo cổ; hiện vật phát hiện D4–D6 không mặc nhiên trưng bày ở D do đã chuyển di vật. Marker vùng khác điểm đứng xem; chỉ xuất tương tác vị trí sau khi xác nhận anchor. Với anchor null, cung cấp panel nội dung theo danh sách.

Nguồn [DOC-01](https://hoangthanhthanglong.vn/di-tich-khao-co-hoc-18-hoang-dieu/), [DOC-02](https://hoangthanhthanglong.vn/en/18-hoang-dieu-archaeological-monuments/), [DOC-04](https://whc.unesco.org/document/206229#page=26), [DOC-10](https://vnmh.com.vn/vi/Articles/3091/16245/ban-giao-mat-bang-di-tich-khu-d-hoang-thanh-thang-long.html).

Tên dấu tích POI-15/16/17/18 và tham số giếng Trần sâu 2,4 m có căn cứ từ hai chùm ảnh năm 2023, xem [DOC-19](https://www.vietnam.vn/anh-can-canh-bau-vat-ngan-nam-tuoi-tai-khu-khao-co-hoang-thanh-thang-long), [DOC-20](https://danviet.vn/hinh-anh-quy-ve-hien-vat-tai-khu-khao-co-hoang-thanh-thang-long-20230504105827862-d1091537.html). Chưa có tọa độ lịch sử của từng điểm.

