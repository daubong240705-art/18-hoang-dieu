# Đặc tả bản đồ 3D

## Phạm vi

Khu 18 Hoàng Diệu theo polygon OSM 44.835,8 m², bbox ~271×265 m, đơn vị 1 m. Scene lấy ranh có thể chỉnh sau khảo sát. Tách ranh mô hình và trạng thái tiếp cận. Không dựng những công trình thuộc Thành cổ, Nhà Quốc hội, các render bảo tàng dự kiến hay cung điện thời xưa thành khối hiện trạng. 
- Root scene origin cố định theo [coordinate-system](coordinate-system.md).
- Mesh terrain mặt nền quy ước, hố theo dữ liệu cao độ được xác nhận, mặt đường và cảnh quan tách lớp.
- External labels của phố để xác định hướng, dùng sơ đồ vector khi cần.
- Nguồn geometry, geometry confidence và thời điểm lưu kèm từng asset ID.

## Nhóm layer và level of detail

| Layer | Nội dung | Mức dựng |
|---|---|---|
| terrain | Polygon khu, nền, mặt hố/cắt địa tầng | LOD0 đơn giản, LOD1 mesh theo cao độ, LOD2 hố gần camera |
| site-architecture | 11 footprint building thường, cổng, nhà D | LOD0 footprint volume ước lượng nếu ghi rõ; LOD1 sau ảnh/đo |
| roof | A/B, tấm mái, khung, cột, giàn và chân cột | Mái envelope LOD0; LOD1 bộ khung; LOD2 dưới mái |
| archaeology | Nền móng, giếng, rãnh, chân tảng, nhà bát giác | LOD1 khối đã định vị; LOD2 cho POI có dữ liệu scan/ảnh |
| walkway | 34 centerline, cầu/bậc, sàn | Dải từ line, width/Z lấy khảo sát; collision hoặc view raycast |
| landscape | Cỏ, cây, nước, vật liệu sân | Mesh polygon; foliage instancing; nước giản hóa |
| barriers | Tường, rào, lan can | Extrusion theo line, module instancing |
| signage / utilities | Biển, cổng, tiện ích, thùng rác | Asset nhỏ, chọn đối tượng đã xác minh |
| markers | POI và hotspot | HTML overlay hoặc sprite, stable ID, không dùng tọa độ null |

Vật liệu tham chiếu [architectural-analysis](../analysis/architectural-analysis.md), [reference-board](reference-board.md). PBR metallic-roughness cho GLB. Base color gạch, đất, cỏ, đá biến thiên mềm; mái lam/sáng kiểm ảnh hiện tại. Bake AO/light ở mức nhẹ, cạnh có silhouette thực; không tạo chi tiết giả bằng ảnh AI. Texture atlas lặp, seed cây ổn định.

## Tương tác và camera (thông số mục tiêu)

Trải nghiệm tương tự bản đồ 3D điều khiển quỹ đạo. Orbit/drag quay quanh điểm mục tiêu, pan, wheel/pinch zoom, touch hai ngón di chuyển, nút Bắc và reset. Desktop và mobile có tập control phù hợp.
- Perspective mặc định FOV khoảng 45°, camera nhìn từ đông nam, target gần tâm bao nội dung. Tính khoảng cách fit viewport theo bounding box và aspect, padding 10–15%; test desktop/mobile. Ví dụ camera hướng (1,1,1) trong Three (+x đông, +z nam, +y lên) và distance tính theo fit.
- Top-down: orthographic camera nhìn từ +Y xuống scene, north (−Z) hướng trên màn hình, frustum fit bbox với padding 10–15%; xoay heading tùy chọn, nút khôi phục Bắc.
- Chuyển hai mode bảo toàn target và kích cỡ biểu kiến; zoom mượt, cho phép pan mà không mất khu. Camera target clamp vào bbox XY local mở rộng khoảng 15 m. Khoảng distance thử 8–800 m, zoom theo extent, polar angle perspective 15–85° so với up để tránh xuyên nền và góc sát mặt đất; giới hạn sẽ điều chỉnh khi có Z thật. Near/far thử 0,1/1500 m, ưu tiên không z-fighting/cắt mái.
- Bật/tắt mái hoặc fade khi chọn marker dưới mái để thấy phế tích; sử dụng raycast và lớp visibility. Không dựng sàn làm lối đi ảo xuyên hố. 
- POI click/tap → panel tên, ảnh có quyền, mô tả, lịch sử và link nguồn. Marker screen scale 32–40 CSS px là mục tiêu; cluster/hide khi zoom xa; keyboard accessible, aria label và fallback danh sách POI. Chỉ anchor đã xác minh được gắn chính thức.
- Phân biệt các khu tiếp cận UNKNOWN, mô hình minh họa ESTIMATED và phiên bản được đo; thông tin độ tin cậy hiển thị từ metadata. Không mở đường dẫn đến khu hạn chế.

## Package và giao diện dữ liệu

Từng GLB theo cụm: base-terrain.glb, roof-a.glb, roof-b.glb, paths.glb, landscape.glb, facilities.glb, archaeology-a.glb, archaeology-b.glb, archaeology-other sau khảo sát. Tên object AS-ID và POI ứng với inventory. Một scene manifest (đề xuất khi dựng) ghi version, origin, CRS, bounds, node/asset URI, byte size, triangle count, license, dependencies, visibility và quality tier. `positions` trong Three là East, Up, −North; không nhúng absolute UTM gây float precision. Chia tải theo layer/cụm và LOD theo khoảng cách; chi tiết hố tải khi zoom/POI. Tối ưu theo [performance-budget](performance-budget.md).

## Nghiệm thu

Mô hình hiện trạng kiểm against polygon, 13 footprint, 34 đường tim, và các điểm khống chế khi có. Cửa sổ camera toàn khu không clip/khuất marker. Tin cậy và phiên bản được ghi từng asset. Không chứa texture/mesh thiếu quyền. Dữ liệu JSON có null thay cho tọa độ/cao độ bịa. Kiểm thử chạy offline snapshot GLB + top-down/perspective, touch, marker, mobile/WebGL.

