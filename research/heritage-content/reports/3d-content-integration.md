# Liên kết nội dung và sơ đồ 2D (D5)

Kế thừa 18 POI từ Phase 01 với 18 ID `DT-0001` đến `DT-0018`. 8 điểm có tọa độ ứng viên OSM và 10 điểm chưa có anchor. Mọi marker ứng viên để `visible: false` cho tới khi xác nhận; nội dung di tích có thể độc lập được duyệt theo D4.

## Nền bản đồ

`processed/images/site/map-base.svg` được sinh từ `raw/geospatial/spatial-objects.json` mà Phase 01 đã chuẩn hóa. Có bản snapshot OSM gốc để tái tạo hình học (`raw/geospatial/`), ghi nhận © OpenStreetMap contributors, ODbL 1.0. Tải/công khai phải giữ dòng ghi nhận nguồn. Không sử dụng bản vẽ quy hoạch làm mặt bằng hiện trạng.

Lượt tiếp tục đã chuyển SVG sang `processed/images/site/map-base.png` (1165 × 1139 px), cùng khung bao và hình học để tương thích upload ảnh T-018 đang hiện thực. `map-config.json` và asset manifest trỏ PNG có checksum. SVG được giữ để truy vết. Payload DTO làm tròn các anchor ứng viên đến 2 chữ số thập phân, giữ tọa độ nghiên cứu 3 chữ số trong dataset.

- Hệ UTM 48N EPSG:32648, gốc E0 = 587113.5473902894 m, N0 = 2326544.6181093706 m.
- Khung bao ảnh nền đã cộng lề 10 m: đông -162.72 đến 128.47 m, bắc -154.09 đến 130.56 m. Bắc lưới hướng lên.
- X ảnh = (east_m − min_east_m) / (max_east_m − min_east_m) × chiều rộng ảnh. Y ảnh = (max_north_m − north_m) / (max_north_m − min_north_m) × chiều cao ảnh.
- Dữ liệu nguồn GIS có độ tin cậy ESTIMATED; chưa phải ranh pháp lý hoặc điểm đứng xem đã đo.

## Mapping

| Mã | Di tích | east_m | north_m | Trạng thái |
|---|---|---:|---:|---|
| DT-0001 | Khu khảo cổ 18 Hoàng Diệu | 29.242 | -10.708 | CANDIDATE |
| DT-0002 | Cổng số 18 đường Hoàng Diệu | 92.681 | -121.348 | CANDIDATE |
| DT-0003 | Khu A | 92.391 | 24.339 | CANDIDATE |
| DT-0004 | Khu B | 30.395 | 14.696 | CANDIDATE |
| DT-0005 | Chân tảng bằng đá thời Lý–Trần | 46.085 | -61.89 | CANDIDATE |
| DT-0006 | Giếng nước thời Trần | — | — | UNPLACED |
| DT-0007 | Dấu tích nhà bát giác | -27.681 | -118.909 | CANDIDATE |
| DT-0008 | Khu D | -105.87 | 25.384 | CANDIDATE |
| DT-0009 | Khu C | — | — | UNPLACED |
| DT-0010 | Dấu tích kiến trúc nhiều gian Khu A | — | — | UNPLACED |
| DT-0011 | Hố B16 | — | — | UNPLACED |
| DT-0012 | Dấu tích thuyền gỗ cổ | — | — | UNPLACED |
| DT-0013 | Giếng nước thời Đại La | — | — | UNPLACED |
| DT-0014 | Hố D4–D6 | — | — | UNPLACED |
| DT-0015 | Đường cống nước thời Lý | — | — | UNPLACED |
| DT-0016 | Dấu tích hồ nước thời Trần | — | — | UNPLACED |
| DT-0017 | Dòng sông cổ đào đầu thời Lê sơ | 64.693 | 16.511 | CANDIDATE |
| DT-0018 | Mô hình khung nhà gỗ 13 gian thời Lý | — | — | UNPLACED |

## Giai đoạn sau

Các trường x, y, z, mesh, camera, height_m trong mapping để null vì chưa có GLB và cao độ/điểm nhìn đã khảo sát. Sau khi nghiệm thu tọa độ, ánh xạ theo hệ Three.js: x = east_m, z = −north_m, y = cao độ tương đối theo datum chính thức. Không tính y từ DSM. Điểm chưa xác định vị trí chỉ hiển thị trong danh sách.

Nguồn tọa độ kế thừa từ `../heritage-18-hoang-dieu/deliverables/coordinate-system.md` (chỉ đọc) và [OpenStreetMap](https://www.openstreetmap.org/way/1559808651).
