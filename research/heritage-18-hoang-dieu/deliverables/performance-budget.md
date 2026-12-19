# Ngân sách hiệu năng đề xuất

Các chỉ tiêu dùng để lập kế hoạch thiết kế; chưa có mô hình thực tế hay benchmark. Mục tiêu website tải nhanh, điều khiển bản đồ được cả trên điện thoại tầm trung và máy tính. Kiểm thử trên máy thực và điều chỉnh.

| Chỉ tiêu | Mobile trung bình | Desktop |
|---|---:|---:|
| GLB base + LOD0 initial (nén) | ≤ 4 MB | ≤ 6 MB |
| Tổng dữ liệu scene tải theo nhu cầu (nén) | ≤ 20 MB | ≤ 40 MB |
| Triangle trên camera mỗi frame, scene thường | ≤ 120k | ≤ 250k |
| Cận POI (đã culling) | ≤ 180k | ≤ 400k |
| Draw calls (steady frame) | ≤ 90 (hard target 120) | ≤ 160 (hard target 220) |
| Texture phổ biến | 512–1024 px, 2048 cho atlas chính nếu cần | 1024–2048, 4096 chỉ thử cho asset đặc biệt |
| GPU texture memory ước tính | ≤ 96 MB | ≤ 256 MB |
| Frame rate mục tiêu | ≥30 FPS (p95 frame time ≤33,3 ms) | ≥55 FPS (p95 ≤18,2 ms), hướng tới 60 |
| Initial map ready, sau khi shell tải (điều kiện thử) | ≤6 s, mạng 10 Mbps/latency 100ms | ≤4 s, mạng 25 Mbps/latency 40ms |

## Phân bổ tam giác theo lớp (visible, mục tiêu mobile/desktop thông thường)

| Lớp | Mobile | Desktop |
|---|---:|---:|
| Terrain + sân + đường | 10k | 20k |
| Hai mái, cột, giàn LOD thường | 25k | 55k |
| Nền/hố/giếng/chân tảng đang hiện | 35k | 70k |
| Nhà phụ/cổng | 12k | 25k |
| Vegetation instancing (triangle hiển thị) | 20k | 45k |
| Hàng rào/lan can/biển/tiện ích | 15k | 30k |
| Marker/feature khác | 3k | 5k |
| **Tổng** | **120k** | **250k** |

Budget toàn scene có thể lớn hơn do LOD ngoài frustum, nhưng giới hạn frame phải được kiểm qua renderer.info.render.triangles/calls. 
- LOD0 toàn khu mesh thấp, roof envelope, cỏ; LOD1 chi tiết từ khoảng distance 30–120 m dự kiến; LOD2 gần POI (<30–40 m tùy kích thước/chiếu màn hình). Dùng hysteresis khoảng 10–20% để tránh nhấp nháy. Culling theo cluster. 
- GLB meshopt (EXT_meshopt_compression) hoặc Draco (KHR_draco_mesh_compression) sau test decode; mỗi asset chọn một. Quantization 16-bit vị trí phù hợp bounding box cục bộ nếu sai số kiểm đạt mục tiêu, ưu tiên preserve edge/texture UV.
- Texture KTX2/Basis Universal ETC1S cho basecolor/cỏ, UASTC khi normal cần chất lượng; fallback PNG/JPEG/WebP đã kiểm nếu không nén GPU. Mipmap, atlas, GPU transcoding. 1024px RGBA uncompressed 4 MiB chưa mip, ~5,33 MiB có mip; budget theo VRAM thực, không theo kích cỡ file.
- Chunk base, roof A/B, walkway, landscape, khu khảo cổ từng nhóm. Initial chỉ base + hai mái LOD0 + đường + marker đủ xem; lazy load LOD1/2 theo camera/POI, prefetch cạnh gần. Hủy request không cần, dispose geometry/material/texture khi đổi cụm, giới hạn concurrent requests.
- Baked AO, một directional light chính và ambient; shadow map mobile 1024 hoặc tắt với fallback AO, desktop 2048. Giới hạn transparency mái khi fade; sắp xếp render order và tránh lớp chồng. 
- Instancing cột, giàn, cây, rào và marker; merge static theo material trong mỗi chunk, không merge hết toàn scene làm mất culling và chọn node. DPR mobile cap khoảng 1–1,5, adaptive nếu frame time tăng.

## Phương pháp kiểm chứng

Benchmark cảnh default fit, top-down, zoom sát mái và hố (roof hide), pan quanh toàn khu, mở/đóng panel/lazy load. 3 lần cold-cache và warm-cache, đo initial bytes, map-ready, p50/p95 frame time trên khoảng 60 giây, memory, drawcalls, triangles, decode/network waterfall, thời gian đến tương tác đầu tiên. Máy desktop và 2 mobile GPU khác nhau, portrait/landscape, cảm ứng pinch, mất WebGL context/recover. Nếu vượt budget, ưu tiên giảm LOD xa, texture-resident, drawcall; không giảm chi tiết POI có chứng cứ.

