"""Create the source catalog, POI register, and asset list from investigated references."""
from pathlib import Path
import csv
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "datasets"
NORM = ROOT / "processed/normalized-geodata"
DATE = "2026-12-18"
SOURCES = []
IMAGES = []
VIDEOS = []


def source(id, title, url, author, date, kind, rights, area, purpose, confidence,
           local="", limits="", license_url="", status="REFERENCE_LINK", direct_url=""):
    item = dict(id=id, title=title, url=url, author=author, publication_or_capture_date=date,
                accessed=DATE, resource_type=kind, license=rights, license_url=license_url,
                site_area=area, intended_use=purpose, confidence=confidence, local_path=local,
                limitations=limits, status=status, direct_url=direct_url)
    SOURCES.append(item)
    return item


def img(id, title, url, author, date, rights, area, view, observation, confidence,
        local="", limits="", license_url="", status="REFERENCE_LINK", direct_url="",
        priority="P1"):
    item = source(id, title, url, author, date, "image", rights, area, observation, confidence,
                  local, limits, license_url, status, direct_url)
    IMAGES.append({**item, "view": view, "modeling_priority": priority})


def video(id, title, url, author, date, area, angle, purpose, confidence, priority,
          limits=""):
    item = source(id, title, url, author, date, "video", "UNKNOWN (YouTube; xem tại nguồn)",
                  area, purpose, confidence, limits=limits, status="REFERENCE_LINK")
    VIDEOS.append({**item, "useful_start": "", "useful_end": "", "angle_to_check": angle,
                   "priority": priority, "timestamp_status":"UNKNOWN — chưa kiểm tra khung hình",
                   "keyframe_path": ""})


NO_LICENSE = "UNKNOWN — quyền tái sử dụng chưa xác nhận"
REF_LIMIT = "Xem tại nguồn, xin phép trước khi sao chép hoặc tích hợp tài sản."
CC_BY_SA = "CC BY-SA"
OSM = "https://www.openstreetmap.org/copyright"
UNESCO23 = "https://whc.unesco.org/document/206229"
UNESCO25 = "https://whc.unesco.org/document/224054"
VI = "https://hoangthanhthanglong.vn/di-tich-khao-co-hoc-18-hoang-dieu/"
EN = "https://hoangthanhthanglong.vn/en/18-hoang-dieu-archaeological-monuments/"
DEM = "Copernicus_DSM_COG_10_N21_00_E105_00_DEM"
S2 = "https://sentinel-cogs.s3.us-west-2.amazonaws.com/sentinel-s2-l2a-cogs/48/Q/WJ/2026/11/S2B_48QWJ_20261128_0_L2A/TCI.tif"
DEM_LICENSE = "https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM"

source("GEO-01","OSM way 1559808651 v2 và snapshot bbox","https://www.openstreetmap.org/way/1559808651",
       "OpenStreetMap contributors","2026-11-21 (way v2); snapshot 2026-12-18","GIS","ODbL 1.0",
       "Toàn khu, dữ liệu nguồn bbox có vùng lân cận","Footprint, ranh, tuyến, cây, bảng, node; tọa độ gốc",
       "ESTIMATED","raw/geospatial/osm-boundary-full.json; raw/geospatial/osm-bbox.json",
       "Hình học do cộng đồng cập nhật; không phải ranh pháp lý; giữ nguyên bản, lọc phạm vi ở processed. © OpenStreetMap contributors.",OSM,"DOWNLOADED",
       "https://api.openstreetmap.org/api/0.6/way/1559808651/full.json; https://api.openstreetmap.org/api/0.6/map.json?bbox=105.8369231,21.036356,105.8395362,21.0387575")
source("GEO-02","Copernicus GLO-30 Public DSM, tile N21 E105",
       "https://registry.opendata.aws/copernicus-dem/","European Union / ESA; DLR / Airbus; AWS Sinergise",
       "2021 release (thu nhận khoảng 2011–2015)","DSM","Copernicus WorldDEM-30 free license",
       "Tile 1° chứa khu nghiên cứu","Tham chiếu cao độ bề mặt thô; raster cắt theo polygon",
       "ESTIMATED","raw/geospatial/"+DEM+".tif; processed/normalized-geodata/site-dsm-glo30.tif",
       "1 arc-second; gồm mái và cây; EGM2008; yêu cầu notice và điều khoản nguồn.",DEM_LICENSE,"DOWNLOADED",
       "https://copernicus-dem-30m.s3.amazonaws.com/"+DEM+"/"+DEM+".tif")
source("GEO-03","Sentinel-2 L2A S2B_48QWJ_20261128_0_L2A TCI",
       "https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_48QWJ_20261128_0_L2A",
       "Copernicus Sentinel-2 / ESA, Element84 Earth Search","2026-11-28T03:42:19.229Z",
       "satellite","Copernicus Sentinel free, full, open data","Toàn khu",
       "RGB 10 m/pixel, đối chiếu hai dải mái và khối cây xanh", "CORROBORATED",
       "raw/satellite/earth-search-results.json; processed/normalized-geodata/sentinel-2-20261128-tci.tif; processed/reference-images/sentinel-2-20261128-tci.png",
       "1.48% mây toàn scene; chỉ tải cửa sổ pixel gốc từ COG, không lưu cả tile; không đủ phân giải cho hố khai quật; Contains modified Copernicus Sentinel data 2026.",
       "https://registry.opendata.aws/sentinel-2-l2a-cogs/","WINDOW_DOWNLOADED",S2)
source("GEO-04","Mapcarta — khu khảo cổ học 18 Hoàng Diệu","https://mapcarta.com/vi/W1559808651",
       "Mapcarta / OpenStreetMap contributors","UNKNOWN","map_index",NO_LICENSE,"Toàn khu",
       "Kiểm tra ID way, điểm nhãn 21.03756, 105.83823","ESTIMATED",
       limits="Cùng nguồn OSM, không phải kiểm chứng độc lập; chỉ dẫn link.")
source("DOC-01","Di tích khảo cổ học 18 Hoàng Diệu",VI,"Trung tâm Bảo tồn Di sản Thăng Long – Hà Nội",
       "2023 (trang đăng lại; nội dung nhiều mốc cũ)","official_document",NO_LICENSE,"A, B, C, D",
       "Lịch sử, vị trí tương đối, kích thước kiến trúc khảo cổ, hiện vật phát hiện","VERIFIED",limits=REF_LIMIT)
source("DOC-02","18 Hoang Dieu archaeological monuments",EN,"Thang Long – Hanoi Heritage Conservation Centre",
       "2013-08-22","official_document",NO_LICENSE,"A, B, C, D",
       "Tên tiếng Anh Zone A–D; đối chiếu nội dung DOC-01","VERIFIED",limits="Bản tiếng Anh cùng tổ chức, không độc lập; "+REF_LIMIT)
source("DOC-03","Khu di tích khảo cổ học Hoàng thành Thăng Long",
       "https://hoangthanhthanglong.vn/khu-di-tich-khao-co-hoc-hoang-thanh-thang-long/",
       "Trung tâm Bảo tồn Di sản Thăng Long – Hà Nội","2013-09-23","official_document",NO_LICENSE,
       "Cổng 18 Hoàng Diệu, tổng mặt bằng","Địa chỉ, mở cửa 2010, diện tích nhiệm vụ quy hoạch 45.380 m²",
       "VERIFIED",limits="Công bố lịch sử, quy hoạch; không xác nhận toàn bộ tuyến hiện tại. "+REF_LIMIT)
source("DOC-04","Joint UNESCO/ICOMOS Advisory Mission July 2023, pp. 26–29",UNESCO23+"#page=26",
       "UNESCO/ICOMOS","2023-07-05–09 (khảo sát); thăm đêm 07/07","official_report",NO_LICENSE,
       "Hai mái tạm, sàn tham quan, giếng, lapidarium, thuyền",
       "Bằng chứng hiện trạng lúc khảo sát, lưu ý thuyền được tái lấp","VERIFIED",
       limits="Quan sát ngắn ban đêm; xem trang PDF 26–29, hình giếng trang 27; "+REF_LIMIT)
source("DOC-05","Joint WHC/ICOMOS Advisory Mission July 2025, mục 4.4",UNESCO25+"#page=52",
       "UNESCO/ICOMOS","2025-07-20–26","official_report",NO_LICENSE,"18 Hoàng Diệu",
       "Tách phương án bảo tàng mới khỏi hiện trạng; Figure/Image 13–15","VERIFIED",
       limits="Ý tưởng thiết kế và thảo luận, trạng thái thi công 12/2026 chưa xác nhận. "+REF_LIMIT)
