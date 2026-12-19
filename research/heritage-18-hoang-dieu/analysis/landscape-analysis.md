# Địa hình và cảnh quan

Copernicus GLO-30 DSM 1 arc-second (xấp xỉ 30 m), release 2021 nguồn thu chủ yếu 2011–2015. Cắt theo OSM, có 47 cell hợp lệ có tâm trong ranh, min 4,72 m, max 17,46 m, trung vị 11,73 m, hệ cao EGM2008. DSM gồm cây, mái và vật thể mặt đất. Không tính độ sâu hố hay chiều cao mái bằng min/max. Mốc nền sân, cao độ sàn, mép và đáy hố cần khảo sát. [GEO-02](https://registry.opendata.aws/copernicus-dem/).

![Ảnh DSM](../processed/annotated-maps/site-dsm-preview.png)

20 đối tượng vegetation OSM, gồm vùng grass/garden/wood và node tree. Tổng diện tích polygon cây/cỏ 20.111 m² (có thể chồng lấn, không phải tỷ lệ phủ xanh chính thức). Sentinel-2 cho thấy mảng xanh phía tây, sân phía nam. Vị trí cây đơn, loài, đường kính tán, chiều cao chưa đủ. Dùng instancing khi xác nhận khảo sát.

OSM natural=water có dải giữa A/B (way 1162200226, 1.656,1 m²) và một vùng nhỏ phía nam. DOC-20 tháng 5/2023 nêu sông cổ đào đầu Lê sơ làm ranh phân cách A/B, DOC-18 2019 mô tả mảng nước giữa hai khu. Tương quan CORROBORATED, polygon water hiện tại là ứng viên, độ sâu và ranh khảo cổ chưa xác định. Dấu tích hồ Trần trong DOC-19 cần định vị độc lập. 9 đường ranh/tường OSM có hình học nhưng thiếu chiều cao và vật liệu. Ảnh IMG-01 có thùng rác và lan can; IMG-02 thể hiện nền sỏi và tường gạch năm 2010. Tiện ích OSM ghi nhà vệ sinh, cafe, vending, ticket; xác nhận tại hiện trường trước đặt POI tiện ích.

Dựng terrain theo ranh polygon và datum cục bộ, các mesh sân/lối đi/cỏ tách lớp. Chỉ đặt tree instance tại node đã map khi blockout, thể hiện vùng tán tổng thể theo polygon và ảnh. Cần ảnh bốn hướng của sân, mặt lát, dải nước, cây thân/tán, cổng/lan can. Dữ liệu hình học ở [spatial objects](../datasets/spatial-objects.json); [GEO-01](https://www.openstreetmap.org/way/1559808651), [GEO-03](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_48QWJ_20261128_0_L2A), [IMG-01](https://www.flickr.com/photos/isapisa/44506687740/).

