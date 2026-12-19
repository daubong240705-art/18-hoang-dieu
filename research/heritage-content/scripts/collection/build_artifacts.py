"""Biên soạn danh mục hiện vật từ các nguồn đã kiểm tra; chạy lại không đổi ID."""
import hashlib
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATE = "2026-12-19"
CENTRE = "Trung tâm Bảo tồn Di sản Thăng Long – Hà Nội"
DSVH = "Cục Di sản văn hóa"
BTLS = "Bảo tàng Lịch sử quốc gia"
VASS = "Viện Hàn lâm Khoa học xã hội Việt Nam"
sources = {}


def source(number, title, url, publisher, year=None, authors=None, kind="WEBSITE", note=None):
    key = f"SRC-HV-{number:02}"
    sources[key] = dict(id=key, title=title, url=url, publisher=publisher,
                        author=authors or publisher, authors=authors or publisher,
                        year=year, kind=kind, accessedAt=DATE, accessed=DATE,
                        confidence="VERIFIED", rights="REFERENCE_ONLY",
                        license=None, notes=note or "Dùng để xác minh sự kiện, tự biên soạn nội dung; không sao chép ảnh hoặc toàn văn.")
    return key


s1 = source(1, "Lá đề chim phượng – Bảo vật quốc gia ở Hoàng thành Thăng Long",
            "https://hoangthanhthanglong.vn/la-de-chim-phuong-bao-vat-quoc-gia-o-hoang-thanh-thang-long/",
            CENTRE, 2024)
s2 = source(2, "Bát sứ thấu quang Hoàng cung Thăng Long",
            "https://hoangthanhthanglong.vn/bat-su-thau-quang-hoang-cung-thang-long/", CENTRE, 2021)
s3 = source(3, "Đầu Rồng thời Trần – đỉnh cao nghệ thuật điêu khắc cung đình",
            "https://hoangthanhthanglong.vn/dau-rong-thoi-tran-dinh-cao-nghe-thuat-dieu-khac-cung-dinh/", CENTRE, 2026)
s4 = source(4, "Đao cẩn tam khí, Hoàng thành Thăng Long",
            "https://dsvh.gov.vn/dao-can-tam-khi-hoang-thanh-thang-long-22175", DSVH)
s5 = source(5, "Lá đề trang trí chim Phượng đất nung thời Lý, Hoàng thành Thăng Long",
            "https://dsvh.gov.vn/la-de-trang-tri-chim-phuong-dat-nung-thoi-ly-hoang-thanh-thang-long-22206", DSVH)
s6 = source(6, "Ngắm họa tiết rồng 5 móng trên bộ bát đĩa hoa lam ngự dụng thời Lê sơ",
            "https://www.vietnamplus.vn/ngam-hoa-tiet-rong-5-mong-tren-bo-bat-dia-hoa-lam-ngu-dung-thoi-le-so-post864514.vnp",
            "VietnamPlus/Thông tấn xã Việt Nam", 2023, "Ngọc Trà; Thu Hằng")
s7 = source(7, "Bình rượu ngự dụng gốm men trắng thời Lê sơ",
            "https://vanhoanghethuat.vn/binh-ruou-ngu-dung-gom-men-trang-thoi-le-so-77761957.html",
            "Tạp chí Văn hóa Nghệ thuật", 2026, kind="JOURNAL",
            note="Nguồn ghi cụ thể hố E4 khi khai quật năm 2008; khu E thuộc lịch sử khảo cổ, ngoài phạm vi sơ đồ tham quan A–D.")
s8 = source(8, "Di tích khảo cổ học 18 Hoàng Diệu",
            "https://hoangthanhthanglong.vn/di-tich-khao-co-hoc-18-hoang-dieu/", CENTRE, 2023)
s9 = source(9, "Vật liệu kiến trúc thời kỳ tiền Thăng Long ở Hoàng thành Thăng Long – Hà Nội qua kết quả khai quật khảo cổ",
            "https://dsvh.gov.vn/Upload/files/5508_Vat%20lieu%20kien%20truc%20thoi%20ky%20tien%20Thang%20Long.pdf",
            "Tạp chí Di sản văn hóa, số 2 (55)", 2016, "Bùi Thị Thu Phương", "JOURNAL",
            "Bài chuyên ngành, trang 31–34. Nhận diện loại hình, chưa cung cấp số hiệu từng tiêu bản.")
s10 = source(10, "Dấu ấn văn hóa Chămpa ở Kinh thành Thăng Long",
             "https://baotanglichsu.vn/VI/Articles/3099/68854/dau-an-van-hoa-champa-o-kinh-thanh-thang-long.html", BTLS, 2018,
             note="Chú thích hình chỉ đích danh địa điểm 18 Hoàng Diệu. Các giả thuyết giao lưu văn hóa cần diễn đạt có điều kiện.")
s11 = source(11, "Gạch chữ Hán thời Lê sơ ở Kinh đô Thăng Long",
             "https://vass.gov.vn/bai-nghien-cuu-khxh/gach-chu-han-thoi-le-so-o-kinh-do-thang-long-563090", VASS, 2026,
             note="Bài nghiên cứu chỉ rõ chú thích hình 3, 6 và phần gạch mang phiên hiệu đội quân, đơn vị biên chế ở 18 Hoàng Diệu.")
