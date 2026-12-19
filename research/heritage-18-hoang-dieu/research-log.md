# Nhật ký nghiên cứu

Ngày 18/12/2026, giờ Hà Nội. Workspace 18-hoang-dieu trống khi bắt đầu. Có PowerShell, Python, requests, Pillow, matplotlib, numpy, fitz. Tạo hồ sơ research độc lập; cài shapely 2.2.0, pyproj 3.8.0 và rasterio 1.5.2 vào môi trường Python có sẵn.

| Bước | Thực hiện và kết quả |
|---|---|
| Định phạm vi | Đọc nhiệm vụ; tìm nguồn quản lý, hồ sơ bàn giao 2009, bản đồ UNESCO và bài về A/B/C/D. |
| Đối chiếu thời gian | Đọc UNESCO/ICOMOS tháng 7/2023, PDF trang 26–29 về hai mái tạm, sàn, giếng, chân tảng, thuyền. Đọc báo cáo 2025 mục 4.4, Image 13–15 về mặt bằng khai quật và bảo tàng đề xuất; đối chiếu thông báo 11/2025 và tour 2024. |
| GIS | Mapcarta chỉ ID OSM 1559808651. Gọi API /api/0.6/way/1559808651/full.json và /api/0.6/map.json?bbox=105.8369231,21.036356,105.8395362,21.0387575; HTTP 200; giữ nguyên JSON. Overpass truy vấn riêng way cũng trả bbox tương tự. |
| Kiểm tra | Way A/B building=roof, way D building=yes, nhà bát giác historic=archaeological_site, đường footway/bridge, vegetation, node biển. Lọc hình học trong polygon, bỏ way/node access=private/no. |
| Vệ tinh | Earth Search STAC collection sentinel-2-l2a, bbox trên, 01/10–18/12/2026, eo:cloud_cover <15%; 4 scene. Chọn S2B_48QWJ_20261128_0_L2A (1,476996% mây toàn scene, 28/11/2026). Rasterio đọc cửa sổ TCI 29×28 pixel, 10 m, EPSG:32648 từ COG; không tải tile toàn bộ. Giữ STAC JSON nguyên. |
| DSM | Tile GLO-30 Public N21 E105 từ AWS, 50.633.673 byte; lưu nguyên TIFF, mask ranh thành 47 pixel hợp lệ. |
| Ảnh | Truy vấn Commons Action API theo tên file; lưu imageinfo.json với license BY-SA. Tải gốc 5 ảnh HTTP 429 Retry-After 10s, sau khi nghỉ thử lại vẫn 429. Dừng tải host ấy. |
| Nguồn khác | Flickr trang của tác giả xác nhận license Isabell Schulz BY-SA 2.0 (2018) và Gavin White BY-NC-ND 2.0 (2010). Tải đúng phiên bản 1024px OG image do Flickr cấp, PIL verify và xem ảnh. IMG-01/02 phù hợp; IMG-03/04 hiện vật/kho lịch sử loại khỏi scene, giữ raw để ghi nhận. |
| Sơ đồ | Đọc PLAN-01/02/03/04/05/06/07, phân biệt sơ đồ hố, quy hoạch và bản đồ toàn di sản. Chưa có quyền sao chép bản vẽ. Tự vẽ mặt bằng theo OSM và UTM. |
| Video | Tìm YouTube và trang chính thức, xác thực kênh/tiêu đề bằng oEmbed; ngày xuất bản từ metadata tìm kiếm. Không mở được playback qua công cụ tìm kiếm; timestamp chưa kiểm tra, không tải video/keyframe. |
| 3D | Tìm site cụ thể + GLB, OBJ, FBX, CAD, BIM, LiDAR, point cloud, photogrammetry, GeoJSON/KML, giới hạn miền Sketchfab/GitHub/Zenodo. Công bố chương trình 3D từ Chính phủ/Bộ VHTTDL 2024–25 và OmniTravel; chưa tìm được file mesh/scan mở phù hợp hiện trạng. |
| Chuẩn hóa | Tạo prepare_gis.py và build_catalog.py. WGS84/UTM 48N, origin centroid, thống kê, geometry, point-on-surface, ảnh overlay, POI, assets, nguồn CSV/metadata. |
| QA | Đọc trực quan ảnh và bản đồ; xác minh số lượng, JSON/CSV, đường dẫn, ID nguồn, tọa độ trong ranh; checksum các tệp. |

Các truy vấn ưu tiên hoangthanhthanglong.vn, whc.unesco.org, baotanglichsu.vn, vnmh.com.vn, vienkientrucquocgia.gov.vn. Metadata lưu URL và tình trạng tải. Ảnh drone có giấy phép và được định vị riêng khu 18 chưa tìm được. Bài NSSC 12/2026 nêu phủ mái A/B/C/D, chưa đối chiếu độc lập, khác báo cáo 2023 và hai footprint roof OSM. Mô hình bảo tàng 2025 và render thi tuyển 2014 là phương án chưa có bằng chứng hoàn công. Không dùng phối cảnh/ảnh AI làm bằng chứng hiện trạng.

Rà ảnh lần cuối bằng image search tìm được chùm ảnh Lao Động ngày 08/05/2023 (được Vietnam.vn đăng lại năm 2025), Dân Việt ngày 04/05/2023, bài Redsvn 2019 và ảnh Trung tâm 2019. Bổ sung biển sơ đồ song ngữ, diện tích 45.532 m² ghi trên biển, giếng Trần sâu 2,4 m, sông phân cách A/B, mô hình trưng bày khung nhà 13 gian, dấu tích cống Lý, hồ Trần và tình trạng hạn chế khu C năm 2023. Metadata và link ảnh riêng/từng caption được thêm; quyền sao chép chưa xác minh nên không tải. Mốc đăng lại 2025 không được tính là ngày chụp ảnh mới. Cập nhật 18 POI, 126 asset rows và kiểm tra lại catalog.

Thử mở VID-01 qua Computer Use để xác định timecode trên trình phát công khai. Browser access host báo unavailable; kiểm inventory cũng không có browser hoặc native app (native pipe unavailable). Không thể kiểm tra video frame bằng UI trong môi trường này. Timecode tiếp tục UNKNOWN, không thay bằng số đo giả.