source("DOC-06","Khu di tích 18 Hoàng Diệu đã được giao cho Hà Nội",
       "https://baotanglichsu.vn/vi/Articles/3091/5528/khu-di-tich-18-hoang-dieu-dja-duoc-giao-cho-ha-noi.html",
       "Bảo tàng Lịch sử Quốc gia","2009 (biên bản ngày 19/05/2009)","official_document",NO_LICENSE,
       "Khu đất bàn giao","Diện tích 45.383,1 m², 4 phố giới hạn và phần loại trừ dự án Quốc hội",
       "VERIFIED",limits="Diện tích lịch sử, không dùng để ép polygon OSM. "+REF_LIMIT)
source("DOC-07","ICOMOS/WHC report — mô tả khu khảo cổ hình chữ L",
       "https://whc.unesco.org/document/152382#page=2","UNESCO/ICOMOS","2016","official_report",NO_LICENSE,
       "Toàn khu","Đối chiếu hình chữ L, phía tây Hoàng Diệu","VERIFIED",limits=REF_LIMIT)
source("DOC-08","Bảo tồn di sản trong không gian số",
       "https://bvhttdl.gov.vn/Pages/chi-tiet.aspx?url=%2Fbao-ton-di-san-trong-khong-gian-so-20251128063137837.htm",
       "Bộ Văn hóa, Thể thao và Du lịch","2025-11-28","digitization_report",NO_LICENSE,"18 Hoàng Diệu",
       "Xác nhận hoạt động tham quan 3D, số hóa di tích và bản vẽ; đầu mối xin dữ liệu","VERIFIED",
       limits="Chưa có mesh, point cloud, CRS, giấy phép hoặc link tải. "+REF_LIMIT)
source("DOC-09","Thông báo mở cửa một số điểm ngày 28–29/11/2025",
       "https://hoangthanhthanglong.vn/khu-trung-tam-hoang-thanh-thang-long-tran-trong-thong-bao/",
       "Trung tâm Bảo tồn Di sản Thăng Long – Hà Nội","2025-11","official_notice",NO_LICENSE,"18 Hoàng Diệu",
       "Bằng chứng khu khảo cổ có đón khách ở thời điểm công bố","VERIFIED",limits="Không suy ra giờ mở cửa hoặc phân luồng hiện nay.")
source("DOC-10","Bàn giao mặt bằng di tích khu D",
       "https://vnmh.com.vn/vi/Articles/3091/16245/ban-giao-mat-bang-di-tich-khu-d-hoang-thanh-thang-long.html",
       "Bảo tàng Lịch sử Quốc gia","2014-04","official_document",NO_LICENSE,"Khu C/D",
       "Bàn giao khu D, chuyển di vật C–D sang B và Thành cổ","VERIFIED",limits="Không suy ra D được tham quan; hiện vật đã chuyển.")
source("DOC-11","Decoding Thang Long Imperial Citadel night tour",
       "https://en.vietnamplus.vn/decoding-thang-long-imperial-citadel-night-tour-thrills-tourists-post284627.vnp",
       "TTXVN / VietnamPlus","2024-04-02","news",NO_LICENSE,"18 Hoàng Diệu (một chặng)",
       "Đối chiếu tuyến tour đêm có chặng khảo cổ","CORROBORATED",limits=REF_LIMIT)
source("DOC-12","Khu di tích Hoàng Thành đã có mái che",
       "https://www.sggp.org.vn/khu-di-tich-hoang-thanh-da-co-mai-che-post130971.html",
       "Báo Sài Gòn Giải Phóng","2006-01-17","news",NO_LICENSE,"Khu mái che",
       "Lịch sử mái che tạm, thoát nước, bảo tồn","CORROBORATED",limits="Mốc xây dựng cũ; không lấy kích thước hiện tại.")
source("DOC-13","Phát hiện giữa Hoàng Thành một con thuyền cổ",
       "https://www.sggp.org.vn/phat-hien-giua-hoang-thanh-mot-con-thuyen-co-post170748.html",
       "Báo Sài Gòn Giải Phóng","2006-01","news",NO_LICENSE,"Thuyền tại 18 Hoàng Diệu",
       "Tư liệu phát hiện và hình thức giới thiệu năm 2006","CORROBORATED",
       limits="DOC-04 xác nhận hiện vật được tái lấp năm 2023; chưa xác nhận hình thức trưng bày mới.")
source("DOC-14","Để di sản Hoàng Thành Thăng Long là điểm đến hấp dẫn",
       "https://thanglong.chinhphu.vn/de-di-san-hoang-thanh-thang-long-la-diem-den-hap-dan-103241206142112481.htm",
       "Cổng thông tin Chính phủ / Minh Thúy","2024-12-06","digitization_report",NO_LICENSE,"18 Hoàng Diệu",
       "Đối chiếu chương trình tham quan 3D đã được công bố","VERIFIED",limits=REF_LIMIT)
source("DOC-15","Tour đêm Hoàng thành Thăng Long",
       "https://vietnammedia.vnanet.vn/longform/du-lich-dem-ha-noi-khi-di-san-thuc-giac-166913.htm",
       "TTXVN","2025 (ngày chi tiết chưa kiểm tra)","news",NO_LICENSE,"Giếng cổ thời Trần",
       "Nguồn lịch sử hoạt động tour tại giếng","CORROBORATED",limits="Không đồng nhất mọi giếng cổ với giếng có tên thương mại.")
source("DOC-16","Tư liệu khảo cổ Đại La",
       "https://hoangthanhthanglong.vn/tang-van-hoa-thoi-tien-thang-long/",
       "Trung tâm Bảo tồn Di sản Thăng Long – Hà Nội","2023","official_document",NO_LICENSE,"Tầng Đại La",
       "Đối chiếu dấu tích giếng Đại La và các lớp khảo cổ","VERIFIED",
       limits="Vị trí giếng riêng lẻ và tình trạng trưng bày cần xác minh.")
source("DOC-17","Thi thiết kế Khu di tích khảo cổ học 18 Hoàng Diệu",
       "https://hoangthanhthanglong.vn/thi-thiet-ke-khu-di-tich-khao-co-hoc-18-hoang-dieu/",
       "Trung tâm Bảo tồn Di sản Thăng Long – Hà Nội","2014","official_document",NO_LICENSE,"Toàn khu",
       "Diện tích khai quật 19.000 m² giai đoạn 12/2002–03/2004; hình tài liệu",
       "VERIFIED",limits="Diện tích khai quật theo giai đoạn, khác diện tích khu đất.")
source("DOC-18","Chùm ảnh bên trong khu khảo cổ khổng lồ giữa trung tâm Hà Nội",
       "https://redsvn.net/chum-anh-ben-trong-khu-khao-co-khong-lo-giua-trung-tam-ha-noi/",
       "Redsvn đăng lại theo Kiến Thức","2019-10-27 (cập nhật 2020-11-16)","photo_report",NO_LICENSE,
       "A/B, dải nước giữa hai khu","Đối chiếu hai khu A/B phục vụ khách ở thời điểm bài, hồ nước phân cách",
       "CORROBORATED",limits="Nguồn ảnh không có phép tái sử dụng xác nhận; mốc 2019.")
source("DOC-19","Cận cảnh báu vật ngàn năm tuổi tại Khu khảo cổ Hoàng thành Thăng Long",
       "https://www.vietnam.vn/anh-can-canh-bau-vat-ngan-nam-tuoi-tai-khu-khao-co-hoang-thanh-thang-long",
       "Báo Lao Động / Vietnam.vn","2023-05-08 (bản đăng lại 2025-08-06 cùng nguồn)",
       "photo_report",NO_LICENSE,"Biển hướng dẫn, khu trưng bày, giếng Trần, cống Lý, hồ Trần",
       "Sơ đồ trên biển, diện tích ghi biển 45.532 m², giếng Trần 2,4 m, tên dấu tích tại điểm xem",
       "CORROBORATED",limits="Hai bản đăng cùng một nguồn, không coi 2025 là ngày chụp. Không có quyền sao chép.",
       direct_url="https://laodong.vn/photo/can-canh-bau-vat-ngan-nam-tuoi-tai-khu-khao-co-hoang-thanh-thang-long-1189286.ldo")
source("DOC-20","Hình ảnh về hiện vật tại khu khảo cổ Hoàng thành Thăng Long",
       "https://danviet.vn/hinh-anh-quy-ve-hien-vat-tai-khu-khao-co-hoang-thanh-thang-long-20230504105827862-d1091537.html",
       "Nguyễn Tùng / Dân Việt","2023-05-04","photo_report","All rights reserved; cần đồng ý bằng văn bản",
       "A/B, C, giếng Trần, dải sông cổ, mô hình khung nhà",
       "Ảnh 2,4,5,7,9,11; giếng Trần 2,4 m và C/nhà bát giác đóng tạm lúc chụp",
       "CORROBORATED",limits="Trạng thái tiếp cận chỉ tại mốc 2023; không coi ảnh mô hình khung nhà là cung điện thật.")
