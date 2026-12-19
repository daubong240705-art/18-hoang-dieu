# Hệ tọa độ

## Nguồn và phép chiếu

GeoJSON lưu WGS84 EPSG:4326 (RFC 7946 thứ tự longitude, latitude). Hà Nội tại kinh độ khoảng 105,838° thuộc UTM zone 48N. Chọn WGS84 / UTM zone 48N, EPSG:32648, đơn vị mét làm CRS trung gian. Tất cả diện tích/length/MBR trong GIS dẫn xuất tính trên UTM. Ranh OSM quét ngày 18/12/2026, không phải dữ liệu địa chính.

**Gốc mô hình** bằng centroid diện tích polygon OSM sau khi chiếu UTM, ghi nguyên trong [gis-summary.json](../processed/normalized-geodata/gis-summary.json).

| Thuộc tính | Giá trị |
|---|---:|
| Longitude | 105.8383921414358 |
| Latitude | 21.037662039327994 |
| E0 (m) | 587113.5473902894 |
| N0 (m) | 2326544.6181093706 |
| Cao độ gốc | null, cần mốc sân đo thật |
| Grid convergence tại gốc | +0,300986346° |
| Bbox XY local | [-152,72; -144,09; 118,47; 120,56] m |

Bắc lưới UTM là +northing, lệch với Bắc thật ~0,301° (hội tụ kinh tuyến tại gốc theo pyproj). Bản đồ chú thích N grid; nếu hiển thị la bàn Bắc thật, hiệu chỉnh theo convergence và quy ước bearing. Không đặt true north bằng cảm tính trên ảnh. Không dùng tâm Mapcarta 21.03756,105.83823 làm origin thay thế.

## Chuyển đổi

Với geographic lon,lat, dùng pyproj Transformer.from_crs("EPSG:4326","EPSG:32648",always_xy=True), trả E,N. East = E−E0, North = N−N0. Ngược lại cộng lại E0,N0 rồi inverse EPSG:32648 → EPSG:4326. Z/up = H−H0 chỉ khi có cùng vertical datum đã kiểm tra; hiện H0 null, Blender blockout dùng ground plane Z=0 làm datum thiết kế. Giá trị DSM EGM2008 không gán trực tiếp vào POI/hố.

Ví dụ Python:

    from pyproj import Transformer
    to_utm = Transformer.from_crs("EPSG:4326", "EPSG:32648", always_xy=True)
    E0, N0 = 587113.5473902894, 2326544.6181093706
    E, N = to_utm.transform(105.8388325, 21.0371007)
    east, north = E-E0, N-N0
    # east ~46.085, north ~-61.890, height unknown

| Hệ | X | Y | Z | Handedness |
|---|---|---|---|---|
| GIS local | East | North | Cao độ tương đối | Phẳng + up |
| Blender | +East | +North | +Up | Right handed, Z up |
| glTF/GLB | +East | +Up | −North | Right handed, Y up |
| Three.js/R3F | +East | +Up | −North | Right handed, Y up |

Chuyển Blender (x,y,z) → glTF/Three (x,z,−y). Blender export glTF với +Y up sẽ chuyển trục; không áp thêm rotation 90° thủ công khi import. Test asset mũi tên local +X (đông), +Y Blender (bắc tương ứng −Z Three), +Z Blender (up tương ứng +Y Three). Apply rotation/scale đúng, 1 Blender unit = 1 m, scene scale 1. 

Ví dụ ứng viên cổng lon 105.8392779 lat 21.0365613 có XY east 92,681 m, north −121,348 m; Three XY/Z sẽ là (92,681; h; +121,348) nếu có h. ID này là node OSM chưa xác thực cổng khách. Mục đích kiểm transform, không công bố như điểm đo.

## Marker và địa hình

Mỗi POI lưu source ID, geometry ID hoặc relative location, anchor WGS84 và XY từ đại diện GIS, height null. Marker vùng A/B có point-on-surface nằm trong footprint; marker khách cần xác định điểm đứng trên sàn, thêm offset nhìn với camera. Khi khảo sát đo được vị trí mới, lưu anchor đo độc lập, sai số, date và node mesh tương ứng; raycast lên mesh có cao độ đã nghiệm thu để đặt marker + offset nhỏ theo UI. POI chưa có anchor dùng panel/danh sách. Marker không xuất từ centroid trên mái hoặc hố nếu chưa có vị trí nhìn hợp lệ.

Khi có dataset VN-2000, xin tham số chuyển đổi chính thức theo hệ, múi chiếu, kinh tuyến trục, datum và mốc cao. Chuyển WGS84/UTM bằng bộ biến đổi được xác nhận, kiểm residual trên điểm độc lập. Giữ origin cố định khi cập nhật GIS để tránh nhảy marker.