s12 = source(12, "Chiêm ngưỡng 3 bảo vật quốc gia có tuổi đời gần 1000 năm tại Hoàng thành Thăng Long",
             "https://bvhttdl.gov.vn/Pages/chi-tiet.aspx?url=%2Fchiem-nguong-3-bao-vat-quoc-gia-co-tuoi-doi-gan-1000-nam-tai-hoang-thanh-thang-long-20250104214110492.htm",
             "Bộ Văn hóa, Thể thao và Du lịch", 2025)
s13 = source(13, "Hà Nội ngàn năm vang vọng: Tặng phẩm quốc gia “Đầu rồng Thăng Long”",
             "https://www.qdnd.vn/van-hoa/doi-song/ha-noi-ngan-nam-vang-vong-tang-pham-quoc-gia-dau-rong-thang-long-733073", "Báo Quân đội nhân dân", 2023)
s14 = source(14, "Bảo vật quốc gia: Đầu rồng thời Trần ở Hoàng thành Thăng Long",
             "https://thanhnien.vn/bao-vat-quoc-gia-dau-rong-thoi-tran-o-hoang-thanh-thang-long-185230215132822417.htm", "Báo Thanh Niên", 2023, "Trinh Nguyễn")
s15 = source(15, "Đồ gốm văn in tàu cổ Cù Lao Chàm lưu giữ tại Bảo tàng Lịch sử quốc gia",
             "https://baotanglichsu.vn/vi/Articles/3101/72576/djo-gom-van-in-tau-co-cu-lao-cham-luu-giu-tai-bao-tang-lich-su-quoc-gia.html", BTLS, 2021,
             note="Chỉใช้ đoạn đối chiếu riêng hiện vật 18 Hoàng Diệu; không đưa hiện vật tàu Cù Lao Chàm vào dự án.")
s16 = source(16, "Bảo vật quốc gia lá đề chim phượng ở Hoàng thành Thăng Long",
             "https://hoahoctro.tienphong.vn/bao-vat-quoc-gia-la-de-chim-phuong-o-hoang-thanh-thang-long-post1509140.tpo", "Báo Tiền Phong", 2023, "Nguyên Khánh")
s17 = source(17, "Thủ tướng Chính phủ ký Quyết định công nhận bảo vật quốc gia, đợt 10",
             "https://dsvh.gov.vn/thu-tuong-chinh-phu-ky-quyet-dinh-cong-nhan-bao-vat-quoc-gia-dot-10-3435", DSVH, 2021)
s18 = source(18, "Lá đề chim phượng Hoàng thành Thăng Long – trưng bày trực tuyến",
             "https://trungbayonline.hoangthanhthanglong.vn/BaoVatQuocGia/detailLaDeChimPhuong", CENTRE)

artifacts = []


def slug(text):
    text = unicodedata.normalize("NFD", text.lower().replace("đ", "d"))
    return re.sub(r"[^a-z0-9]+", "-", "".join(x for x in text if not unicodedata.combining(x))).strip("-")


def reference(key):
    s = sources[key]
    return dict(kind=s["kind"], authors=s["author"], title=s["title"], publisher=s["publisher"],
                year=s["year"], pages="31–34" if key == s9 else None, url=s["url"],
                accessedAt=DATE, note=s["notes"])


def record(number, name, kind, periods, materials, dating, location, summary, body, significance, keys,
           *, dimensions=None, relics=(), inscription=None, form="OBJECT", sourceIdentity=None,
           usage=None, origin=None, nameEn=None, count=None):
    code = f"HV-{number:04}"
    missing = {"cover": "Chưa có tệp ảnh đúng đối tượng có căn cứ quyền tái sử dụng.",
               "audio": "Chưa có file audio được phép sử dụng."}
    if dimensions is None:
        missing["dimensionsText"] = "Nguồn truy cập chưa cung cấp số đo đủ tin cậy cho tiêu bản này."
    if not materials:
        missing["materials"] = "Chưa xác định được chất liệu chính xác từ mô tả nguồn."
    if not periods:
        missing["periods"] = "Nguồn chỉ xác nhận hiện vật, chưa xác định riêng niên đại."
    if not relics:
        missing["relic_ids"] = "Không có căn cứ liên kết với một POI cụ thể trong sơ đồ."
    if sourceIdentity is None:
        missing["source_identity"] = "Chưa công bố định danh kiểm kê/tiêu bản; mã HV do dự án cấp."
    if usage is None:
        missing["usage"] = "Chưa xác định công dụng cụ thể từ nguồn."
    if nameEn is None:
        missing["nameEn"] = "Chưa có tên tiếng Anh đã đối chiếu."
    if inscription is None:
        missing["inscription"] = "Nguồn không ghi nhận minh văn riêng."
    if origin is None:
        missing["origin"] = "Chưa xác định cơ sở sản xuất."
    text = summary + " " + body
    artifacts.append(dict(
        id=code, code=code, name=name, slug=slug(name), nameEn=nameEn, altNames=[],
        type=f"CAT-AT-{kind}", periods=[f"PER-{p:04}" for p in periods],
        materials=[f"CAT-MAT-{m}" for m in materials], datingText=dating,
        dimensionsText=dimensions, locationText=location, discoveryLocation=location,
        origin=origin, summary=summary, bodyHtml=f"<p>{body}</p>",
        significanceHtml=f"<p>{significance}</p>", description=text, inscription=inscription,
        usage=usage, relic_ids=list(relics), article_ids=[], cover=None, gallery=[],
        media_ids=[], audio=None, audioTranscript=None, seoTitle=name + " | 18 Hoàng Diệu",
        seoDescription=summary[:160], references=[reference(key) for key in keys],
        source_ids=list(keys), language="vi", status="DRAFT", confidence="VERIFIED",
        data_type="DERIVED", rights="REUSABLE", created_at=DATE, updated_at=DATE,
        metadata={"record_scope": form, "source_identity": sourceIdentity, "collection_count": count,
                  "missing_fields": missing, "scope_note": "Nhóm loại hình đã được xác nhận tại 18 Hoàng Diệu, chưa định danh từng cá thể." if form == "TYPE_GROUP" else None}))