source("PLAN-01","Sơ đồ hố khai quật, Image 13",UNESCO25+"#page=54",
       "State Party Việt Nam, UNESCO/ICOMOS","2025 report; ngày bản vẽ UNKNOWN","excavation_plan",NO_LICENSE,
       "Các hố khảo cổ 18 Hoàng Diệu","Lưới hố khảo cổ, đối chiếu A/B/C/D; hình 14 là giả thuyết phục dựng",
       "VERIFIED",limits="Không phải bản vẽ hoàn công hiện trạng. "+REF_LIMIT)
source("PLAN-02","Đề tài NCKH — sơ đồ vị trí A/B/C/D và các hố (PDF p.4)",
       "https://vienkientrucquocgia.gov.vn/wp-content/uploads/2020/03/1.D%E1%BB%B0-%C3%81N-%C4%90%E1%BB%80-T%C3%80I-NGHI%C3%8AN-C%E1%BB%A8U-KHOA-H%E1%BB%8CC.pdf#page=4",
       "Viện Kiến trúc Quốc gia","UNKNOWN (ấn phẩm khoảng 2015)","excavation_plan",NO_LICENSE,"A/B/C/D",
       "Đối chiếu tên hố và bố cục lịch sử","CORROBORATED",limits="Không rõ ngày lập sơ đồ gốc; phối cảnh trên cùng trang là phương án. "+REF_LIMIT)
source("PLAN-03","Quy hoạch chi tiết bảo tồn, tôn tạo — PDF p.3",
       "https://vienkientrucquocgia.gov.vn/wp-content/uploads/2020/03/2.QUY-HO%E1%BA%A0CH-%C4%90%C3%94-TH%E1%BB%8A-N%C3%94NG-TH%C3%94N.pdf#page=3",
       "Viện Kiến trúc Quốc gia","2011–2012 (đồ án)","planning_proposal",NO_LICENSE,"Toàn khu",
       "Định hướng cảnh quan, vùng C4–C6 và dấu tích nhà bát giác",
       "VERIFIED",limits="Bản vẽ quy hoạch/đề xuất, không dùng footprint hiện trạng; "+REF_LIMIT)
source("PLAN-04","VNCC — phương án thi tuyển kiến trúc 18 Hoàng Diệu, trang 32",
       "https://vncc.vn/wp-content/uploads/2023/06/8.2022_Slide-Thi-tuyen-kien-truc_Architectural-scheme-competition.pdf#page=32",
       "VNCC","2014 (đề xuất), 2023 (tệp công bố)","architectural_proposal",NO_LICENSE,"Toàn khu",
       "Nhận diện các phối cảnh tương lai để tránh dùng nhầm", "VERIFIED",
       limits="Hình render, không phải ảnh flycam. "+REF_LIMIT)
source("PLAN-05","Central Sector of Imperial Citadel of Thang Long — Maps",
       "https://whc.unesco.org/en/list/1328/maps/","UNESCO WHC","UNKNOWN","official_map",NO_LICENSE,
       "Di sản tổng thể, đối chiếu riêng phần 18 Hoàng Diệu","Phân biệt ranh di sản UNESCO với ranh mô hình",
       "VERIFIED",limits="Toàn bộ khu trung tâm rộng hơn phạm vi nhiệm vụ. "+REF_LIMIT)
source("PLAN-06","Sơ đồ Hoàng thành Thăng Long, ấn phẩm du lịch trang 10",
       "https://ebrochure.vietnamtourism.gov.vn/wp-content/uploads/flipbook/14/files/downloads/DSTGVN-145x210-1403.pdf#page=10",
       "Cơ quan du lịch Việt Nam","2022 (ước theo ấn phẩm)","visitor_map",NO_LICENSE,"Tổng thể, vị trí 18 Hoàng Diệu",
       "Xác định khu khảo cổ riêng bên kia phố Hoàng Diệu", "CORROBORATED",
       limits="Không có chi tiết tuyến trong 18 Hoàng Diệu. "+REF_LIMIT)
source("PLAN-07","Quy hoạch bảo tồn — Museum proposal, Image 15",UNESCO25+"#page=55",
       "State Party Việt Nam / UNESCO/ICOMOS","2025","planning_proposal",NO_LICENSE,"Toàn khu",
       "So sánh dự án bảo tàng mới với footprint mái đang được OSM ghi nhận","VERIFIED",limits=REF_LIMIT)

img("IMG-01","Hoang Thanh Historical Site (44506687740)","https://www.flickr.com/photos/isapisa/44506687740/",
    "Isabell Schulz","2018-12-14","CC BY-SA 2.0","Bên trong mái khảo cổ, chưa biết A/B",
    "Tầm mắt từ sàn, phối cảnh dọc","Khung thép sẫm, mái tôn/tấm xanh lam và dải sáng, thanh giàn chéo, trụ trắng, nền gạch/đất, lan can",
    "CORROBORATED","raw/ground-photos/Isabell_Schulz_44506687740.jpg",
    "Bản ảnh 1024px do Flickr cung cấp, đã xem ảnh; dùng tham chiếu vật liệu, không xác định chiều cao; ghi credit, tuân thủ SA.",
    "https://creativecommons.org/licenses/by-sa/2.0/","DOWNLOADED",
    "https://live.staticflickr.com/4904/44506687740_a29345a68f_b.jpg")
img("IMG-02","18 Hoang Dieu Archaeological Site, Hà Nội — DSC05288","https://www.flickr.com/photos/gavinkwhite/5328800665",
    "Gavin White","2010-10-19","CC BY-NC-ND 2.0","Bãi trưng bày đá và gạch (2010)",
    "Mặt trước / tầm mắt","Tường gạch nhiều sắc nâu, bệ và chân tảng đá trên nền sỏi, lối bê tông",
    "CORROBORATED","raw/ground-photos/Gavin_White_5328800665.jpg",
    "Bản Flickr 1024px nguyên byte; chỉ xem nội bộ phi thương mại, không tạo texture/crop/phái sinh; chưa xác nhận bố trí hiện tại.",
    "https://creativecommons.org/licenses/by-nc-nd/2.0/","DOWNLOADED",
    "https://live.staticflickr.com/5125/5328800665_3c7667c549_b.jpg",priority="P2")
img("IMG-03","18 Hoang Dieu Archaeological Site — DSC05291","https://www.flickr.com/photos/gavinkwhite/5329414010",
    "Gavin White","2010 (cùng bộ ảnh Flickr)","CC BY-NC-ND 2.0","Hiện vật trưng bày (vị trí UNKNOWN)",
    "Cận cảnh","Đồ gốm/đất nung trang trí hình lá đề; không gán vị trí hoặc niên đại",
    "UNKNOWN","raw/ground-photos/Gavin_White_5329414010.jpg",
    "Ảnh lịch sử ngoài phạm vi mô hình không gian, giữ để đối chiếu; không đưa vào scene.",
    "https://creativecommons.org/licenses/by-nc-nd/2.0/","EXCLUDED_FROM_MODEL",
    "https://live.staticflickr.com/5048/5329414010_0ef5154562_b.jpg",priority="P3")
img("IMG-04","18 Hoang Dieu Archaeological Site — DSC05290","https://www.flickr.com/photos/gavinkwhite/5329412742",
    "Gavin White","2010 (cùng bộ ảnh Flickr)","CC BY-NC-ND 2.0","Kho bảo quản lịch sử",
    "Cận cảnh","Ảnh kệ hộp, không có giá trị định vị tham quan hiện tại","UNKNOWN",
    "raw/ground-photos/Gavin_White_5329412742.jpg",
    "Loại khỏi scene và reference board; không suy ra vị trí kho hiện tại.",
    "https://creativecommons.org/licenses/by-nc-nd/2.0/","EXCLUDED_FROM_MODEL",
    "https://live.staticflickr.com/5041/5329412742_7d83e7e670_b.jpg",priority="P3")
img("IMG-05","Hanoi Citadel Covered Excavation.jpg","https://commons.wikimedia.org/wiki/File:Hanoi_Citadel_Covered_Excavation.jpg",
    "Chrisvomberg","2011-02-07","CC BY-SA 3.0","Mái che 18 Hoàng Diệu","UNKNOWN",
    "Ứng viên tham chiếu mái và khai quật","ESTIMATED",limits="Metadata xác thực từ Commons; tải ảnh gặp HTTP 429, chưa kiểm tra pixel.",
    license_url="https://creativecommons.org/licenses/by-sa/3.0/",status="LICENSED_DOWNLOAD_BLOCKED")
