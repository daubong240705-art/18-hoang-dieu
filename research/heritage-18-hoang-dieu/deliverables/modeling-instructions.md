# Hướng dẫn dựng mô hình cho AI Agent hoặc 3D Designer

## Đầu vào bắt buộc

- [site-boundary.geojson](../datasets/site-boundary.geojson), [building-footprints.geojson](../datasets/building-footprints.geojson), [spatial-objects.json](../datasets/spatial-objects.json), [walkways](../processed/normalized-geodata/walkways.geojson).
- [Coordinate system](coordinate-system.md), [assets](../datasets/asset-inventory.csv), [POI](../datasets/points-of-interest.json), [board](reference-board.md).
- Nếu thiếu chiều cao, bề rộng, footprint hố hoặc vị trí, giữ UNKNOWN. Mô hình ước lượng thử nghiệm ghi confidence và assumptions trong scene manifest. Bản quyền texture/asset phải được xác nhận trước khi đưa vào GLB.

## Trình tự Blender

1. Đặt Metric Unit System, scale length 1, import geometry local XY từ spatial-objects (coordinates order east,north). Polygon nhiều vertex và line giữ topology; kiểm 4 góc, shape chữ L, bbox 271,2×264,6. Ranh chỉ gồm khu 18.
2. Tạo root empty HD18, origin centroid theo tài liệu. Tạo collections terrain, architecture, roof, archaeological_remains, walkways, vegetation, fences_railings, signage, decorative_objects, interactive_markers.
3. Terrain: triangulate polygon, làm mesh ngang datum blockout. Hố khảo cổ có height null: đánh dấu vùng/hole proxy, không tự tạo độ sâu thực; sau đó thay bằng mesh cắt theo mặt cắt đo và kiểm object không xuyên sàn. 
4. A/B: từ footprint way 185531402/185531403 làm outline. Chỉ dựng envelope tạm khi chưa có Z đo; metadata assumption. Sau khảo sát dựng profile mái, cạnh viền, giàn, chân cột và bề mặt dưới riêng; module lặp theo nhịp đã đo. Đối chiếu IMG-01 về hình thái, không tự thêm cột trắng với chức năng cổ đại.
5. Walkway: chuyển centerline thành curve và mặt dải theo width đã đo; cầu và bậc tách layer, đặt height thực; lan can curve theo mép dải. Giữ ID OSM, one-way và access từ dữ liệu, xác nhận trước routing. Layer tag không là mét.
6. Hố: dựng mesh bề mặt từng vùng lộ từ plan đã georef, blend vật liệu đất/gạch/sỏi; giữ cạnh gạch, giếng, chân tảng rõ ở LOD2. Kiến trúc cổ đã mất chỉ dùng diễn giải content nếu cần, không biến thành công trình hiện trạng. Thuyền tái lấp là POI nội dung.
7. Nhà phụ/cổng: footprint có tên OSM hoặc ID chưa xác định; z/hướng/màu chốt bằng ảnh 4 mặt và số đo. Khu D, Nhà bát giác giữ trạng thái access UNKNOWN cho tới xác nhận. 
8. Cây/cỏ: billboards hoặc mesh instanced mức xa, LOD1 canopy đơn giản khi gần. Dùng vị trí cây đo được; polygon wood/garden/grass cho mảng xanh, tránh phát sinh cây không căn cứ. Nước theo geometry đã xác minh chức năng. Tường/hàng rào đã map theo line, vật liệu xác minh.
9. Biển và tiện ích: ảnh đọc chính diện, text tái biên tập có quyền, đối tượng nhỏ theo inventory. Tạo anchors empty cho POI có vị trí đo trên sàn, giữ POI chưa có vị trí trong danh sách.
10. UV và material: dùng atlas cho gạch/đất/đá/khung; normal và AO bake trên asset mới có phép. Tránh ảnh gốc NC-ND làm texture; không sao chép biển nguồn chưa quyền. Kiểm tra PBR, texture sRGB basecolor/linear normal.
11. Optimize mesh: decimate có bảo toàn cạnh silhouette; merge theo material/cụm, instancing cây/cột/lan can, LOD 0/1/2; bake texture hợp nhất. Tách roof và archaeology để hide/lazy load.
12. Apply scale/rotation hợp lý, đặt origin cục bộ; export glTF 2.0 GLB +Y up, verify mũi tên đông/bắc/up và số mét. Không xoay thêm khi import Three. Giữ mã AS/POI trong node names/extras, số đo và source metadata ngoài GLB. 

## QA của designer

- So overlay top-down với OSM, footprint đường cong/góc nhánh; kiểm bảng GIS; số đo MBR chỉ tham khảo.
- So camera dưới mái với IMG-01 và ảnh mới; kiểm cấu trúc thật, kết cấu mái, sàn, giếng. 
- Khi có scan, align điểm khống chế và điểm kiểm tra độc lập, báo RMSE/scale. Lưu mesh gốc high-poly và dẫn xuất LOD, quyền.
- Kiểm tra đối tượng trùng, polygon normal, UV, junction, chiều dọc marker, xuyên nền và z-fighting.
- Xuất từng GLB, kiểm tool glTF validator và thử load Three.js. Kiểm kích cỡ tải, triangle/drawcall, RAM textures, mobile FPS theo [budget](performance-budget.md). Có fallback asset khi GPU không hỗ trợ nén.