record(1, "Lá đề chim phượng Hoàng thành Thăng Long", "ROOF", [2], ["TERRACOTTA"], "Thế kỷ XI",
       "Hố A20, Khu A, 18 Hoàng Diệu",
       "Trang trí mái hình lá bồ đề với một đôi chim phượng, được tìm thấy tại hố A20 và công nhận là Bảo vật quốc gia năm 2021.",
       "Thân hiện vật dạng lá đề, có hoa văn đôi phượng ở hai mặt. Phần dưới uốn cong để ghép với ngói ở đỉnh mái; một số mảnh bệ bị khuyết và đã được phục nguyên. Hiện vật xuất lộ trong địa tầng có những dấu tích kiến trúc thời Lý – Trần.",
       "Sự kết hợp của lá bồ đề và hình phượng cho thấy ảnh hưởng của tư tưởng Phật giáo trong trang trí kiến trúc cung đình. Hình khối giúp nghiên cứu cách hoàn thiện bộ mái thời Lý.",
       [s1,s16,s17,s18], dimensions="Thân cao 77 cm, rộng tối đa 74 cm, dày khoảng 5–8 cm.", relics=["DT-0003"], sourceIdentity="A20-2918", usage="Trang trí nóc mái")
record(2, "Bát sứ thấu quang A9-2714", "CERAMIC", [4], ["PORCELAIN"], "Thế kỷ XV–XVI (Lê sơ; công nhận bảo vật ghi thế kỷ XV)",
       "Hố A9, lớp đổ lấp dòng chảy cổ giữa khu A và B, 18 Hoàng Diệu",
       "Chiếc bát sứ trắng xương mỏng, in hình rồng và chữ Quan; một trong hai bát ngự dụng được công nhận Bảo vật quốc gia năm 2021.",
       "Bát thanh nhẹ và có độ thấu quang. Hai rồng năm móng uốn quanh thành trong, chữ Quan đặt ở trung tâm. Các họa tiết được tạo bằng khuôn trước khi phủ men.",
       "Kỹ thuật chế tác đòi hỏi kiểm soát tốt nguyên liệu và quá trình nung. Minh văn và hình rồng là căn cứ nhận diện sản phẩm gắn với triều đình Lê sơ.",
       [s2,s17], relics=["DT-0003","DT-0017"], sourceIdentity="A9-2714 / BĐ02.A9.L5", inscription="官 (Quan)", usage="Đồ sứ ngự dụng")
record(3, "Bát sứ thấu quang A22-3071", "CERAMIC", [4], ["PORCELAIN"], "Thế kỷ XV (Lê sơ)",
       "Hố A22, khu A, 18 Hoàng Diệu",
       "Chiếc bát ngự dụng men trắng, hoa văn rồng và chữ Quan; mã tiêu bản A22-3071 phân biệt với bát A9-2714.",
       "Bát có đường kính miệng 12,5 cm, cao 6,5 cm; thành sứ nhẹ, mỏng và xuyên sáng. Hoa văn được in trong cốt trước khi tráng men. Nó là chiếc thứ hai trong cặp bảo vật được công nhận năm 2021.",
       "Tiêu bản cho thấy tay nghề của thợ gốm cung đình trong việc duy trì tỷ lệ cân đối và hoa văn sắc nét trên chất sứ mỏng.",
       [s2,s17], dimensions="Miệng 12,5 cm; cao 6,5 cm; đáy 6,35 cm; 114 g", relics=["DT-0003"], sourceIdentity="A22-3071 / BĐ02.A22.L9", inscription="官 (Quan)", usage="Đồ sứ ngự dụng")
record(4, "Đầu rồng thời Trần C7-5201", "ROOF", [3], ["TERRACOTTA"], "Thời Trần",
       "Hố C7, nền sân phía tây kiến trúc bát giác, 18 Hoàng Diệu",
       "Khối tượng đầu rồng cao khoảng 60 cm, được khai quật tại hố C7 và công nhận là Bảo vật quốc gia năm 2023.",
       "Đầu rồng được tạc dạng khối ba chiều với má lớn, miệng mở và mào uốn lượn. Vị trí phát lộ thuộc lớp cải tạo sân cạnh kiến trúc bát giác.",
       "Địa tầng và đặc điểm tạo hình góp phần nghiên cứu việc tu bổ kiến trúc qua thời Lý và Trần. Hiện vật là tư liệu về bộ mái có quy mô lớn.",
       [s3,s13,s14], dimensions="Cao 60 cm", relics=["DT-0009"], sourceIdentity="C7-5201", usage="Trang trí mái, con kìm")
