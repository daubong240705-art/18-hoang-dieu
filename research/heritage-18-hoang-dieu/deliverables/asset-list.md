# Asset list

Danh sách chi tiết máy đọc được [asset-inventory.csv](../datasets/asset-inventory.csv) gồm 126 dòng. Mỗi dòng có asset_id, name, group, location, size_or_scale, shape, material, image_reference_ids, lod, modeling_method, priority, confidence, missing_data, source_ids.

| Nhóm | ID / hạng mục chính | Ưu tiên |
|---|---|---|
| Terrain | AS-osm-way-1559808651, AS-TERRAIN-CUTS | P0 polygon + mặt cắt |
| Roof Structures | AS-osm-way-185531402/403, AS-ROOF-COLUMNS, AS-ROOF-TRUSSES | P0 2 mái, khung và tấm |
| Architecture | 11 building polygon, cổng/node entrances, Khu D, AS-ARCH-FRAME13 (trưng bày khung nhà) | P0 cổng, P1 nhà phụ; D xác nhận |
| Archaeological Remains | AS-osm-way-696389287, AS-REM-A-MULTI, AS-REM-A-SOUTH, AS-REM-B16, AS-REM-WELL-TRAN, AS-REM-WELL-DAILA, AS-REM-DRAIN, AS-REM-TRAN-LAKE, AS-REM-LE-RIVER, AS-REM-LAPIDARIUM, AS-REM-BOAT | P0 A/B, giếng và chân tảng; thuyền content only |
| Walkways | 34 line OSM, sàn/steps | P0 bridge và tuyến chính, P1 nhánh |
| Vegetation | 20 đối tượng GIS + AS-VEG-DETAIL | P1, instancing và vùng cỏ |
| Fences and Railings | 9 way OSM + AS-WALK-RAILING | P0 lan can, P1 tường/rào |
| Signage | 2 node board, AS-SIGN-WELL | P1; chụp biển chính thức |
| Decorative Objects | 6 nhóm GIS tiện ích/nước và AS-DEC-BIN | P1 nước và tiện ích, P2 vật nhỏ |
| Interactive Markers | 18 AS-MARK-POI-xx | P0 vùng cổng/A/B/chân tảng/giếng, P1/2 phần thiếu |

Các ID AS-osm-* nối trực tiếp spatial-objects.json, location giữ geometry ID. Size theo GIS là ESTIMATED. Asset manual đảm bảo coverage của các thành phần cần dựng chưa có polygon riêng. 
- P0 nền đồng tọa độ/mái/tuyến/cổng/nội dung trọng tâm. Chỉ khối đã xác định hình học được dựng vị trí.
- P1 cảnh quan/chi tiết cần khảo sát.
- P2 bổ sung sau duyệt, nội dung lịch sử hoặc nội thất chưa có quyền tiếp cận.

Không dùng danh sách làm bằng chứng rằng số lượng cây, biển, chân tảng hoặc mọi asset đã kiểm kê thực địa. Từng hàng thiếu dữ liệu và nguồn ghi trong CSV. 

