# Roadmap xây dựng và tích hợp

Thời lượng ước tính để lên kế hoạch cho nhóm nhỏ (1 designer, 1 kỹ thuật, hỗ trợ chuyên gia di sản), có thể song song. Đo thực địa và quyền sử dụng là phụ thuộc thực tế.

| Giai đoạn | Công việc | Đầu ra và nghiệm thu | Thời gian đề xuất |
|---|---|---|---:|
| 0 | Hồ sơ nghiên cứu, data normalization | Deliverables hiện tại, GIS + sources + POI + asset list + map | Hoàn thành nghiên cứu bàn làm việc |
| 1 | GIS blockout cục bộ | Import polygon/footprint, camera fit, layer IDs, top-down; Z unknown ghi rõ | 2–4 ngày |
| 2 | Xin dữ liệu Trung tâm | Ranh, tuyến, bản vẽ, ảnh trên cao có phép, survey control, scan quyền export, POI review | Phụ thuộc phản hồi, chuẩn bị 1–3 ngày |
| 3 | Khảo sát bổ sung | GCP, ảnh đa góc, danh mục số đo mái, lối đi, giếng, hố và vegetation, quyền | 1–3 buổi + xử lý 2–5 ngày |
| 4 | Alignment / high-detail | Mesh theo GIS, bản vẽ và ảnh, point cloud nếu có; kiểm tọa độ/cao độ với mốc kiểm định | 1–2 tuần |
| 5 | Web-ready asset production | GLB chunks, LOD, atlas, KTX2, mesh compression, marker anchors, manifest | 4–8 ngày |
| 6 | Pilot website | Three.js/R3F renderer, orbit/top-down, pan/zoom mobile, click marker, lazy load, panel nội dung | 4–7 ngày |
| 7 | QA di sản và thiết bị | Quản lý duyệt tuyến/tên, đối chiếu ảnh, error report, test performance-budget và accessibility | 3–5 ngày |
| 8 | Phát hành và cập nhật | Version assets, changelog, source/rights, review định kỳ theo thay đổi bảo tồn | Sau nghiệm thu |

## Mục tiêu chất lượng theo cấp

- Blockout GIS: tất cả geometry khớp snapshot nguồn, kiểm phép chiếu và scale; dung sai nội bộ conversion <0,01 m (tính toán), độ chính xác thực địa UNKNOWN.
- Cảnh phổ thông sau khảo sát: mục tiêu residual XY footprint/control point ≤0,5 m RMS, Z sàn/mái ≤0,2–0,3 m, POI điểm đứng xem ≤0,5 m, kiểm tra trên điểm độc lập. Đây là mục tiêu thiết kế, không tuyên bố đã đạt. Nếu nguồn không đủ, lưu error và gắn ESTIMATED.
- Chi tiết bảo tồn nếu có scan chuyên ngành: thống nhất mục tiêu với đơn vị di sản; có thể hướng tới 2–5 cm ở cụm hố/giếng được scan, chỉ khi phương pháp đo & coverage đạt kiểm chứng; giữ high-res source riêng.

Cập nhật snapshot theo mốc thời gian, không thay origin để giữ anchor ổn định. Bản quy hoạch bảo tàng 2025 nếu thực hiện làm version scene mới sau khi xác minh hiện trạng. POI cần fingerprint ID ổn định, sửa tên/nội dung độc lập GLB. Roadmap hiện tại mới đến nghiên cứu, bước blockout và tích hợp là công việc giai đoạn sau.