record(5, "Đao cẩn tam khí Hoàng thành Thăng Long", "METAL", [3], ["METAL"], "Thế kỷ XIV",
       "Hố A10, khu A, 18 Hoàng Diệu",
       "Thanh đao kim loại thời Trần có kỹ thuật trang trí công phu, phát hiện ở hố A10 và được công nhận là Bảo vật quốc gia năm 2024.",
       "Đây là một hiện vật đơn chiếc với hình thức và kết cấu được ghi nhận có sự khác biệt so với các vũ khí từng được khảo sát trong không gian Hoàng thành. Hoa văn cẩn tạo nên giá trị thủ công độc đáo.",
       "Theo hồ sơ của Cục Di sản văn hóa, mức độ cầu kỳ của thanh đao gợi khả năng người sở hữu từng có địa vị cao. Chưa có chứng cứ về danh tính người sở hữu.",
       [s4], relics=["DT-0003"], usage="Binh khí")
record(6, "Lá đề lệch trang trí chim phượng đất nung thời Lý", "ROOF", [2], ["TERRACOTTA"], "Nửa đầu thế kỷ XI",
       "Khu khảo cổ 18 Hoàng Diệu, tầng đất tôn lấp kiến trúc thời Lý",
       "Lá đề lệch bằng đất nung có hình chim phượng, tiêu bản thời Lý được công nhận Bảo vật quốc gia năm 2024.",
       "Hiện vật được tạo thủ công, những chi tiết hình chim phượng được thể hiện bằng đường nét khắc chìm. Nó xuất lộ trong một lớp đất phủ lên dấu tích kiến trúc thời Lý.",
       "Đây là một trong những mẫu lá đề lệch có niên đại sớm, góp phần nhận diện trang trí kiến trúc và sự hòa quyện biểu tượng Phật giáo với biểu tượng hoàng gia.",
       [s5], usage="Trang trí mái")
record(7, "Sưu tập bát đĩa hoa lam ngự dụng thời Lê sơ", "CERAMIC", [4], ["CERAMIC"], "Thế kỷ XV–XVI",
       "Khai quật năm 2002 tại 18 Hoàng Diệu",
       "Bảy hiện vật gồm hai bát, năm đĩa hoa lam trang trí rồng năm móng, được công nhận là một sưu tập Bảo vật quốc gia năm 2023.",
       "Các đồ đựng có hình rồng năm móng vẽ bằng màu lam. Những hình khắc họa chuyển động của rồng được bố trí trên bề mặt gốm theo quy luật trang trí riêng của đồ ngự dụng.",
       "Bộ hiện vật cung cấp dữ liệu về thẩm mỹ của triều đình thời Lê sơ và kỹ thuật sản xuất đồ men lam cao cấp.",
       [s6], form="COLLECTION", count=7, usage="Đồ dùng ngự dụng")
record(8, "Bình ngự dụng thời Lê sơ", "CERAMIC", [4], ["CERAMIC"], "Thế kỷ XV",
       "Hố E4, khai quật năm 2008 tại khu E thuộc địa điểm khảo cổ 18 Hoàng Diệu; ngoài sơ đồ A–D",
       "Bình gốm men trắng tạo hình rồng, được phục hồi từ các mảnh khai quật tại hố E4 và công nhận là Bảo vật quốc gia năm 2024.",
       "Phần vòi và quai gợi hình một con rồng, các bộ phận được chế tác rồi ghép kết. Chiếc bình từng vỡ thành nhiều mảnh; hiện vật đã được phục hồi để nhận diện cấu trúc và hoa văn.",
       "Tiêu bản cho thấy sự phong phú về hình dáng đồ gốm dùng trong hoàng cung thời Lê sơ. Công dụng đựng rượu trong yến tiệc là cách diễn giải được công bố trong nghiên cứu.",
       [s7,s12], usage="Bình đựng, có thể dùng đựng rượu theo nghiên cứu")
record(9, "Nhóm gạch in chữ Giang Tây quân", "BRICK", [1], ["TERRACOTTA"], "Thời Đại La, thế kỷ VII–IX",
       "Tầng văn hóa Đại La tại 18 Hoàng Diệu",
       "Những viên gạch mang chữ Giang Tây quân trên mặt gạch được ghi nhận trong lớp khảo cổ tiền Thăng Long.",
       "Minh văn in nổi đặt trong một khung chữ nhật. Nhóm gạch thuộc hệ vật liệu có thể được sử dụng trong các công trình xây dựng trước khi kinh đô Thăng Long hình thành.",
       "Minh văn là tư liệu quan trọng để nghiên cứu lực lượng tham gia xây dựng thành lũy và quan hệ với thời thuộc Đường.",
       [s8,s9], form="TYPE_GROUP", inscription="Giang Tây quân", usage="Vật liệu xây dựng")