for n in range(1,5):
    times = ["13:41:00","13:42:09","13:43:58","13:46:47"]
    img(f"IMG-{5+n:02d}",f"Hoang Thanh Historical Site {n}.jpg",
        f"https://commons.wikimedia.org/wiki/File:Hoang_Thanh_Historical_Site_{n}.jpg",
        "Christophe95",f"2018-08-04 {times[n-1]}","CC BY-SA 4.0","Khu mái che 18 Hoàng Diệu",
        "UNKNOWN, ảnh cùng chuyến chụp","Bộ ảnh ứng viên bổ sung nhiều góc, kiểm tra cột/mái/gờ nền khi tải được",
        "ESTIMATED",limits="Metadata Commons đã lưu; HTTP 429 đối với file gốc, chưa đối chiếu nội dung ảnh.",
        license_url="https://creativecommons.org/licenses/by-sa/4.0/",status="LICENSED_DOWNLOAD_BLOCKED")
img("IMG-10","Giếng thời Trần, báo cáo UNESCO 2023",UNESCO23+"#page=27",
    "UNESCO / N. Hayashi","2023-07","© UNESCO2023_N. HAYASHI, quyền tái sử dụng UNKNOWN","Giếng cổ",
    "Nhìn qua miệng giếng","Vành phiến đá xám, thành gạch nâu đỏ, nước sâu và biển tên tiếng Anh",
    "VERIFIED",limits="Chỉ tham chiếu tại nguồn; vị trí tọa độ giếng UNKNOWN.")
img("IMG-11","Dấu tích khảo cổ và rãnh nước — bài thi thiết kế",
    "https://hoangthanhthanglong.vn/en/contest-for-designing-archaeological-relic-at-18-hoang-dieu/",
    "Trung tâm Bảo tồn Di sản Thăng Long – Hà Nội / Huy Anh","2014 (ngày bài)","UNKNOWN",
    "Dấu tích rãnh nước 18 Hoàng Diệu","Góc ảnh chưa kiểm tra","Bằng chứng rãnh nước, cần đối chiếu vị trí",
    "VERIFIED",limits=REF_LIMIT)
img("IMG-12","Khu khảo cổ, lối đi mái che — Thể thao & Văn hóa",
    "https://thethaovanhoa.vn/print-20101002133332935.htm","Hải Diệp","2010-10-02",NO_LICENSE,
    "Khu 18 Hoàng Diệu","Toàn cảnh khai quật và lối đi (caption)","Dấu mốc mở cửa 2010, cầu dẫn và mái",
    "CORROBORATED",limits="Mốc lịch sử. "+REF_LIMIT)
img("IMG-13","Ảnh chuyến tham quan Hoàng thành 2025",
    "https://www.greensm.com/vn-vi/news/khu-khao-co-hoang-thanh-thang-long-ha-noi",
    "Green SM","2025-01-14",NO_LICENSE,"18 Hoàng Diệu, có ảnh minh họa",
    "Chưa kiểm tra từng góc","Nguồn bổ sung hiện trạng, kiểm tra caption và cảnh quan",
    "ESTIMATED",limits="Ảnh thương mại, tác giả từng ảnh chưa xác minh. "+REF_LIMIT)
img("IMG-14","Ảnh toàn cảnh hố khảo cổ, bản tin NSSC",
    "https://hanoi.nssc.gov.vn/khu-khao-co-18-hoang-dieu/","Hanoi NSSC",
    "2026-12 (ngày chụp UNKNOWN)",NO_LICENSE,"Các hố khảo cổ","Nhìn xuống hố (mô tả ảnh)",
    "Ứng viên tham chiếu nền móng; xác minh ảnh gốc và thời điểm", "ESTIMATED",
    limits="Bài có tuyên bố mái phủ A/B/C/D chưa khớp DOC-04, không dùng làm bằng chứng số mái.")
img("AER-01","Ảnh khai quật tại 18 Hoàng Diệu — nghiên cứu phỏng dựng cung điện Lý",
    "https://www.vietnam.vn/en/phat-hien-chan-dong-ve-quy-mo-kien-truc-cung-dien-thoi-ly-o-hoang-thanh-thang-long",
    "Viện Nghiên cứu Kinh thành (ảnh), vietnam.vn","2026 (ngày bài; ảnh khảo cổ cũ)",NO_LICENSE,
    "Hố đào 18 Hoàng Diệu","Góc nhìn xuống mặt bằng khai quật","Ảnh tư liệu trước/khác giai đoạn bảo tồn; xác minh góc và vùng cụ thể",
    "CORROBORATED",limits="Bài có cả phỏng dựng lịch sử; chỉ xem ảnh có caption khai quật, không dùng render. "+REF_LIMIT)
img("AER-02","Toàn cảnh Hoàng thành nhìn từ trên cao",
    "https://vnexpress.net/can-canh-di-san-van-hoa-hoang-thanh-thang-long-2171683.html","Quang Xuân",
    "2010",NO_LICENSE,"Hoàng thành tổng thể; phạm vi 18 Hoàng Diệu chưa kiểm tra",
    "Từ trên cao (caption)","Ứng viên lịch sử để nhận biết ngữ cảnh, chưa xác nhận thấy 18 Hoàng Diệu",
    "UNKNOWN",limits="Chỉ nguồn tham khảo đối chiếu, không đo/dựng từ ảnh này.",priority="P3")
img("AER-03","Sentinel-2 TCI, cửa sổ 29 × 28 pixel",
    "https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_48QWJ_20261128_0_L2A",
    "European Union / ESA, Element84","2026-11-28","Copernicus Sentinel open data","Toàn khu",
    "Thẳng đứng, RGB 10 m","Hai dải sáng dài phía đông, mảng xanh phía tây, đối chiếu sơ đồ OSM",
    "CORROBORATED","processed/reference-images/sentinel-2-20261128-tci.png",
    "Dẫn xuất GEO-03, không phải ảnh độc lập; pixel phóng nearest-neighbour; không đo mái, cây đơn.",
    "https://registry.opendata.aws/sentinel-2-l2a-cogs/","PROCESSED",S2,"P0")
img("IMG-15","Terracotta dragon head, Ly Dynasty, tìm thấy 18 Hoàng Diệu",
    "https://whc.unesco.org/en/documents/114906","Bùi Minh Trí / UNESCO nomination dossier","2005",
    "All rights reserved / cần xin phép","Hiện vật khai quật 18 Hoàng Diệu","Cận cảnh hiện vật (caption)",
    "Tư liệu nội dung di sản, không có vị trí trưng bày hiện tại","VERIFIED",
    limits=REF_LIMIT,priority="P3")
LAODONG = "https://www.vietnam.vn/en/can-canh-bau-vat-ngan-nam-tuoi-tai-khu-khao-co-hoang-thanh-thang-long-2"
DANVIET = "https://danviet.vn/hinh-anh-quy-ve-hien-vat-tai-khu-khao-co-hoang-thanh-thang-long-20230504105827862-d1091537.html"
img("IMG-16","Biển giới thiệu và sơ đồ khách tại khu 18 Hoàng Diệu",LAODONG,"Báo Lao Động / Vietnam.vn",
    "2023-05-08 (bài gốc); 2025-08-06 (đăng lại)",NO_LICENSE,"Biển tại khu khảo cổ",
    "Chính diện biển ngoài trời","Ảnh biển màu tím với thông tin hai ngôn ngữ, sơ đồ khu, chỉ dẫn tham quan/ra; diện tích 45.532 m² được bài trích từ biển",
    "CORROBORATED",limits="Ảnh biển trên nguồn, không phải bản vẽ GIS; cần ảnh thẳng độ phân giải đủ và ngày sơ đồ gốc.",
    direct_url="https://vstatic.vietnam.vn/vietnam/resource/IMAGE/2025/1/20/2e6168946ae749758b8a5b00dee1d42d")
img("IMG-17","Giếng Trần — chùm ảnh Lao Động",LAODONG,"Báo Lao Động / Vietnam.vn","2023-05-08",
    NO_LICENSE,"Giếng Trần","Nhìn xuống theo ảnh/caption","Giếng 2,4 m theo bài, gạch xương cá; đối chiếu DOC-20, DOC-04",
    "CORROBORATED",limits=REF_LIMIT,direct_url="https://vstatic.vietnam.vn/vietnam/resource/IMAGE/2025/1/20/05bb90ebc4d340cfa8fb43d23a258f2f")
img("IMG-18","Đường cống nước thời Lý XI–XII — chùm ảnh Lao Động",LAODONG,"Báo Lao Động / Vietnam.vn",
    "2023-05-08",NO_LICENSE,"Dấu tích cống tại 18 Hoàng Diệu","Cận cảnh hố (caption)",
    "Xác nhận nội dung giới thiệu cống thoát nước thời Lý, gạch và đá", "CORROBORATED",
    limits="Chưa xác minh tọa độ, bề rộng hoặc góc chụp chính xác. "+REF_LIMIT,
    direct_url="https://vstatic.vietnam.vn/vietnam/resource/IMAGE/2025/1/20/2297be20e7b747608c370f6407363fbd")
