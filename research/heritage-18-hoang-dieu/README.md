# 18 Hoàng Diệu – Hồ sơ nghiên cứu bản đồ 3D

Ngày chốt dữ liệu **18/12/2026**. Phạm vi là khu khảo cổ 18 Hoàng Diệu, Hà Nội, phía tây phố Hoàng Diệu. Mục tiêu dựng không gian tham quan hiện tại.

| Tài liệu | Công dụng |
|---|---|
| [Báo cáo tổng hợp](deliverables/research-report.md) | Kết quả và phương án dựng |
| [Sơ đồ mặt bằng (PNG)](processed/annotated-maps/site-layout-osm.png) · [SVG](processed/annotated-maps/site-layout-osm.svg) | Bố cục theo tỷ lệ mét |
| [Ảnh vệ tinh đối chiếu](processed/annotated-maps/site-satellite-overlay.png) | Sentinel-2 28/11/2026 và OSM |
| [Bảng ảnh tham chiếu](deliverables/reference-board.md) | Ảnh đã phân tích, góc chụp cần bổ sung |
| [Nguồn CSV](sources.csv) · [Metadata](metadata.json) | Nguồn, license, thời điểm, hash |
| [Ranh](datasets/site-boundary.geojson) · [Footprint](datasets/building-footprints.geojson) · [Spatial objects](datasets/spatial-objects.json) | GeoJSON WGS84, XY mét |
| [POI](datasets/points-of-interest.json) · [Asset inventory](datasets/asset-inventory.csv) | Nội dung và đối tượng dựng |
| [Đặc tả 3D](deliverables/3d-map-specification.md) · [Hướng dẫn dựng](deliverables/modeling-instructions.md) | Handoff cho Blender/AI Agent |
| [Thiếu dữ liệu](analysis/missing-data.md) · [Roadmap](deliverables/reconstruction-roadmap.md) | Kế hoạch khảo sát và tích hợp |

## Kết quả

- Polygon OSM way 1559808651 v2, diện tích tính được 44.835,8 m² (4,48 ha); hồ sơ bàn giao 2009 ghi 45.383,1 m². Ranh quản lý hiện hành cần xác nhận.
- 89 đối tượng GIS ngoài polygon ranh, 13 footprint công trình/mái, 34 đoạn lối đi, 20 đối tượng cây/cỏ, 9 đường tường/ranh, 2 bảng thông tin, 1 polygon dấu tích và tiện ích; xem [thống kê GIS](processed/normalized-geodata/gis-summary.json).
- 70 bản ghi nguồn, 29 mục ảnh (gồm ảnh dẫn xuất và 2 ảnh lịch sử loại khỏi scene), 5 video, 18 POI (8 có anchor ứng viên OSM), 126 dòng asset inventory. Ảnh dùng trực tiếp để nghiên cứu hình thể có 2 ảnh mặt đất, 1 cửa sổ vệ tinh. 5 ảnh Commons có phép nhưng tải file gặp 429. DSM và ảnh vệ tinh đã chuẩn hóa. Hai chùm ảnh báo chí năm 2023 bổ sung ảnh biển sơ đồ, giếng Trần sâu 2,4 m theo bài, sông cổ, mô hình khung cột và tình trạng đóng tạm Khu C năm 2023.
- Chọn **Hybrid Reconstruction**. Có thể blockout tỷ lệ mét ngay. Chi tiết mái, hố, tuyến và marker cần khảo sát.

## Sử dụng

GeoJSON theo longitude, latitude WGS84; spatial-objects.json có geometry XY EPSG:32648 trừ gốc. Height null và anchor null nghĩa là chưa có số đo. Đọc [quy ước tọa độ](deliverables/coordinate-system.md). Nguồn OSM cần ghi © OpenStreetMap contributors, tuân ODbL. Copernicus và ảnh tuân giấy phép trong metadata. Ảnh Gavin White BY-NC-ND chỉ lưu nguyên vẹn để nghiên cứu nội bộ phi thương mại.

Raw giữ file nguồn, kể cả dữ liệu bbox API có vùng lân cận. Processed lọc đối tượng trong ranh, cắt raster và tạo bản đồ mới. Các thư mục raw/aerial, raw/site-plans, raw/videos, raw/existing-3d-assets, processed/video-keyframes và processed/textures còn thiếu dữ liệu được phép lưu. Nguồn URL đã ghi trong catalog.

Tái lập từ thư mục gốc dự án bằng Python với shapely, pyproj, rasterio, numpy, matplotlib, Pillow:

    python -X utf8 research/heritage-18-hoang-dieu/scripts/prepare_gis.py
    python -X utf8 research/heritage-18-hoang-dieu/scripts/build_catalog.py

Các script xử lý snapshot cục bộ. [Nhật ký](research-log.md) ghi phương pháp lấy nguồn. Hồ sơ dùng chuẩn tin cậy [VERIFIED, CORROBORATED, ESTIMATED, UNKNOWN](analysis/data-reliability.md).