record(10, "Mảnh lá vàng trang trí rồng thời Lý", "METAL", [2], ["GOLD"], "Thời Lý",
       "Kiến trúc hố D4–D6, khu D, 18 Hoàng Diệu",
       "Mảnh vàng trang trí hình rồng ghi nhận trong dấu tích kiến trúc ở hố D4–D6.",
       "Nguồn giới thiệu chính thức ghi nhận mảnh lá vàng có đề tài hình rồng trong khu kiến trúc nhiều gian phát lộ ở khu D. Thông tin số đo và hình dáng đầy đủ chưa được công bố trong nguồn này.",
       "Việc phát hiện tại một mặt bằng kiến trúc cung cấp căn cứ nghiên cứu vật liệu và nghệ thuật trang trí cao cấp thời Lý.",
       [s8], relics=["DT-0008","DT-0014"])
record(11, "Mảnh ngói in chữ Hoàng Môn thự dận giám tạo", "TILE", [3], [], "Thời Trần",
       "Kiến trúc hố D4–D6, khu D, 18 Hoàng Diệu",
       "Nhóm mảnh ngói có minh văn liên quan Hoàng Môn thự được phát hiện trong mặt bằng kiến trúc khu D.",
       "Dòng chữ trên ngói được ghi nhận tại vị trí nền móng kiến trúc thời Lý – Trần. Đây là dữ liệu văn tự gắn với địa tầng khảo cổ; hiện chưa có số hiệu hay số lượng mảnh được cung cấp trong trang giới thiệu.",
       "Minh văn hỗ trợ nghiên cứu tên gọi và hoạt động sản xuất, xây dựng các công trình trong khu vực hoàng cung thời Trần.",
       [s8], form="TYPE_GROUP", relics=["DT-0008","DT-0014"], inscription="Hoàng Môn thự dận giám tạo", usage="Ngói kiến trúc")
record(12, "Mảnh ngói in chữ Kim Quang điện", "TILE", [], [], "Thời Lê (nguồn không chỉ rõ Lê sơ hay Lê Trung hưng)",
       "Kiến trúc hố D4–D6, khu D, 18 Hoàng Diệu",
       "Nhóm mảnh ngói mang tên Kim Quang điện được phát hiện trong mặt bằng khảo cổ khu D.",
       "Nhiều thời kỳ kiến trúc chồng lên nhau tại khu D. Các mảnh ngói có minh văn Kim Quang điện là một trong những di vật giúp nghiên cứu chức năng không gian của kiến trúc xưa.",
       "Tên gọi được lưu lại trong chính vật liệu khảo cổ giúp kết nối nghiên cứu kiến trúc với những ghi chép lịch sử. Chưa có cơ sở xác nhận mặt bằng hoàn chỉnh của cung điện.",
       [s8], form="TYPE_GROUP", relics=["DT-0008","DT-0014"], inscription="Kim Quang điện", usage="Ngói kiến trúc")
record(13, "Sưu tập đầu phượng thời Lý Hoàng thành Thăng Long", "ROOF", [2], ["TERRACOTTA"], "Thế kỷ XI–XII",
       "Khai quật tại 18 Hoàng Diệu",
       "Sưu tập năm khối tượng đầu phượng thời Lý được công nhận Bảo vật quốc gia trong đợt 13 năm 2024.",
       "Các tượng tạo khối đầu chim phượng với mỏ dài, mắt nổi và những dải bờm mềm mại. Nhiều kích thước khác nhau cho thấy sự đa dạng của bộ phận trang trí kiến trúc.",
       "Đây là bằng chứng về trình độ tạo hình và mỹ thuật kiến trúc thời Lý, đồng thời giúp hình dung đề tài trang trí của bộ mái cổ.",
       [s12], form="COLLECTION", count=5, usage="Trang trí kiến trúc")
record(14, "Sưu tập gốm Trường Lạc thời Lê sơ", "CERAMIC", [4], ["CERAMIC"], "Thế kỷ XV–XVI",
       "Khai quật tại 18 Hoàng Diệu",
       "Bộ sưu tập 36 hiện vật gốm có minh văn Trường Lạc, Trường Lạc khố và Trường Lạc cung.",
       "Các đồ dùng thuộc loại chén, bát và đĩa. Chữ được viết ở các vị trí khác nhau, một số dưới men trước khi nung, số khác được thêm sau khi nung. Bộ sưu tập được công nhận là Bảo vật quốc gia đợt 13.",
       "Các chữ ghi trên đồ gốm cho phép khảo sát việc quản lý và sử dụng đồ dùng trong không gian cung đình thời Lê sơ.",
       [s12], form="COLLECTION", count=36, inscription="Trường Lạc; Trường Lạc khố; Trường Lạc cung", usage="Đồ dùng cung đình")
record(15, "Viên gạch khắc chữ Chăm", "BRICK", [2,3], ["TERRACOTTA"], "Giai đoạn Lý – Trần theo ngữ cảnh nghiên cứu",
       "18 Hoàng Diệu",
       "Viên gạch được ghi hình và chú thích tại 18 Hoàng Diệu, có dòng chữ Chăm ở cả hai mặt.",
       "Theo bài nghiên cứu tại Bảo tàng Lịch sử quốc gia, chữ được tạo khi viên gạch còn chưa khô, trước khi nung. Vì vậy dấu vết văn tự có liên quan trực tiếp với khâu sản xuất vật liệu.",
       "Hiện vật là một tư liệu quan trọng để khảo sát khả năng đóng góp của thợ Chăm vào hoạt động xây dựng và mỹ thuật tại kinh thành.",
       [s10], inscription="Chữ Chăm; chưa có bản phiên âm được đối chiếu", usage="Vật liệu kiến trúc")