img("IMG-19","Dấu tích hồ nước thời Trần XIII–XIV",LAODONG,"Báo Lao Động / Vietnam.vn",
    "2023-05-08",NO_LICENSE,"Dấu tích hồ Trần","Caption ảnh khu khảo cổ",
    "Hiện vật/dấu tích hồ, không xác định đồng nhất với dải nước OSM", "ESTIMATED",
    limits=REF_LIMIT,direct_url="https://vstatic.vietnam.vn/vietnam/resource/IMAGE/2025/1/20/e41d663608f742feb47309821173c6fc")
img("IMG-20","Ảnh 12 — bên trong khu khảo cổ",
    "https://redsvn.net/chum-anh-ben-trong-khu-khao-co-khong-lo-giua-trung-tam-ha-noi/",
    "Redsvn / Kiến Thức (tác giả ảnh UNKNOWN)","2019-10-27",NO_LICENSE,"Mái A/B, chưa phân khu",
    "Phối cảnh từ lối tham quan","Nền gạch, trụ đứng sáng, giàn mái, tương quan sân/hố theo ảnh tham chiếu",
    "CORROBORATED",limits=REF_LIMIT,
    direct_url="https://redsvn.net/wp-content/uploads/2019/10/Khu-khao-co-18-Hoang-Dieu-12.jpg")
img("IMG-21","Ảnh mái che từ trang giới thiệu chính thức 2019",
    "https://hoangthanhthanglong.com/2019/12/12/hoang-thanh-thang-long-thu-hut-khach-tham-quan-quoc-te-khi-den-ha-noi/?lang=en",
    "Trung tâm Bảo tồn Di sản Thăng Long – Hà Nội","2019-12-12","All rights reserved",
    "18 Hoàng Diệu (mục Archaeological site)","Phối cảnh trong mái",
    "Hiện trạng mái lam/giàn và dấu tích, kiểm tra IMG-01", "CORROBORATED",limits=REF_LIMIT,
    direct_url="https://hoangthanhthanglong.com/store/uploads/2019/12/7.jpg")
for id,title,area,angle,obs in [
    ("IMG-22","Ảnh 4 — trưng bày vật liệu ngoài trời","Lối vào","Ngoài trời (caption)","Gạch/ngói, biển song ngữ tại lối vào"),
    ("IMG-23","Ảnh 5 — khu A/B và dòng sông cổ","Giữa A/B","Tổng cảnh (caption)","A/B khoảng 11.600 m², phân cách sông đào đầu Lê sơ theo bài"),
    ("IMG-24","Ảnh 7 — mô hình khung nhà gỗ 13 gian","Trong cùng A/B","Nhìn trong mái (caption)","Tái hiện khung cột kiến trúc 13 gian thời Lý, mặt bằng khoảng 565 m² theo bài"),
    ("IMG-25","Ảnh 9 — giếng nước Trần","Khu khảo cổ","Cận giếng (caption)","Độ sâu 2,4 m, xây gạch xương cá"),
    ("IMG-26","Ảnh 11 — Khu C và nhà bát giác","Khu C","Từ tuyến cho phép (caption)","Bài ghi khu bị che bạt và cấm vào thời điểm tháng 5/2023"),
]:
    img(id,title,DANVIET,"Nguyễn Tùng / Báo Dân Việt","2023-05-04","All rights reserved — cần đồng ý văn bản",
        area,angle,obs,"CORROBORATED",limits="Chỉ xem ảnh theo số thứ tự trong bài. "+REF_LIMIT)

video("VID-01","Hoàng Thành Thăng Long - khu khảo cổ học 18 Hoàng Diệu",
      "https://www.youtube.com/watch?v=1EOds6NTzYg","Đi muôn nơi","2025-06-13","18 Hoàng Diệu",
      "Ưu tiên rà toàn bộ; tìm cổng, tuyến và dưới mái","Ứng viên walk-through gần đây theo tiêu đề",
      "ESTIMATED","P0","Xác nhận tiêu đề, kênh, ngày; chưa xem được playback; mốc thời gian chưa xác định.")
video("VID-02","Phát Hiện Chuỗi Giếng Cổ Và Biển Hồ Nước Mặn 1000 Năm Giữa Thủ Đô Hà Nội - Hoàng Thành Thăng Long",
      "https://www.youtube.com/watch?v=HOHJzA7XDPw","Hà Nội Ơi","2025-05-13","18 Hoàng Diệu, giếng",
      "Cận giếng và đi bộ (cần xem)","Ưu tiên tra vị trí biển tên và lối đi; thông tin lịch sử phải đối chiếu chính thức",
      "ESTIMATED","P0","Tiêu đề và mô tả không đủ xác nhận bố cục; không dùng tuyên bố nước mặn làm dữ kiện.")
video("VID-03","Khu trung tâm Hoàng Thành Thăng Long Hà Nội: Di sản cho mai sau | Phóng sự",
      "https://www.youtube.com/watch?v=izUi7VqKXDs","HTV - Đài Hà Nội","2024-12-16","Toàn di sản; đoạn khu khảo cổ cần lọc",
      "Toàn cảnh/cận cảnh tư liệu","Các mốc hiện trạng hoặc khảo cổ phát hiện; tìm cảnh mái che",
      "ESTIMATED","P1","Không xác định đoạn thời gian từ mô tả; chỉ dùng cảnh đã định vị.")
video("VID-04","Vlogger Tùng Nếm khám phá những bí ấn tại Hoàng Thành Thăng Long",
      "https://www.youtube.com/watch?v=8CO6hHgb6LQ","Hoàng Thành Thăng Long / Tùng Nếm",
      "2020-09-06 (ngày bài giới thiệu của Trung tâm)","Toàn khu di sản, có 18 Hoàng Diệu",
      "Chặng giếng, có thể có góc trên cao cần kiểm tra","Bài của Trung tâm xác nhận nội dung 26 giếng; tìm góc đi bộ",
      "CORROBORATED","P1","Video toàn Hoàng thành; không suy ra có flycam riêng 18 Hoàng Diệu. Chỉ link.")
source("VID-04-DOC","Bài giới thiệu video Tùng Nếm",
       "https://hoangthanhthanglong.com/2020/09/06/vlogger-tung-nem-trai-nghiem-kham-pha-khu-di-san-hoang-thanh-thang-long/",
       "Trung tâm Bảo tồn Di sản Thăng Long – Hà Nội","2020-09-06","official_document",NO_LICENSE,
       "Chặng 18 Hoàng Diệu","Xác thực nguồn VID-04 và chủ đề giếng", "VERIFIED",limits=REF_LIMIT)
video("VID-05","Hoàng Thành Thăng Long Hà Nội còn lại di tích gì sau 1000 năm #hnp",
      "https://www.youtube.com/watch?v=k4iWrukqY-o","Hà Nội Phố / Hanoi Travel","2022-06-04",
      "Toàn di sản","Góc kể chuyện/tham quan cần kiểm tra","Ứng viên bổ sung bối cảnh, chỉ sử dụng đoạn đã đối chiếu",
      "ESTIMATED","P2","Chưa truy cập video; không xác nhận có đủ cảnh 18 Hoàng Diệu.")
source("3D-01","OmniTravel.world — Thang Long Citadel 3D: Subterranean Spatial Digital Twin",
       "https://omnitravel.world/virtual-world/","OmniTravel.world","2026 (trang đang công bố)","3d_candidate",
       "UNKNOWN — thương mại","Hoàng thành, mục Archeological Pit 18 Hoang Dieu",
       "Ứng viên liên hệ xin dữ liệu gốc; mô tả tầng khảo cổ", "UNKNOWN",
       limits="Landing page có ảnh preview và lời quảng cáo, không có mesh tải công khai; chưa xác minh scan, tọa độ, độ chính xác, phạm vi/lĩnh vực cấp phép.")
source("3D-02","3D research reconstruction of Ly Dynasty palaces",
       "https://anninhthudo.vn/so-hoa-de-di-san-hoi-sinh-va-khoi-dong-lich-su-2-uoc-mo-so-hoa-de-di-vao-qua-khu-buoc-trong-lich-su-post513040.antd",
       "Viện Nghiên cứu Kinh thành (qua Báo An ninh Thủ đô)","2022","3d_candidate",NO_LICENSE,
       "Cung điện Lý xưa, dựa trên khảo cổ 18 Hoàng Diệu","Nghiên cứu phục dựng lịch sử và đầu mối xin hồ sơ",
       "VERIFIED",limits="Phục dựng kiến trúc đã mất; không nhập vào bản đồ hiện trạng.")
