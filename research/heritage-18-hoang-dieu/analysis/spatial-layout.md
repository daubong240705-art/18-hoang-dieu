# Bố cục không gian

![Mặt bằng OSM](../processed/annotated-maps/site-layout-osm.png)

Mặt bằng vẽ từ OSM 18/12/2026, UTM 48N trừ gốc, thước 50 m. Hình chữ L; nhánh phía tây rộng theo phía bắc, nhánh phía đông kéo xuống nam. [GEO-01](https://www.openstreetmap.org/way/1559808651).

| Đối tượng | OSM ID | Dữ liệu hình học ESTIMATED |
|---|---:|---|
| Mái A | 185531402 | Giáp phố Hoàng Diệu phía đông, MBR 141,5 × 38,5 m, 4.846,9 m², bearing lưới 6,8° |
| Mái B | 185531403 | Song song phía tây A, MBR 147,1 × 51,2 m, 5.702,5 m², bearing 5,8° |
| Dải water | 1162200226 | Giữa A/B, MBR 98,2 × 17,5 m, 1.656,1 m²; DOC-20 nêu sông cổ đào đầu Lê sơ phân cách A/B, polygon OSM là ứng viên để đối chiếu |
| Khu D | 1162175499 | Phía tây, MBR 57,7 × 44,3 m, 2.521,8 m²; tag building=yes |
| Nhà bát giác | 696389287 | Nhánh nam, MBR 21,3 × 21,2 m, 374,3 m² |
| Cổng ứng viên | node 6638972473 | 21.0365613, 105.8392779, cạnh đông nam |
| Biển chân tảng | node 6539667033 | 21.0371007, 105.8388325, phía nam B |

MBR là hình chữ nhật bao nhỏ nhất từ polygon chiếu mét, không phải kích thước xây dựng. Mái B dạng thụt/nhô, dựng theo polygon gốc. Bearing trục dài modulo 180°, không suy ra hướng mặt tiền.

## Tuyến khách và lớp dữ liệu

34 đoạn OSM gồm 23 footway paving_stones, 6 cầu footway metal, 3 steps bridge, 1 indoor corridor, 1 footway asphalt. Tổng length tim tuyến 1.873,4 m; 9 đoạn cầu/bậc tổng 403,0 m. Độ dài GIS có nhánh và đoạn nối, không phải độ dài tour. Tag layer=1 của cầu và layer=2 của mái là thứ tự chồng lấn, không phải số mét; oneway=yes chưa kiểm tra với biển chính thức.

Tuyến nội dung sơ bộ: cổng phố Hoàng Diệu → sân/lapidarium → A/B → giếng có biển xác thực → ra theo hướng được đơn vị quản lý duyệt. Chưa phát hành chỉ đường động; các phần hố chỉ quan sát từ sàn. C/D, nhà bát giác và các hành lang indoor/access chưa xác minh; dữ liệu private/no được loại khỏi lớp tuyến.

![Chồng ảnh vệ tinh](../processed/annotated-maps/site-satellite-overlay.png)

Sentinel-2 RGB 28/11/2026 có hai dải sáng kéo dài trùng ở mức khu vực với A/B; phía tây nhiều mảng xanh. Pixel 10 m giới hạn mép mái và cây từng cá thể; không đo kích thước giếng, cột, lan can trên raster. [GEO-03](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_48QWJ_20261128_0_L2A).

## Đối chiếu mặt bằng từ nhiều thời kỳ

| Nguồn | Mốc thời gian | Mức dùng |
|---|---|---|
| [PLAN-01, UNESCO Image 13 PDF p.54](https://whc.unesco.org/document/224054#page=54) | Báo cáo 2025, ngày lập plan UNKNOWN | Layout hố khảo cổ trên nền bản đồ. Image 14 là giả thuyết phục dựng. |
| [PLAN-02, Viện Kiến trúc Quốc gia p.4](https://vienkientrucquocgia.gov.vn/wp-content/uploads/2020/03/1.D%E1%BB%B0-%C3%81N-%C4%90%E1%BB%80-T%C3%80I-NGHI%C3%8AN-C%E1%BB%A8U-KHOA-H%E1%BB%8CC.pdf#page=4) | Sơ đồ gốc chưa xác định ngày | Nhãn A/B/C/D và lưới hố, đường phố; so sánh phân khu lịch sử. |
| [PLAN-03, đồ án p.3](https://vienkientrucquocgia.gov.vn/wp-content/uploads/2020/03/2.QUY-HO%E1%BA%A0CH-%C4%90%C3%94-TH%E1%BB%8A-N%C3%94NG-TH%C3%94N.pdf#page=3) | 2011–2012 | Phương án quy hoạch, nhắc nhà bát giác; không số hóa mới xây như hiện trạng. |
| [PLAN-04, VNCC p.32](https://vncc.vn/wp-content/uploads/2023/06/8.2022_Slide-Thi-tuyen-kien-truc_Architectural-scheme-competition.pdf#page=32) | Thi tuyển 2014 | Đề xuất công trình bảo tàng, hình render. |
| [PLAN-07, UNESCO Image 15 p.55](https://whc.unesco.org/document/224054#page=55) | 2025 | Dự án bảo tàng được tư vấn, chưa xác định thi công đến 12/2026. |
| [PLAN-05, UNESCO Maps](https://whc.unesco.org/en/list/1328/maps/) và [PLAN-06](https://ebrochure.vietnamtourism.gov.vn/wp-content/uploads/flipbook/14/files/downloads/DSTGVN-145x210-1403.pdf#page=10) | Bản đồ tổng thể | Định vị khu 18 trong toàn di sản; thiếu nội bộ. |
| [IMG-16, ảnh biển có sơ đồ](https://www.vietnam.vn/en/can-canh-bau-vat-ngan-nam-tuoi-tai-khu-khao-co-hoang-thanh-thang-long-2) | Chùm ảnh Lao Động 08/05/2023, đăng lại 2025 | Có sơ đồ/biển chỉ dẫn khách Việt–Anh; mốc ngày lập sơ đồ gốc và ảnh thẳng đọc đủ chi tiết cần thu. |

Sơ đồ lịch sử khác sơ đồ tham quan hiện nay. Không có bản vẽ hoàn công/có mốc CRS, không nắn ảnh lịch sử thành polygon giả. Bản đồ OSM là nền khả dụng cho blockout và kiểm tra bằng ảnh mới.

DOC-20 mô tả A/B có diện tích gần 11.600 m², chênh tổng hai roof footprint 10.549,4 m² do đối tượng đo có thể khác. Chùm ảnh ghi dòng sông cổ ngăn hai khu, mô hình trưng bày khung nhà 13 gian ở phần trong cùng A/B và khu C (nhà bát giác thời Lý) đóng tạm khi chụp. Gắn dải water ứng viên POI-17 và ghi C/nhà bát giác hạn chế tại mốc tháng 5/2023; xác nhận tiếp cận hiện hành. [DOC-20](https://danviet.vn/hinh-anh-quy-ve-hien-vat-tai-khu-khao-co-hoang-thanh-thang-long-20230504105827862-d1091537.html).