record(16, "Mô hình tháp gốm men trắng có hình vũ nữ", "CERAMIC", [2,3], ["CERAMIC"], "Giai đoạn Lý – Trần theo ngữ cảnh nghiên cứu",
       "18 Hoàng Diệu",
       "Tiêu bản mô hình tháp gốm men trắng trang trí vũ nữ được chú thích trong nghiên cứu về dấu ấn văn hóa Chămpa.",
       "Hình vũ nữ được thể hiện trên mô hình kiến trúc bằng gốm men trắng. Bài nghiên cứu dùng hình tượng này khi đặt nghệ thuật Thăng Long trong đối sánh với nghệ thuật Chăm.",
       "Hiện vật góp phần tìm hiểu sự giao lưu trong tạo hình và trang trí. Các nhận định về nguồn ảnh hưởng cụ thể cần được kiểm chứng thêm từ tư liệu chuyên ngành.",
       [s10])
record(17, "Cấu kiện đá trang trí hoa dây", "STONE", [2,3], ["STONE"], "Giai đoạn Lý – Trần theo ngữ cảnh nghiên cứu",
       "18 Hoàng Diệu",
       "Cấu kiện đá có họa tiết hoa dây được ghi nhận bằng ảnh chú thích riêng tại 18 Hoàng Diệu.",
       "Chi tiết chạm khắc thực vật trên bề mặt đá là tư liệu nghiên cứu trang trí kiến trúc. Nguồn đối chiếu hình ảnh với hoa dây trên kiến trúc Chăm, nhưng không cung cấp số hiệu tiêu bản.",
       "So sánh các đề tài hoa văn cho phép tìm hiểu giao lưu thẩm mỹ và kỹ thuật điêu khắc trong không gian kinh thành.",
       [s10], usage="Cấu kiện kiến trúc")
record(18, "Lá đề lệch trang trí rồng", "ROOF", [2,3], [], "Giai đoạn Lý – Trần theo ngữ cảnh nghiên cứu",
       "18 Hoàng Diệu",
       "Tiêu bản lá đề lệch có hình rồng được ghi hình riêng tại khu khảo cổ 18 Hoàng Diệu.",
       "Hoa văn rồng nằm trong hình dáng lá đề lệch. Bài nghiên cứu xem đây là một kiểu trang trí có thể đặt trong đối sánh nghệ thuật khu vực.",
       "Hiện vật góp phần phân biệt các dạng trang trí mái và tìm hiểu cách thể hiện hình rồng trong nghệ thuật Đại Việt.",
       [s10], usage="Trang trí kiến trúc")
record(19, "Mặt hổ phù đất nung", "ROOF", [2,3], ["TERRACOTTA"], "Giai đoạn Lý – Trần theo ngữ cảnh nghiên cứu",
       "18 Hoàng Diệu",
       "Hiện vật đất nung hình mặt hổ phù được chú thích riêng trong bài khảo cứu về nghệ thuật tạo hình tại Thăng Long.",
       "Khuôn mặt được cách điệu thành hoa văn kiến trúc. Bài nghiên cứu dùng hình hiện vật để đối chiếu với biểu tượng Kala trong nghệ thuật Chămpa.",
       "Sự hiện diện của kiểu tạo hình linh thú cung cấp thêm căn cứ khảo sát mỹ thuật cung đình và sự giao lưu văn hóa.",
       [s10], usage="Trang trí kiến trúc")
record(20, "Mảnh đầu rồng thời Lý tại hố A11", "ROOF", [2], [], "Thời Lý",
       "Hố A11, khu A, 18 Hoàng Diệu",
       "Mảnh đầu rồng cỡ lớn ở hố A11 còn phần mào; chiều cao tượng được phục nguyên khoảng 110 cm.",
       "Tiêu bản là tư liệu về kiểu đầu rồng kiến trúc có quy mô lớn. Phần còn lại hiện biết là mào, do đó chiều cao được công bố thuộc hình thể phục nguyên.",
       "Đối chiếu tiêu bản này với các đầu rồng thời Trần hỗ trợ nghiên cứu sự tiếp nối của truyền thống trang trí mái.",
       [s14], dimensions="Chiều cao phục nguyên 110 cm (không phải số đo phần gốc còn lại)", relics=["DT-0003"], usage="Trang trí kiến trúc")
record(21, "Nhóm đầu ngói ống hình mặt linh thú thời Đại La", "TILE", [1], ["TERRACOTTA"], "Thế kỷ VII–IX",
       "Tầng văn hóa tiền Thăng Long tại 18 Hoàng Diệu",
       "Đầu ngói ống trang trí linh thú thuộc hệ thống vật liệu kiến trúc được khai quật ở địa tầng Đại La.",
       "Trang trí nằm trên mặt đầu ngói, tạo điểm nhấn cho bề ngoài công trình lợp ngói. Loại hình này được ghi nhận trong nghiên cứu chuyên ngành về vật liệu kiến trúc tiền Thăng Long.",
       "Sự xuất hiện của loại vật liệu chuyên biệt cho thấy trong giai đoạn trước thế kỷ XI đã có kỹ thuật xây dựng và trang trí mái đáng chú ý.",
       [s8,s9], form="TYPE_GROUP", usage="Lợp và trang trí diềm mái")
