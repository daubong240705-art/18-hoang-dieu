# Bố cục scene đề xuất

Dữ liệu tham chiếu chính là [sơ đồ OSM](../processed/annotated-maps/site-layout-osm.svg) và [overlay Sentinel-2](../processed/annotated-maps/site-satellite-overlay.png).

| Cụm scene | Vị trí | Quan hệ và thứ tự dựng |
|---|---|---|
| Terrain root | Ranh hình L theo site-boundary | Triangulate polygon, giữ nhánh tây và nhánh nam. Mốc Z blockout quy ước 0, cắt hố sau đo. |
| A | Phía đông, bám hướng ~6,8° Bắc lưới | Polygon roof way 185531402, mặt dưới và vùng khảo cổ là child riêng. |
| B | Phía tây A, hướng ~5,8°, nhiều đoạn nhô | Roof 185531403, không ép thành rectangle. |
| Dải giữa A/B | Way 1162200226 tag water, cầu/sàn qua lại | Tách nước và deck; kiểm chứng chức năng dải nước, cầu/cổng trước xây detail. |
| Sân, lối vào | Phía nam hai mái, giáp Hoàng Diệu | Vùng cổng, biển chân tảng, nhà phụ, cỏ, đường dẫn; ưu tiên P0. |
| Nhánh phía tây | Cỏ/vườn và Khu D way 1162175499 | Dựng outline khối mapped, tránh khẳng định công năng/mái và mở cửa. |
| Nhánh phía nam | Nhà bát giác way 696389287, cây/nhà phụ | Polygon khảo cổ tham chiếu, chi tiết sau khảo sát. |
| Hố A/B | Nền hiện lộ dưới mái | Các tường gạch, giếng, chân tảng, rãnh đặt theo lưới/hố khi có dữ liệu; sàn layer riêng. |

## Quan sát và phân cấp

Mặc định góc phối cảnh trên cao nhìn từ đông nam để khu cổng ở tiền cảnh, A/B và sân phía tây cùng nhìn thấy. Top-down đặt Bắc ở trên. Mái phải có action ẩn/giảm opacity cho khách xem dưới mái, scene root không thay đổi tọa độ. Lớp hố mở theo POI để giảm tải. Mỗi POI vùng có marker ứng viên được kiểm duyệt; POI giếng, B16, C3, D4–D6 cần anchor cụ thể, giữ panel nội dung trước khi được đặt.

Thứ tự dựng terrain → đường/sân → envelope A/B/D & nhà phụ → lưới hố/sàn có cao độ → cây/tường/lan can → signage → marker. Asset polygon/line thật ưu tiên, shape đề xuất có thuộc tính ESTIMATED. Giữ node IDs ổn định và không biến mốc quy hoạch thành hình khối hiện trạng. 