source("LAW-01","Copernicus WorldDEM-30 — điều khoản sử dụng công khai",
       "https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf#page=23",
       "European Commission / ESA","2025","license","Copernicus GLO-30 Public",
       "GEO-02","Kiểm tra quyền sao chép, phân phối và ghi nguồn","VERIFIED",limits="Điều khoản cụ thể phần WorldDEM-30 Public.")
source("LAW-02","OpenStreetMap copyright and license",OSM,
       "OpenStreetMap Foundation","UNKNOWN","license","ODbL 1.0","GEO-01",
       "Attribution khi hiển thị; tuân thủ share-alike cơ sở dữ liệu dẫn xuất","VERIFIED")


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",encoding="utf-8")


def write_csv(path, values):
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(values[0]))
        writer.writeheader()
        writer.writerows(values)


def file_manifest():
    result = []
    for base in [ROOT/"raw", ROOT/"processed", DATA]:
        for path in sorted(base.rglob("*")):
            if path.is_file():
                result.append({"path":path.relative_to(ROOT).as_posix(),
                               "bytes":path.stat().st_size,
                               "sha256":hashlib.sha256(path.read_bytes()).hexdigest()})
    return result


def build():
    objects = json.loads((DATA/"spatial-objects.json").read_text(encoding="utf8"))["objects"]
    byid = {o["id"]:o for o in objects}
    pois = []

    def poi(id, name, en, kind, description, history, location, sources, images,
            confidence, priority, status, osm_id=None, related=None):
        anchor = None
        if osm_id:
            o = byid[osm_id]
            anchor = {**o["representative_point"],"osm_feature_id":osm_id,
                      "position_confidence":"ESTIMATED",
                      "anchor_type":"candidate_mapped_geometry", "elevation_m":None}
        pois.append(dict(id=id,name_vi=name,name_en=en,type=kind,short_description=description,
                         history=history,relative_location=location,anchor=anchor,source_ids=sources,
                         image_reference_ids=images,related_artifacts=related or [],
                         confidence=confidence,priority=priority,publication_status=status,
                         access_confidence="UNKNOWN", exact_visitor_anchor_verified=False))

    poi("POI-01","Khu di tích khảo cổ học 18 Hoàng Diệu","18 Hoang Dieu Archaeological Site","site",
        "Điểm giới thiệu tổng thể và hướng dẫn khám phá.","Khai quật bắt đầu tháng 12/2002; các lớp di tích trải qua nhiều triều đại.",
        "Phía tây phố Hoàng Diệu; điểm đại diện diện tích.",["DOC-01","DOC-03","DOC-07","GEO-01"],
        ["AER-03"],"CORROBORATED","P0","OVERVIEW", "osm-way-1559808651")
    poi("POI-02","Cổng số 18 đường Hoàng Diệu",None,"entrance",
        "Lối vào được Trung tâm nêu trong bài giới thiệu; cần đối chiếu cổng OSM.",
        "Khu khảo cổ mở tham quan năm 2010.","Phía đông nam ranh OSM, giáp phố Hoàng Diệu.",
        ["DOC-03","GEO-01","DOC-09"],["AER-03"],"CORROBORATED","P0","CANDIDATE_CONFIRM_ACCESS","osm-node-6638972473")
    poi("POI-03","Khu A","Zone A","excavation_zone","Khu có dấu tích kiến trúc nhiều gian thời Lý–Trần.",
        "Nguồn chính thức ghi nền nhiều gian ở phía bắc và hai đơn nguyên ở phía nam.",
        "Dọc phố Hoàng Diệu, phía đông khu B.",["DOC-01","DOC-02","DOC-04","GEO-01"],
        ["IMG-01","IMG-05","IMG-06","IMG-07","IMG-08","IMG-09"],"CORROBORATED","P0","CANDIDATE","osm-way-185531402")
    poi("POI-04","Khu B","Zone B","excavation_zone","Khu tập trung nền móng nhiều gian và chân tảng đá.",
        "Các kiến trúc Lý–Trần, hố B16 có chân tảng của kiến trúc Trần.",
        "Song song và phía tây A.",["DOC-01","DOC-02","DOC-04","GEO-01"],
        ["IMG-01","IMG-05","IMG-06","IMG-07","IMG-08","IMG-09"],"CORROBORATED","P0","CANDIDATE","osm-way-185531403")
    poi("POI-05","Chân Tảng Bằng Đá Thời Lý - Trần",None,"lapidarium",
        "Biển thông tin chân tảng được OSM ghi tên; UNESCO mô tả trưng bày đá trước lối vào phế tích.",
        "Các chân tảng thu được từ khai quật. Vị trí xuất xứ từng viên cần hồ sơ.",
        "Phía nam hai mái, trên tuyến vào khu khai quật.",["GEO-01","DOC-04"],["IMG-02"],
        "CORROBORATED","P0","CANDIDATE","osm-node-6539667033")
    poi("POI-06","Giếng nước thời Trần (thế kỷ XIII–XIV)","Water well of the Tran Dynasty (13th–14th centuries)",
        "well","Giếng gạch tròn, có biển tên trong ảnh khảo sát UNESCO 2023.",
        "Giếng sâu 2,4 m, xây gạch xương cá theo hai bài ảnh 2023; chưa đo lại cao độ hiện lộ.","Trong khu khảo cổ có mái; vị trí tuyệt đối UNKNOWN.",
        ["DOC-04","DOC-15","DOC-19","DOC-20"],["IMG-10","IMG-17","IMG-25"],"CORROBORATED","P0","UNPLACED")
    poi("POI-07","Di tích nhà bát giác",None,"archaeological_remains","Tên được ghi trên OSM và đồ án quy hoạch.",
        "Bài ảnh 4/5/2023 mô tả mặt bằng hình bát giác thời Lý tại khu C, bị đóng tạm khi chụp; hiện trạng tiếp cận cần xác nhận.",
        "Góc tây nam nhánh phía đông của polygon OSM.",["GEO-01","PLAN-03","DOC-20"],["AER-03","IMG-26"],
        "CORROBORATED","P1","HOLD_ACCESS_UNKNOWN","osm-way-696389287")
    poi("POI-08","Khu D","Zone D","excavation_zone","Khu D có hố D1–D7; OSM có một footprint tên Khu D.",
        "Hố D4–D6 ghi nhận nền kiến trúc Lý–Trần và các lớp chồng nhau. Bàn giao 2014.",
        "Phía tây khu đất, gần đường Độc Lập theo tài liệu khảo cổ.",
        ["DOC-01","DOC-02","DOC-10","GEO-01","PLAN-02"],["AER-03"],"CORROBORATED","P1","HOLD_ACCESS_UNKNOWN",
        "osm-way-1162175499",["Mảnh lá vàng hoa văn rồng thời Lý (phát hiện D4–D6; không gán trưng bày hiện nay)",
                             "Ngói chữ Hoàng Môn thự dận giám tạo và Kim Quang điện (phát hiện khu D)"])
    poi("POI-09","Khu C","Zone C","excavation_zone","Khu khảo cổ bên cạnh B; chưa có polygon địa lý tách riêng.",
        "Hố C3 phát hiện móng kê cột và cọc gỗ thời Lý.","Kề B, liên hệ khu Hội trường Ba Đình lịch sử.",
        ["DOC-01","DOC-02","DOC-10","PLAN-02","DOC-20"],["IMG-26"],"VERIFIED","P2","UNPLACED")
    poi("POI-10","Dấu tích kiến trúc nhiều gian (Khu A)",None,"foundation",
        "Hệ 40 móng trụ sỏi, 10 hàng × 4 trụ, 9 gian.",
        "Dấu tích Lý–Trần, phạm vi khai lộ dài hơn 70 m, rộng 18 m theo Trung tâm.",
        "Phía bắc khu A, chưa định vị polygon hố.",["DOC-01","DOC-02","PLAN-01"],["AER-01"],
        "VERIFIED","P1","UNPLACED")
    poi("POI-11","Hố B16",None,"foundation","Dấu tích chân tảng đá trang trí hoa sen của kiến trúc thời Trần.",
        "Nguồn chính thức nêu đường kính cột khoảng 52 cm, không phải đường kính chân tảng.",
        "Phía bắc khu B.",["DOC-01","DOC-02","PLAN-01","PLAN-02"],[],
        "VERIFIED","P1","UNPLACED")
    poi("POI-12","Dấu tích thuyền gỗ cổ",None,"buried_remain",
        "Thuyền được bảo tồn tại chỗ bằng tái lấp theo UNESCO 2023.",
        "Phát hiện 2006; từng có hình ảnh giới thiệu tỷ lệ 1:1, hiện trạng biển trưng bày chưa xác minh.",
        "Trong khu khảo cổ, tọa độ UNKNOWN.",["DOC-04","DOC-13"],[],"CORROBORATED","P2","CONTENT_ONLY",
        related=["Thuyền gỗ cổ bảo tồn tại chỗ; không biểu diễn như thuyền đang lộ thiên"])
    poi("POI-13","Giếng nước thời Đại La",None,"well","Nhóm giếng cổ liên quan tầng văn hóa tiền Thăng Long.",
        "Hệ giếng thuộc lớp Đại La, có tiếp tục sử dụng ở giai đoạn sau theo nguồn chính thức.",
        "Vị trí từng giếng chưa xác định.",["DOC-16","DOC-01"],[],"VERIFIED","P1","UNPLACED")
    poi("POI-14","Hố D4–D6",None,"foundation",
        "Dấu tích mặt bằng kiến trúc Lý–Trần khoảng 450 m², bảy gian.",
        "Các lớp móng chồng xếp qua nhiều thời kỳ, tìm thấy đồ trang trí và ngói có chữ.",
        "Trong khu D lịch sử; chưa xác nhận lộ thiên và tiếp cận hiện nay.",["DOC-01","DOC-02","PLAN-01","DOC-10"],[],
        "VERIFIED","P2","UNPLACED")
    poi("POI-15","Đường cống nước thời Lý (thế kỷ XI–XII)",None,"drain",
        "Dấu tích thủy đạo và thoát nước bằng gạch/đá theo bài ảnh năm 2023.",
        "Có hệ cống lớn ngầm và cống nhỏ dọc công trình; mô tả kỹ thuật khảo cổ.",
        "Trong khu khảo cổ; vị trí từng đoạn UNKNOWN.",["DOC-01","DOC-19"],["IMG-18","IMG-11"],
        "CORROBORATED","P1","UNPLACED")
    poi("POI-16","Dấu tích hồ nước thời Trần (thế kỷ XIII–XIV)",None,"hydraulic_remain",
        "Dấu tích hồ được giới thiệu trong chùm ảnh Lao Động.",
        "Dấu tích thời Trần theo caption; chưa xác định ranh hoặc liên hệ mặt nước hiện tại.",
        "Khu khảo cổ, tọa độ UNKNOWN.",["DOC-19"],["IMG-19"],"ESTIMATED","P1","UNPLACED")
    poi("POI-17","Dòng sông cổ đào đầu thời Lê sơ",None,"hydraulic_remain",
        "Dải nước phân cách hai khu A/B được bài ảnh 2023 nêu.",
        "Dòng sông đào đầu Lê sơ theo nguồn; OSM ghi một polygon water tại khe giữa mái A/B.",
        "Giữa A/B; polygon ứng viên OSM, cần xác thực tên biển và ranh hiện lộ.",
        ["DOC-18","DOC-20","GEO-01"],["IMG-23","AER-03"],"CORROBORATED","P1",
        "CANDIDATE_CONFIRM_ACCESS","osm-way-1162200226")
    poi("POI-18","Mô hình khung nhà gỗ 13 gian thời Lý",None,"interpretive_display",
        "Bài ảnh tháng 5/2023 ghi một mô hình trưng bày cột/khung kiến trúc Lý.",
        "Nguồn mô tả mặt bằng lịch sử khoảng 565 m², dọc Bắc–Nam; đây là hiện vật diễn giải, không phải cung điện còn nguyên.",
        "Phía trong cùng khu A/B theo bài ảnh; chưa xác định mái và vị trí.",
        ["DOC-20"],["IMG-24","IMG-01"],"ESTIMATED","P1","UNPLACED")
    write_json(DATA/"points-of-interest.json",{"source_catalog":"../sources.csv","poi_schema_version":1,
        "anchor_policy":"Chỉ điểm đại diện hình học OSM; cao độ và vị trí đứng xem để null cho tới khi có số đo. Không xuất marker nổi tự động từ điểm chưa có anchor.",
        "points":pois})

    assets = []
    def asset(id, name, group, location, size, form, material, refs, lod, method, priority, confidence, missing, sources):
        assets.append(dict(asset_id=id,name=name,group=group,location=location,size_or_scale=size,shape=form,
                           material=material,image_reference_ids=";".join(refs),lod=lod,modeling_method=method,
                           priority=priority,confidence=confidence,missing_data=missing,source_ids=";".join(sources)))

    for o in objects:
        g = o["category"]
        t = o["tags"]
        oid = o["id"]
        display = {"Terrain":"Mặt đất khu di tích","Architecture":"Công trình/cổng (OSM)",
                   "Roof Structures":"Mái che","Walkways":"Lối đi / sàn","Vegetation":"Cây/cỏ",
                   "Fences and Railings":"Tường/hàng rào","Decorative Objects":"Tiện ích / mặt nước",
                   "Signage":"Biển thông tin","Archaeological Remains":"Dấu tích"}
        name = t.get("name") or display[g]
        size = "UNKNOWN"
        if "oriented_bbox_m" in o:
            size = f"OSM MBR {o['oriented_bbox_m'][0]} × {o['oriented_bbox_m'][1]} m; diện tích {o['area_m2']} m² (ESTIMATED)"
        elif "length_m" in o:
            size = f"Tim tuyến OSM {o['length_m']} m (ESTIMATED); rộng UNKNOWN"
        material = t.get("surface","UNKNOWN")
        refs = ["AER-03"]
        method = "Blockout thủ công theo hình học OSM; mô tả khi xác nhận"
        priority = "P1"
        missing = "Cao độ, kích thước đứng và hiện trạng/tiếp cận cần khảo sát"
        if g == "Roof Structures":
            material = "Khung kim loại, tấm mái lam/sáng (IMG-01; kiểm chứng từng mái)"
            refs += ["IMG-01","IMG-05","IMG-06","IMG-07","IMG-08","IMG-09"]
            method = "Dựng footprint GIS, mesh mái có module nhịp/cột chỉ sau đo"
            priority = "P0"; missing = "Chiều cao mép/đỉnh, dốc mái, nhịp, tiết diện và vị trí cột"
        elif g == "Terrain":
            method = "GIS clip polygon; bề mặt phẳng datum quy ước, khảo sát bổ sung cao độ"
            priority = "P0"; missing = "DTM, mốc cao độ và mặt cắt hố"
        elif g == "Walkways":
            if t.get("bridge") == "yes":
                refs += ["IMG-01","IMG-12"]; priority="P0"
                material = t.get("surface","UNKNOWN (bậc)")
            method = "Curve/strip từ tim tuyến; extrusion tiết diện sau đo chiều rộng"
            missing = "Bề rộng, cao độ, bậc, chiều đi hiện tại, vị trí lan can"
        elif g == "Vegetation":
            method = "Instanced foliage; polygon thảm cỏ hoặc điểm cây OSM"
            material = "Cỏ / tán lá nếu tag tương ứng"
            missing = "Loài cây, cao độ, tán, thân, mật độ và ảnh mới"
        elif g == "Archaeological Remains":
            method = "Footprint khảo cổ OSM làm vùng tham chiếu; cần mặt cắt hiện trạng"
            missing = "Niên đại chính xác, độ sâu, ranh dấu tích, vật liệu, mở cửa"
        asset("AS-"+oid,name,g,oid,size,o["local_geometry_xy_m"]["type"],
              material,refs,"LOD0/LOD1 (đề xuất)",method,priority,o["geometry_confidence"],missing,["GEO-01"])

    manual = [
      ("AS-REM-A-MULTI","Dấu tích nhiều gian Khu A","Archaeological Remains","Bắc Khu A","Khai lộ >70 × 18 m (VERIFIED DOC-01)","40 móng sỏi 10 × 4; tọa độ trụ UNKNOWN","Sỏi đầm, đất",["AER-01","IMG-01"],"LOD1/2","Mesh theo plan và đo","P0","VERIFIED","Plan có mốc khống chế; Z và phần lộ hiện nay",["DOC-01","PLAN-01"]),
      ("AS-REM-A-SOUTH","Hai đơn nguyên Khu A","Archaeological Remains","Nam A","UNKNOWN","Nền, sân, thềm","Đá, gạch",["IMG-01"],"LOD1/2","Manual theo tài liệu khảo cổ","P1","VERIFIED","Kích thước, tọa độ, lớp hiện lộ",["DOC-01"]),
      ("AS-REM-B16","Chân tảng hố B16","Archaeological Remains","Bắc Khu B","Đường kính cột ~0,52 m (nguồn; không là đường kính chân tảng)","Chân tảng hoa sen","Đá",["IMG-01"],"LOD2","Manual/scan được phép","P1","VERIFIED","Ảnh trực tiếp đúng B16, vị trí",["DOC-01","PLAN-01"]),
      ("AS-REM-WELL-TRAN","Giếng thời Trần","Archaeological Remains","POI-06, UNKNOWN","Sâu 2,4 m theo bài ảnh 2023 (CORROBORATED); đường kính UNKNOWN","Ống tròn, vành phiến","Gạch đỏ nâu xương cá, đá xám",["IMG-10","IMG-17","IMG-25"],"LOD2","Mesh vòng gạch theo ảnh và mặt cắt kiểm tra hiện trạng","P0","CORROBORATED","Tọa độ, đường kính, cao độ miệng và đáy hiện thấy",["DOC-04","DOC-19","DOC-20"]),
      ("AS-REM-WELL-DAILA","Giếng Đại La","Archaeological Remains","POI-13, UNKNOWN","UNKNOWN","Giếng","Gạch/đất (kiểm từng giếng)",[],"LOD2","Dựng từng dấu tích sau xác minh","P1","VERIFIED","Danh sách và bao hình giếng",["DOC-16"]),
      ("AS-REM-DRAIN","Rãnh/cống thoát nước khảo cổ","Archaeological Remains","POI-15, vị trí UNKNOWN","UNKNOWN","Rãnh","Gạch/đá/đất",["IMG-11","IMG-18","AER-01"],"LOD1/2","Mesh theo mặt cắt","P1","CORROBORATED","Vị trí, tiết diện, trạng thái lộ",["DOC-01","DOC-19","IMG-11"]),
      ("AS-REM-TRAN-LAKE","Dấu tích hồ nước thời Trần","Archaeological Remains","POI-16, UNKNOWN","UNKNOWN","Dấu tích hồ; hình học chưa biết","UNKNOWN",["IMG-19"],"LOD1/2","Manual sau định vị","P1","ESTIMATED","Ranh, vật liệu, mặt cắt và tiếp cận",["DOC-19"]),
      ("AS-REM-LE-RIVER","Dòng sông cổ Lê sơ giữa A/B","Archaeological Remains","POI-17; water OSM ứng viên 1162200226","Ranh ứng viên water từ OSM; khảo cổ UNKNOWN","Dải water và dấu tích bờ","Nước/đất, cần khảo sát",["AER-03","IMG-23"],"LOD0/1","Dùng water polygon cho blockout, kiểm bờ khảo cổ","P1","CORROBORATED","Ranh sông lịch sử và hình học hiện tại, độ sâu",["DOC-18","DOC-20","GEO-01"]),
      ("AS-ARCH-FRAME13","Mô hình khung nhà 13 gian","Architecture","POI-18, cuối A/B (mái UNKNOWN)","565 m² theo bài 2023 cho mặt bằng kiến trúc lịch sử; kích thước trưng bày UNKNOWN","Khung cột trưng bày","UNKNOWN",["IMG-24","IMG-01"],"LOD1","Chỉ dựng mô hình trưng bày có thật sau khảo sát","P1","ESTIMATED","Vị trí, số lượng cột, cấu tạo vật liệu và hiện trạng",["DOC-20"]),
      ("AS-REM-LAPIDARIUM","Chân tảng đá trưng bày","Archaeological Remains","POI-05; trước mái","UNKNOWN","Khối đá không đều","Đá, sỏi",["IMG-02"],"LOD1/2","Manual từng loại; scan nếu được phép","P0","CORROBORATED","Số lượng hiện tại, bố trí và mặt cắt",["DOC-04","GEO-01"]),
      ("AS-REM-BOAT","Dấu tích thuyền gỗ (nội dung)","Archaeological Remains","POI-12; UNKNOWN","UNKNOWN","Hiện vật bị tái lấp","Gỗ (tư liệu)",[],"Content only","Không dựng hình hiện lộ; panel nội dung","P2","VERIFIED","Vị trí bảng giới thiệu hiện tại",["DOC-04","DOC-13"]),
      ("AS-ROOF-COLUMNS","Hệ cột chống mái","Roof Structures","Mái A/B (IMG-01 chưa phân khu)","UNKNOWN","Ống/cột thẳng","Kim loại sẫm, một số trụ trắng thấy trong ảnh",["IMG-01"],"LOD1/2","Instancing theo lưới đo được","P0","CORROBORATED","Số cột, khoảng cách, vị trí chân và loại cột",["DOC-04","IMG-01"]),
      ("AS-ROOF-TRUSSES","Giàn đỡ mái, tấm lấy sáng","Roof Structures","Mái A/B","UNKNOWN","Giàn thanh chéo, dải tấm","Khung thép, tấm màu lam/sáng (ảnh 2018)",["IMG-01"],"LOD1/2","Module lặp, baked AO; mặt dưới riêng","P0","CORROBORATED","Mặt cắt và chất liệu hiện tại",["DOC-04","IMG-01"]),
      ("AS-WALK-RAILING","Lan can sàn tham quan","Fences and Railings","Các đoạn cầu/sàn OSM","UNKNOWN","Thanh đứng/ngang","Kim loại sẫm",["IMG-01","IMG-12"],"LOD1/2","Curve và module thanh","P0","CORROBORATED","Chiều cao, khoảng hở, vị trí từng đoạn",["DOC-04","GEO-01"]),
      ("AS-TERRAIN-CUTS","Hố khai quật và taluy","Terrain","A/B; từng hố cần đo","UNKNOWN","Mặt cắt/bậc đất","Đất, gạch, sỏi",["IMG-01","AER-01"],"LOD1/2","Dựng theo mặt cắt khống chế cao độ","P0","CORROBORATED","DTM, cao độ mép hố/đáy và hệ thoát nước",["DOC-04","PLAN-01"]),
      ("AS-SIGN-WELL","Biển giếng Trần","Signage","POI-06; UNKNOWN","UNKNOWN","Bảng chữ song ngữ","Bề mặt bảng, giá đỡ UNKNOWN",["IMG-10"],"LOD1/2","Dựng mặt bảng và biên tập nội dung được cấp phép","P1","VERIFIED","Ảnh phẳng, kích thước, vị trí",["DOC-04"]),
      ("AS-DEC-BIN","Thùng rác","Decorative Objects","Dưới mái (ảnh 2018)","UNKNOWN","Trụ/khối","Sẫm + đỏ cam trong IMG-01",["IMG-01"],"LOD1","Manual nếu ảnh mới xác nhận","P2","ESTIMATED","Vị trí, số lượng hiện tại",["IMG-01"]),
      ("AS-VEG-DETAIL","Tán/thân cây và bụi","Vegetation","Sân vườn theo GIS","UNKNOWN","Tán lá","Lá, vỏ cây",["AER-03"],"LOD0/1","Instanced mesh, impostor","P1","ESTIMATED","Loài, bán kính, chiều cao",["GEO-01","GEO-03"]),
    ]
    for row in manual:
        asset(*row)
    for p in pois:
        asset("AS-MARK-"+p["id"], "Marker "+p["name_vi"],"Interactive Markers",
              p["id"],"Kích thước màn hình đề xuất 32–40 CSS px; không đo thực địa",
              "Billboard / icon UI","Giao diện",p["image_reference_ids"],"UI","Theo anchor đã xác thực, nếu unplaced dùng danh sách",
              p["priority"],p["confidence"],"Cao độ và điểm đứng xem; xác nhận xuất bản",p["source_ids"])
    write_csv(DATA/"asset-inventory.csv", assets)
    write_csv(DATA/"image-references.csv", IMAGES)
    write_csv(DATA/"video-references.csv", VIDEOS)
    write_csv(ROOT/"sources.csv", SOURCES)
    local_count = len([p for p in pois if p["anchor"]])
    write_json(ROOT/"metadata.json",{"project":"18 Hoàng Diệu – Di sản trong không gian số",
        "research_date":DATE,"scope":"Khu khảo cổ 18 Hoàng Diệu, Hà Nội",
        "source_count":len(SOURCES),"image_reference_count":len(IMAGES),"video_reference_count":len(VIDEOS),
        "poi_count":len(pois),"poi_with_candidate_anchor_count":local_count,"asset_inventory_count":len(assets),
        "gis_summary_file":"processed/normalized-geodata/gis-summary.json","sources":SOURCES,
        "manifest":file_manifest(),"confidence_levels":["VERIFIED","CORROBORATED","ESTIMATED","UNKNOWN"],
        "rights":{"osm":"© OpenStreetMap contributors — ODbL 1.0; see https://www.openstreetmap.org/copyright",
        "dem":"© DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved",
        "sentinel":"Contains modified Copernicus Sentinel data 2026",
        "photos":"Credit and license per source. NC-ND files unaltered; internal noncommercial research only."}})
    print(f"Sources: {len(SOURCES)}; images: {len(IMAGES)}; video: {len(VIDEOS)}; POI: {len(pois)} ({local_count} anchors); assets: {len(assets)}")


if __name__ == "__main__":
    build()