record(22, "Nhóm đầu ngói ống trang trí mặt hề thời Đại La", "TILE", [1], [], "Thế kỷ VII–IX",
       "Tầng văn hóa Đại La tại 18 Hoàng Diệu",
       "Loại đầu ngói ống trang trí mặt hề được ghi trong danh mục di vật thuộc lớp kiến trúc tiền Thăng Long.",
       "Bộ phận đầu ngói mang đồ án gương mặt cách điệu. Hiện chưa có số hiệu riêng hoặc hồ sơ đo vẽ của từng tiêu bản từ nguồn truy cập.",
       "Đồ án cho thấy tính đa dạng trong nghệ thuật trang trí mái trước khi hình thành kinh đô Thăng Long.",
       [s8], form="TYPE_GROUP", usage="Ngói lợp trang trí")
record(23, "Nhóm đầu ngói ống hoa sen thời Đại La", "TILE", [1], ["TERRACOTTA"], "Thời Đại La",
       "Tầng văn hóa tiền Thăng Long tại 18 Hoàng Diệu",
       "Loại đầu ngói ống trang trí hoa sen được ghi nhận trong lớp vật liệu kiến trúc trước thời Lý.",
       "Đầu ngói có họa tiết thực vật. Cùng với các loại hình mặt linh thú và vật liệu xây dựng khác, nó góp phần nhận diện kiến trúc đã từng tồn tại ở khu di tích.",
       "Sự hiện diện của hoa sen trong vật liệu xây dựng là căn cứ khảo sát thẩm mỹ tiền Thăng Long và sự tiếp nối ở các giai đoạn sau.",
       [s9], form="TYPE_GROUP", usage="Lợp và trang trí mái")
record(24, "Nhóm gạch lát hình cá sấu trong sóng nước thời Đại La", "BRICK", [1], ["TERRACOTTA"], "Thời Đại La",
       "Tầng văn hóa tiền Thăng Long tại 18 Hoàng Diệu",
       "Gạch vuông có hình cá sấu giữa sóng nước, được ghi nhận trong khảo cứu vật liệu kiến trúc Đại La.",
       "Phần trang trí diễn tả cá sấu đang bơi, nổi lên giữa những lớp sóng. Hoa văn nằm trên một mặt viên gạch vuông.",
       "Loại gạch này là tư liệu nghiên cứu nghệ thuật trang trí bề mặt các công trình kiến trúc trước thời Lý và ảnh hưởng văn hóa khu vực.",
       [s9], form="TYPE_GROUP", usage="Lát nền")
record(25, "Nhóm gạch lát hoa sen thời Đại La", "BRICK", [1], ["TERRACOTTA"], "Thời Đại La",
       "Tầng văn hóa tiền Thăng Long tại 18 Hoàng Diệu",
       "Gạch lát vuông trang trí bông sen nhìn trực diện, được xác nhận trong hệ vật liệu kiến trúc Đại La.",
       "Bông sen được tạo nổi với cánh dày, kết hợp các đường viền hình học. Đây là một dạng hoa văn trên gạch lát nền tại lớp khảo cổ tiền Thăng Long.",
       "Hiện vật phản ánh sự chú trọng mỹ thuật trên vật liệu dùng ở kiến trúc và bổ sung dữ liệu so sánh với các thời kỳ về sau.",
       [s9], form="TYPE_GROUP", usage="Lát nền")
record(26, "Gạch in chữ Tráng phong quân", "BRICK", [4], ["TERRACOTTA"], "Thời Lê sơ",
       "18 Hoàng Diệu",
       "Viên gạch in tên Tráng phong quân có chú thích ảnh tại 18 Hoàng Diệu trong nghiên cứu gạch chữ Hán thời Lê sơ.",
       "Minh văn được in trên vật liệu gạch. Hình 3 của bài chuyên ngành cho biết rõ địa điểm phát hiện của tiêu bản.",
       "Tên đơn vị quân đội lưu lại trên vật liệu là nguồn tư liệu khảo cổ về cách tổ chức nhân lực xây dựng thời Lê sơ.",
       [s11], inscription="壮鋒軍 (Tráng phong quân)", sourceIdentity="Tiêu bản ảnh hình 3", usage="Vật liệu xây dựng")
record(27, "Gạch in chữ Dương Vũ quân", "BRICK", [4], ["TERRACOTTA"], "Thời Lê sơ",
       "18 Hoàng Diệu",
       "Viên gạch mang chữ Dương Vũ quân, được công bố bằng ảnh minh họa xác định địa điểm 18 Hoàng Diệu.",
       "Minh văn trên gạch gắn với phiên hiệu quân đội thuộc vệ Bình Sơn. Tư liệu khảo cứu phân loại gạch này cùng nhóm gạch quân đội ngoại đạo.",
       "Hiện vật có giá trị khi nghiên cứu sự tham gia của các đơn vị quân đội và nguồn cung ứng vật liệu phục vụ xây dựng.",
       [s11], inscription="揚武軍 (Dương Vũ quân)", sourceIdentity="Tiêu bản ảnh hình 6", usage="Vật liệu xây dựng")
