# Báo cáo nghiên cứu — 18 Hoàng Diệu, Di sản trong không gian số

**Chốt nghiên cứu ngày 18/12/2026.** Mục tiêu là bản đồ 3D tương tác phản ánh khu 18 Hoàng Diệu mà khách có thể quan sát/tham quan. Báo cáo tập trung vào bằng chứng hiện trạng và chuẩn bị dữ liệu cho Blender, glTF/GLB, Three.js hoặc React Three Fiber.

## 1. Kết luận chính

Có thể xây dựng ngay một **blockout GIS theo tỷ lệ mét** và cảnh quan khối lớn với mức phù hợp cao. OSM có polygon khu khảo cổ hình chữ L và footprint hai mái A/B, đường đi, vùng xanh, công trình phụ và nhà bát giác. Sentinel-2 28/11/2026 cho thấy hai dải sáng phía đông phù hợp bố cục mái theo GIS. Báo cáo UNESCO tháng 7/2023 xác nhận hai mái tạm và sàn nâng. Độ chính xác các công trình chi tiết, cao độ hố và vị trí marker vẫn cần đo/kiểm tra tại chỗ. [GEO-01](https://www.openstreetmap.org/way/1559808651), [DOC-04](https://whc.unesco.org/document/206229#page=26).

Với tài nguyên hiện tại, phương án **Hybrid Reconstruction** có tính khả thi cao nhất: GIS tạo tỷ lệ/bố cục, mô hình thủ công mô tả hiện trạng có bằng chứng, sau đó dùng dữ liệu photogrammetry/scan hoặc bản vẽ hoàn công do cơ quan có thẩm quyền cấp để chỉnh hình học. Không có file 3D/scan hiện trạng mở đã xác minh có thể lấy và nhập thẳng.

![Sơ đồ khu nghiên cứu](../processed/annotated-maps/site-layout-osm.png)

## 2. Công việc đã hoàn thành

| Nhóm | Kết quả |
|---|---|
| Danh mục | 70 bản ghi nguồn gồm tài liệu chính thức, GIS, sơ đồ, hình, video, lead 3D và license. [CSV](../sources.csv) · [Metadata](../metadata.json) |
| GIS thực | OSM way 1559808651 v2 và API bbox 18/12/2026, 89 đối tượng được lọc trong ranh. Polygon 4,48358 ha theo UTM, 13 footprint, 34 lối đi, 20 vegetation, 9 wall, 2 sign, 1 dấu tích polygon và nhóm tiện ích. [Ranh](../datasets/site-boundary.geojson) · [Footprint](../datasets/building-footprints.geojson) |
| Hình trên cao | Copernicus Sentinel-2 TCI 28/11/2026, 10 m/pixel; 29×28 cell đã tải cửa sổ. Overlay OSM. Ảnh tư liệu góc cao AER-01/02 chỉ link do quyền/góc chưa đủ. |
| Độ cao | GLO-30 Public DSM, raw tile N21 E105, raster đã cắt/mask 47 pixel, trung vị 11,73 m EGM2008. Giải thích giới hạn độ phân giải. |
| Sơ đồ | Mặt bằng khảo cổ UNESCO 2025 Image 13; đề tài Viện Kiến trúc QG; quy hoạch 2011–12, 2014, 2025; bản đồ UNESCO và du lịch. Link đúng trang, đánh dấu thời điểm và loại. |
| Hình mặt đất | 2 ảnh được đọc trực quan, phù hợp cho nghiên cứu, có license Flickr. 2 ảnh lịch sử hiện vật/kho loại khỏi scene. 5 ảnh Commons BY-SA đã kiểm metadata nhưng tải 429. 29 image-reference entries gồm ảnh dẫn xuất và link, có chùm ảnh bàn chỉ dẫn và khảo cổ tháng 5/2023. [CSV](../datasets/image-references.csv) |
| Video | 5 metadata nguồn, kênh, ngày, ưu tiên, đối tượng, mục tiêu xem; timestamp chưa xác minh, chưa có keyframe. [CSV](../datasets/video-references.csv) |
| POI | 18 điểm/nhóm nội dung; 8 anchor ứng viên OSM, 10 chưa định vị. Chưa xác nhận Z và vị trí đứng xem. |
| Asset inventory | 126 dòng gồm nền GIS, thành phần dựng thủ công và marker, đủ 10 nhóm yêu cầu. [CSV](../datasets/asset-inventory.csv) |
| Kỹ thuật | Sơ đồ layer, tọa độ cục bộ, đặc tả GLB, budget, hướng dẫn dựng, roadmap và checklist khảo sát. |

## 3. Phạm vi và số liệu

Địa chỉ cơ quan quản lý công bố là số 18 phố Hoàng Diệu. Ranh lịch sử tiếp giáp Hoàng Văn Thụ, Hoàng Diệu, Bắc Sơn và Độc Lập, loại diện tích Nhà Quốc hội. Biên bản bàn giao 19/05/2009 ghi 45.383,1 m². Polygon OSM tính 44.835,8 m², chu vi 983,1 m, bbox lưới UTM 271,2×264,6 m. Chênh khoảng 1,21%; polygon được dùng làm ranh nghiên cứu ESTIMATED, không chính thức. Phạm vi UNESCO 1328 bao gồm nhiều công trình khác; tổng diện tích UNESCO không phải diện tích khu 18. [DOC-06](https://baotanglichsu.vn/vi/Articles/3091/5528/khu-di-tich-18-hoang-dieu-dja-duoc-giao-cho-ha-noi.html), [PLAN-05](https://whc.unesco.org/en/list/1328/maps/).

A sát phía đông, B ở phía tây và song song A. MBR OSM khoảng 141,5×38,5 m và 147,1×51,2 m; diện tích 4.846,9 và 5.702,5 m². Way Khu D thuộc vùng tây, nhà bát giác nhánh nam. 34 đoạn lối đi có tổng tim tuyến 1.873,4 m, 9 cầu/bậc có tổng 403,0 m. Độ rộng, độ cao và trạng thái thực tế chưa xác nhận. Chi tiết hình học tại [spatial-layout](../analysis/spatial-layout.md).

Hai chùm ảnh báo chí tháng 5/2023 ghi biển của khu có diện tích 45.532 m². Ảnh biển còn chứa sơ đồ và hướng dẫn khách. Đối chiếu cần bản gốc có tỷ lệ/ngày. Khu C/nhà bát giác thời Lý được ghi đóng tạm tại thời điểm tháng 5/2023; không suy ra đã mở lại. Dòng sông cổ Lê sơ được mô tả phân cách A/B, tương ứng vị trí dải water OSM ở mức tương đối. [DOC-19](https://www.vietnam.vn/anh-can-canh-bau-vat-ngan-nam-tuoi-tai-khu-khao-co-hoang-thanh-thang-long), [DOC-20](https://danviet.vn/hinh-anh-quy-ve-hien-vat-tai-khu-khao-co-hoang-thanh-thang-long-20230504105827862-d1091537.html).

## 4. Kiến trúc và lịch sử

Tư liệu chính thức mô tả phát hiện từ Đại La đến Nguyễn. Các dấu tích nổi bật gồm nền nhiều gian Khu A (phạm vi khai lộ >70×18 m, 40 trụ sỏi, 9 gian), chân tảng B16, hố C3, kiến trúc D4–D6 gần 450 m²; đây là kích thước khảo cổ ghi nhận, không suy ra chính xác ranh hiện lộ hiện nay. Giếng thời Trần có ảnh biển UNESCO 2023; thuyền cổ được tái lấp để bảo tồn. [DOC-01](https://hoangthanhthanglong.vn/di-tich-khao-co-hoc-18-hoang-dieu/), [DOC-04](https://whc.unesco.org/document/206229#page=27).

Ảnh 2018 hiện rõ dạng giàn thép, tấm mái lam/sáng, trụ thẳng, nền đất/gạch, sàn và lan can; ảnh 2010 cho thấy đá và gạch trong khu trưng bày. Mái che có thể được giản hóa theo module, nhưng cần số đo mặt đứng và nhịp. Ảnh lịch sử chưa đủ căn cứ màu hiện tại. Các vật liệu đề xuất có ghi rõ giả định trong [architectural-analysis](../analysis/architectural-analysis.md). Không tái dựng cung điện thời Lý như tòa nhà đang tồn tại. Phương án bảo tàng 2025 là hồ sơ tư vấn mới, chưa xác nhận hoàn công. [DOC-05](https://whc.unesco.org/document/224054#page=52).

Giếng Trần sâu 2,4 m và được xây gạch xương cá theo hai bài ảnh tháng 5/2023. Các nguồn còn ghi dấu tích cống thời Lý, hồ Trần và một mô hình trưng bày khung nhà 13 gian thời Lý trong A/B. Đây là dữ liệu bổ sung danh mục điểm và asset, cao độ miệng/đáy, vị trí và tình trạng hiện nay vẫn cần kiểm tra. [DOC-19](https://www.vietnam.vn/anh-can-canh-bau-vat-ngan-nam-tuoi-tai-khu-khao-co-hoang-thanh-thang-long), [DOC-20](https://danviet.vn/hinh-anh-quy-ve-hien-vat-tai-khu-khao-co-hoang-thanh-thang-long-20230504105827862-d1091537.html).

## 5. Dữ liệu hiện hữu, quyền và tìm kiếm 3D

| Tài nguyên | Kết quả | Có thể dùng |
|---|---|---|
| OSM GeoJSON | Có polygon và feature thực, file JSON gốc và dẫn xuất | Ngay cho blockout, attribution ODbL; geometry ESTIMATED |
| DEM/DSM | GLO-30 Public đủ phủ, khoảng 30 m, license free có notice | Tham khảo bề mặt thô, không làm nền đào chi tiết |
| Ảnh vệ tinh / orthophoto | Sentinel-2 có nguồn gần nhất, 10 m. Chưa có orthophoto GSD nhỏ có quyền và CRS | Ngay cho đối chiếu; không texture mái độ nét cao |
| Point cloud/LiDAR/photogrammetry | Chưa tìm được bộ dữ liệu công khai tải được cho toàn khu hiện trạng | Liên hệ Trung tâm để kiểm tra số liệu scan |
| Digital twin / virtual tour | Chính phủ 2024 và Bộ VHTTDL 2025 công bố số hóa và trải nghiệm 3D tại 18 Hoàng Diệu | Lead xin dữ liệu gốc; chất lượng/định dạng/quyền chưa xác minh |
| OmniTravel | Trang thương mại đề cập Archaeological Pit 18 Hoang Dieu trong Subterranean Spatial Digital Twin | Chỉ lead; có preview, chưa xác minh scan, tọa độ, xuất mesh, quyền tích hợp |
| Phục dựng cung điện cổ | Viện Nghiên cứu Kinh thành có công trình phục dựng dựa khảo cổ | Nội dung lịch sử, không nhập scene hiện trạng |
| GLB/glTF, OBJ, FBX, SketchUp; CAD/BIM, KML/KMZ | Truy vấn Sketchfab, GitHub, Zenodo, tìm theo địa danh/định dạng báo không có file đủ căn cứ về đúng khu, thời điểm và license | Chưa sử dụng; xin bản gốc đo/thiết kế từ đơn vị quản lý |

Nguồn [DOC-14](https://thanglong.chinhphu.vn/de-di-san-hoang-thanh-thang-long-la-diem-den-hap-dan-103241206142112481.htm), [DOC-08](https://bvhttdl.gov.vn/Pages/chi-tiet.aspx?url=%2Fbao-ton-di-san-trong-khong-gian-so-20251128063137837.htm), [3D-01](https://omnitravel.world/virtual-world/), [3D-02](https://anninhthudo.vn/so-hoa-de-di-san-hoi-sinh-va-khoi-dong-lich-su-2-uoc-mo-so-hoa-de-di-vao-qua-khu-buoc-trong-lich-su-post513040.antd). Không suy ra từ tên tài nguyên rằng hình học chính xác. Để đánh giá nếu nhận được file, yêu cầu thông tin địa điểm và ngày quét, tỷ lệ/datum, RMSE, độ phủ mặt dưới mái, định dạng, dung lượng, quyền sửa/redistribution, kiểm tra đối chiếu với 4+ điểm kiểm soát và visual.

## 6. So sánh phương án (đánh giá đề xuất theo dữ liệu thu được)

Thang 1–5, 5 là thuận lợi nhất với mục tiêu dự án hiện tại. Chi phí/công sức 5 nghĩa là ít hơn. Các điểm là đánh giá nghiên cứu, không phải kết quả benchmark.

| Tiêu chí | A Manual | B Photogrammetry | C GIS | D Hybrid |
|---|---:|---:|---:|---:|
| Chính xác không gian | 3 | 2 | 4 | 4 |
| Chân thực hình | 3 | 2 | 2 | 4 |
| Dữ liệu hiện có | 3 | 1 | 4 | 4 |
| Chi phí | 3 | 1 | 4 | 3 |
| Công sức | 2 | 1 | 4 | 3 |
| Tự động hóa | 2 | 3 | 5 | 4 |
| Chỉnh sửa | 5 | 2 | 4 | 4 |
| Web performance tiềm năng | 4 | 2 | 5 | 4 |
| Điện thoại | 4 | 2 | 5 | 4 |
| Cập nhật | 4 | 2 | 5 | 5 |
| **Tổng** | **33** | **18** | **42** | **39** |

GIS thắng tổng điểm vận hành ban đầu do dữ liệu vector có ngay, nhưng chỉ tạo mặt bằng và extrusion đơn giản. Yêu cầu trải nghiệm khách tham quan có hình khối mái/cột/hố chân thực đòi hỏi nhiều hơn GIS, do đó chọn D, triển khai tuần tự C → A → B có điều kiện. A độc lập dễ lệch scale/bố cục. B có tiềm năng chi tiết cao sau khảo sát có overlap và mốc khống chế, hiện thiếu điều kiện ảnh và giấy phép, render web cần retopology/bake/compression. Hybrid cân bằng độ trung thực với khả năng cập nhật từng cụm, kiểm soát ngân sách và marker. Điểm D phụ thuộc dữ liệu bổ sung, phiên bản đầu giới hạn ước lượng.

## 7. Bước tiếp theo

1. Dựng blockout chỉ từ footprint và chỉ báo unknown; chốt overlay tọa độ/ranh mô hình.
2. Xin hồ sơ hoàn công, sơ đồ tuyến, các ảnh trên cao/scan có quyền và tên/địa chỉ POI từ Trung tâm.
3. Khảo sát A/B, cổng, giếng, lối đi, cao độ và cảnh quan theo checklist; ghi thay đổi so với ảnh 2018 và tài liệu 2023.
4. Dựng module chi tiết, nghiệm thu thông tin và hình học. Chỉ sau đó xuất GLB phiên bản public; kiểm thử performance và cập nhật web ở giai đoạn kế tiếp.

**Độ khả thi:** cao đối với map tổng quan/marker vùng mang tính minh họa, trung bình đối với cảnh quan và kiến trúc tương đối, chưa đủ cho digital twin đo kiểm hoặc mô hình khảo cổ chính xác. Dữ liệu cần bổ sung ưu tiên ở [missing-data](../analysis/missing-data.md). Hạn chế hiện tại là thiếu bản địa chính/as-built, ảnh drone/orthophoto GSD tốt và ảnh mới đa góc, chưa xác định cao độ, quyền/tệp mô hình gốc, timecode video chưa kiểm tra. 

