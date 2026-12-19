# Độ tin cậy và quyền sử dụng

| Mức | Quy ước |
|---|---|
| VERIFIED | Có nguồn thẩm quyền xác nhận dữ kiện gắn với thời điểm, ví dụ địa chỉ và kích thước khảo cổ trong DOC-01, mái tạm quan sát 2023 |
| CORROBORATED | Nguồn độc lập nhất quán về sự tồn tại hoặc quan hệ, ví dụ hai mái từ UNESCO, OSM và Sentinel-2. Bản Anh/Việt cùng cơ quan không tính độc lập |
| ESTIMATED | Hình học OSM cộng đồng hoặc kết quả đo/tính từ dữ liệu chưa khảo sát: UTM area, length, MBR, point-on-surface. Sai số khảo sát UNKNOWN |
| UNKNOWN | Chưa có căn cứ cho trị số/vị trí hoặc ứng viên chưa kiểm tra. Trong JSON dùng null |

| Dữ liệu | Kết luận |
|---|---|
| Ranh | CORROBORATED hình chữ L và khu đất; ESTIMATED polygon, sai lệch 1,21% với hồ sơ bàn giao; ranh pháp lý UNKNOWN |
| A/B | CORROBORATED sự tồn tại; geometry ESTIMATED, Z UNKNOWN |
| C/D | VERIFIED khảo cổ lịch sử, footprint D OSM ESTIMATED, dấu tích lộ/tuyến UNKNOWN |
| Lối đi | CORROBORATED có sàn; tọa độ tim ESTIMATED, độ rộng/cao/tuyến được phép UNKNOWN |
| Giếng/chi tiết khảo cổ | VERIFIED tư liệu lịch sử, vị trí giếng chưa có; chi tiết hiện lộ UNKNOWN |
| DSM/Sentinel | VERIFIED nguồn và ngày thu nhận; độ cao bề mặt và hình thể ESTIMATED, địa hình hố không đủ |
| Scan/3D | VERIFIED công bố số hóa, file tải và quyền UNKNOWN |

Chưa có điểm khống chế thực địa nên chưa có RMSE. Độ chính xác chữ số tự sinh từ phép chiếu không phải độ chính xác đo. Các số đo có cấp độ tin cậy chi tiết trong dataset.

## Quyền

- OSM và dữ liệu dẫn xuất theo ODbL. Ghi © OpenStreetMap contributors và liên kết [copyright](https://www.openstreetmap.org/copyright) khi hiển thị. GeoJSON, PNG, SVG, metadata có attribution.
- Copernicus WorldDEM-30 Public có phép sử dụng và sửa đổi theo [license p.23](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf#page=23). Ghi đầy đủ notice trong metadata và GeoTIFF/preview. Khi phân phối, kèm điều khoản của license: The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30.
- Sentinel-2: Contains modified Copernicus Sentinel data 2026. [AWS Sentinel-2](https://registry.opendata.aws/sentinel-2-l2a-cogs/).
- IMG-01 CC BY-SA 2.0, giữ credit và share-alike nếu làm dẫn xuất. Gavin White CC BY-NC-ND 2.0 ảnh nguyên byte, nội bộ phi thương mại, không texture. Commons metadata license BY-SA; file chưa tải.
- Tài liệu UNESCO, bản vẽ, bài báo, video chỉ dẫn link khi chưa có quyền cụ thể. Không coi công khai là có phép tái sử dụng. 
- Giữ snapshot raw, khi thay đổi thêm ngày/phiên bản; mọi object có ID, version và timestamp. Đối chiếu nguồn/giấy phép, tọa độ và quyền tiếp cận trước xuất bản. Metadata manifest kiểm tra checksum.