record(28, "Gạch khắc chữ Thiết Cương ngũ ngũ", "BRICK", [4], ["TERRACOTTA"], "Thời Lê sơ",
       "18 Hoàng Diệu",
       "Viên gạch khắc chữ Thiết Cương ngũ ngũ, minh văn liên quan biên chế đơn vị quân đội thời Lê sơ.",
       "Chữ được khắc trực tiếp bằng tay trên gạch. Theo nghiên cứu chuyên ngành, minh văn thể hiện một cấp biên chế nhỏ trong quân đội.",
       "Dấu tích văn tự bổ sung thông tin cụ thể về cách tổ chức và huy động nhân lực trong xã hội thời Lê sơ.",
       [s11], inscription="鉄剛五伍 (Thiết Cương ngũ ngũ)", usage="Vật liệu xây dựng")
record(29, "Nhóm gạch in chữ Sùng Uy quân", "BRICK", [4], ["TERRACOTTA"], "Thời Lê sơ",
       "18 Hoàng Diệu",
       "Gạch mang tên Sùng Uy quân thuộc nhóm hiện vật chữ Hán của các đơn vị quân đội ngoại đạo được ghi nhận tại 18 Hoàng Diệu.",
       "Tên ghi trên gạch được bài chuyên ngành giải thích liên quan tới đơn vị thuộc vệ Lưu Thủ, đô ty Thanh Hóa. Số hiệu tiêu bản và kích cỡ cụ thể chưa được công bố ở đoạn mô tả.",
       "Minh văn góp phần phục dựng các mối liên hệ giữa lực lượng xây dựng tại kinh thành và đơn vị quân sự địa phương.",
       [s11], form="TYPE_GROUP", inscription="崇威軍 (Sùng Uy quân)", usage="Vật liệu xây dựng")
record(30, "Nhóm gạch in chữ Hùng Tiệp", "BRICK", [4], ["TERRACOTTA"], "Thời Lê sơ",
       "18 Hoàng Diệu",
       "Gạch có minh văn Hùng Tiệp được xác nhận trong nhóm gạch quân đội ngoại đạo phát hiện tại 18 Hoàng Diệu.",
       "Theo bài nghiên cứu, minh văn có liên quan đơn vị thuộc vệ Tĩnh Tây tại đô ty Tuyên Quang. Nguồn chưa xác định số hiệu kiểm kê của viên gạch cụ thể.",
       "Thông tin này bổ sung dữ liệu về tổ chức quân đội và sự cung ứng vật liệu kiến trúc trong giai đoạn Lê sơ.",
       [s11], form="TYPE_GROUP", inscription="雄捷 (Hùng Tiệp)", usage="Vật liệu xây dựng")
record(31, "Nhóm mảnh khuôn in hoa văn gốm hình rồng", "MOLD", [4], [], "Thời Lê sơ theo đối chiếu dòng gốm văn in",
       "18 Hoàng Diệu",
       "Mảnh khuôn in hình rồng được nghiên cứu như một dấu tích của quá trình sản xuất gốm men trắng văn in tại kinh thành.",
       "Các mảnh khuôn mang họa tiết rồng xuất hiện cùng nhóm đồ gốm men trắng văn in. Đây là loại vật liệu khảo cổ liên quan trực tiếp đến công đoạn tạo hoa văn.",
       "Nhóm mảnh khuôn giúp tìm hiểu quá trình chế tác đồ gốm cung đình, đồng thời là bằng chứng về hoạt động sản xuất tại kinh thành.",
       [s15], form="TYPE_GROUP", usage="Tạo hoa văn trên cốt gốm")
record(32, "Nhóm mảnh khuôn in hoa văn sóng nước", "MOLD", [4], [], "Thời Lê sơ theo đối chiếu dòng gốm văn in",
       "18 Hoàng Diệu",
       "Những mảnh khuôn in họa tiết sóng nước được ghi nhận trong khảo cứu về dòng gốm men trắng văn in tại 18 Hoàng Diệu.",
       "Khuôn là dụng cụ để tạo các họa tiết trên cốt gốm trước công đoạn tráng men. Nguồn chuyên ngành nhận diện hình sóng nước bên cạnh các mảnh khuôn hình rồng.",
       "Dấu vết dụng cụ sản xuất giúp nghiên cứu kỹ thuật tạo hoa văn và sự tổ chức nghề thủ công tại kinh thành.",
       [s15], form="TYPE_GROUP", usage="Tạo hoa văn trên cốt gốm")


def save(path, value):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    assert len({r["id"] for r in artifacts}) == len(artifacts)
    assert len({r["slug"] for r in artifacts}) == len(artifacts)
    assert all(20 <= len(r["summary"]) <= 300 for r in artifacts)
    save("datasets/artifacts.json", artifacts)
    save("sources/artifact-content-sources.json", list(sources.values()))
    print(f"{len(artifacts)} records, {len(sources)} source references")
