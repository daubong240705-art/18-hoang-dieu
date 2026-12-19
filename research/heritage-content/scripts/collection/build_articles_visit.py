"""Build sourced editorial content for the 18 Hoàng Diệu research dataset."""
from pathlib import Path
from datetime import date
import html
import json
import re
import unicodedata


ROOT = Path(__file__).resolve().parents[2]
DAY = '2026-12-19'
CENTER = 'Trung tâm Bảo tồn di sản Thăng Long – Hà Nội'
MUSEUM = 'Bảo tàng Lịch sử Quốc gia'
UNESCO = 'UNESCO / ICOMOS'


def save(path, value):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def slug(text):
    text = unicodedata.normalize('NFD', text.lower().replace('đ', 'd'))
    return re.sub(r'[^a-z0-9]+', '-', ''.join(c for c in text if not unicodedata.combining(c))).strip('-')


def ident(prefix, number):
    return f'{prefix}-{number:04}'


def ids(prefix, numbers):
    return [ident(prefix, n) for n in numbers]


def center_url(path):
    return f'https://hoangthanhthanglong.vn/{path}/'


# Sources are read and retained as citations. No external text, PDF, or images copied.
# Each entry records the exact evidentiary scope and observed access mode.
source_rows = [
    ('Central Sector of the Imperial Citadel of Thang Long - Hanoi', 'https://whc.unesco.org/en/list/1328', 'UNESCO World Heritage Centre', None, 'Các tiêu chí (ii), (iii), (vi), diện tích di sản 18,395 ha, năm ghi danh và ý nghĩa của 18 Hoàng Diệu trong quần thể.', 'OPEN'),
    ('Di tích khảo cổ học 18 Hoàng Diệu', center_url('di-tich-khao-co-hoc-18-hoang-dieu'), CENTER, '2023', 'Các khu khai quật, kiến trúc D4–D6, vật liệu có chữ và quy hoạch. Kế thừa DOC-01 khảo sát 18/12/2026, đối chiếu trích đoạn tìm kiếm.', 'SEARCH_AND_PRIOR'),
    ('Khu di tích khảo cổ học Hoàng thành Thăng Long', center_url('khu-di-tich-khao-co-hoc-hoang-thanh-long'), CENTER, '2013-09-23', 'Cổng 18 Hoàng Diệu được giới thiệu năm 2013; mở cửa dịp Đại lễ 2010. Kế thừa DOC-03.', 'SEARCH_AND_PRIOR'),
    ('Tầng văn hóa thời Tiền Thăng Long', center_url('tang-van-hoa-thoi-tien-thang-long'), CENTER, '2023-05-15', 'Lớp Đại La, cột gỗ, giếng, cống, gạch ghi Giang Tây quân, vật liệu mái.', 'OPEN'),
    ('Tầng văn hóa Lý – Trần trong khu khảo cổ 18 Hoàng Diệu', center_url('tang-van-hoa-ly-tran-trong-khu-khao-co-18-hoang-dieu'), CENTER, '2023-05-15', 'Móng sỏi, chân tảng, nền, sân gạch, cống, giếng, vật trang trí mái và đồ dùng.', 'SEARCH'),
    ('Tầng văn hóa thời Lê trong khu khảo cổ 18 Hoàng Diệu', center_url('tang-van-hoa-thoi-le-trong-khu-khao-co-18-hoang-dieu'), CENTER, '2023-05-15', 'Giếng đá, móng, gạch vồ, ngói men và đồ sứ ngự dụng; đối chiếu trang giới thiệu chính thức.', 'SEARCH'),
    ('Khu di tích trung tâm Hoàng thành Thăng Long', center_url('khu-di-tich-trung-tam-hoang-thanh-long'), CENTER, '2020-05-16', 'Bối cảnh dời đô, quan hệ khu khảo cổ và thành cổ, giao lưu qua gốm, tiền.', 'SEARCH'),
    ('Thi thiết kế Khu di tích khảo cổ học 18 Hoàng Diệu', center_url('thi-thiet-ke-khu-di-tich-khao-co-hoc-18-hoang-dieu'), CENTER, '2013', 'Khai quật 12/2002–3/2004 trên quy mô 19.000 m²; các lớp thời kỳ.', 'SEARCH'),
    ('Khu di tích 18 Hoàng Diệu đã được giao cho Hà Nội', 'https://baotanglichsu.vn/vi/Articles/3091/5528/khu-di-tich-18-hoang-dieu-dja-duoc-giao-cho-ha-noi.html', MUSEUM, '2009-06-25', 'Tin đăng lại; biên bản 19/5/2009 và ranh đất bàn giao, không phải ranh hiện hành.', 'SEARCH_AND_PRIOR'),
    ('Bàn giao khu di tích Hoàng thành cho Hà Nội', 'https://baotanglichsu.vn/VI/Articles/3091/9798/ban-giao-khu-di-tich-hoang-thanh-cho-ha-noi.html', MUSEUM, '2011-12-31', 'Tin đăng lại; bàn giao A và B ngày 28/12/2011.', 'SEARCH'),
    ('Hoàng thành Thăng Long được quy hoạch làm Công viên Văn hóa Lịch sử', 'https://baotanglichsu.vn/vi/Articles/3091/11617/hoang-thanh-thang-long-djuoc-quy-hoach-lam-cong-vien-van-hoa-lich-su.html', MUSEUM, '2012-06-13', 'Quyết định 696/QĐ-TTg và phạm vi quy hoạch lịch sử; không đồng nhất với hiện trạng.', 'SEARCH'),
    ('Bát sứ thấu quang Hoàng cung Thăng Long', center_url('bat-su-thau-quang-hoang-cung-thang-long'), CENTER, '2021-12-30', 'Hai bát men trắng Lê sơ; bát A9-2714, họa tiết rồng và chữ Quan.', 'SEARCH'),
    ('Lá đề chim phượng Hoàng thành Thăng Long', 'https://trungbayonline.hoangthanhthanglong.vn/BaoVatQuocGia/detailLaDeChimPhuong', CENTER, None, 'Lá đề thời Lý, cấu kiện mái; Quyết định 2198/QĐ-TTg ngày 25/12/2021.', 'SEARCH'),
    ('Đầu Rồng thời Trần – đỉnh cao nghệ thuật điêu khắc cung đình', center_url('dau-rong-thoi-tran-dinh-cao-nghe-thuat-dieu-khac-cung-dinh'), CENTER, '2026-11-18', 'Giới thiệu tượng đầu rồng phát hiện tại khu khảo cổ, bảo vật quốc gia.', 'SEARCH'),
    ('Trưng bày “Báu vật Hoàng cung Thăng Long”', center_url('trung-bay-bau-vat-hoang-cung-thang-long'), CENTER, '2022-09-07', 'Trưng bày di vật từ khai quật 2002–2004, phương thức trình chiếu họa tiết.', 'SEARCH'),
    ('Report of the joint WHC/ICOMOS Advisory Mission July 2023', 'https://whc.unesco.org/document/206229#page=26', UNESCO, '2023', 'Tr. PDF 26–29, khảo sát hai mái, sàn, giếng và thuyền được lấp bảo vệ; đối chiếu trực tiếp PDF và DOC-04.', 'OPEN_AND_PRIOR'),
    ('Report of the joint WHC/ICOMOS Advisory Mission July 2025', 'https://whc.unesco.org/document/224054#page=52', UNESCO, '2025', 'Mục 4.4, phương án bảo tàng ngoài trời; kết quả cuộc thi năm 2014, đề xuất đánh giá tác động.', 'OPEN_AND_PRIOR'),
    ('Tìm quá khứ cho tương lai', 'https://baotanglichsu.vn/vi/Articles/3127/9857/tim-qua-khu-cho-tuong-lai.html', MUSEUM, '2012', 'Các dòng chữ trên gạch, niên đại 1057, hiện vật giao lưu; nguồn tổng hợp khảo cổ.', 'SEARCH'),
    ('Viên gạch in chữ “Thu Vật huyện”, “Thu Vật hương” phát hiện tại khu di tích hoàng thành Thăng Long', 'https://hannom.vass.gov.vn/tong-muc-luc/32-vien-gach-in-chu-thu-vat-huyen-thu-vat-huong-phat-hien-tai-khu-di-tich-hoang-thanh-thang-long-506245', 'Đỗ Danh Huấn / Viện Sử học', '2009-08-11', 'Hiện vật BĐ 02. B18. L3, gạch vồ có chữ; định niên đại Hậu Lê bước đầu.', 'SEARCH'),
    ('Nghiệm thu cấp Bộ: Dự án chỉnh lý, nghiên cứu, đánh giá giá trị và lập hồ sơ khoa học khu di tích Hoàng Thành Thăng Long, năm 2021–2025', 'https://vass.gov.vn/hoat-dong-don-vi-56218/nghiem-thu-cap-bo-du-an-chinh-ly-nghien-cuu-danh-gia-gia-tri-va-lap-ho-so-khoa-hoc-khu-di-tich-hoan-562300', 'Viện Hàn lâm Khoa học xã hội Việt Nam', '2026', 'Phạm vi nhiệm vụ ABCD 2002–2004 và E 2008–2009, chỉnh lý và hồ sơ khoa học.', 'SEARCH'),
    ('Trang chủ Hoàng thành Thăng Long', 'https://hoangthanhthanglong.vn/', CENTER, None, 'Giờ mở cửa toàn di sản, địa chỉ/điện thoại cơ quan quản lý; nội dung động.', 'SEARCH'),
    ('Giá vé tham quan Hoàng thành Thăng Long', center_url('gia-ve-tham-quan-hoang-thanh-thang-long'), CENTER, '2025-01-02', 'Từ 1/1/2025, mức vé toàn khu di sản 100.000 đồng/lượt; các đối tượng giảm phí. Chưa xác minh điều kiện riêng 18 Hoàng Diệu.', 'SEARCH'),
    ('Nội quy tham quan Di sản Hoàng Thành Thăng Long', center_url('mot-so-quy-dinh-danh-cho-khach-tham-quan-di-san-the-gioi-hoang-thanh-thang-long'), CENTER, '2013-09-24', 'Nội quy di sản chung, bảo vệ hiện vật, đi theo chỉ dẫn, quay phim cần đồng ý, không flycam.', 'SEARCH'),
    ('Hướng dẫn tham quan Hoàng Thành Thăng Long', center_url('huong-dan-tham-quan-hoang-thanh-thang-long'), CENTER, '2013-09-24', 'Thời lượng tham quan toàn quần thể; không xác nhận lối đi riêng khu khảo cổ.', 'SEARCH'),
    ('Thông báo từ Trung tâm bảo tồn khu di sản Thăng Long – Hà Nội', center_url('khu-trung-tam-hoang-thanh-thang-long-tran-trong-thong-bao'), CENTER, '2025-11-27', 'Thông báo 18 Hoàng Diệu mở vào ngày 28–29/11/2025, đã hết hiệu lực.', 'SEARCH'),
    ('Hoàng thành Thăng Long mở cửa miễn phí vé tham quan Ngày Di sản văn hóa Việt Nam', center_url('hoang-thanh-thang-long-mo-cua-mien-phi-ve-tham-quan-ngay-di-san-van-hoa-viet-nam'), CENTER, '2026-11-23', 'Điều kiện miễn phí ngày 23–24/11/2026 cho toàn khu; đã hết hiệu lực.', 'SEARCH'),
    ('ICOMOS Evaluation, Central Sector of the Imperial Citadel of Thang Long – Hanoi', 'https://whc.unesco.org/document/152382#page=2', 'ICOMOS', '2010-03-17', 'Hình chữ L, liên hệ trục Cấm thành, địa tầng và khai quật năm 2002; báo cáo thông qua ngày 17/3/2010 dù trang lưu trữ ghi mới hơn.', 'OPEN_AND_PRIOR'),
    ('Hành trình di sản', center_url('hanh-trinh-di-san'), CENTER, '2015', 'Lập hồ sơ đề cử và hoạt động chuyên gia từ năm 2006.', 'SEARCH'),
    ('Bảo tồn và phát huy giá trị khu di tích Hoàng thành Thăng Long - Hà Nội', 'https://baotanglichsu.vn/vi/Articles/2004/68355/bao-ton-va-phat-huy-gia-tri-khu-di-tich-hoang-thanh-thang-long-ha-noi.html', MUSEUM, '2013', 'Khó khăn bảo tồn phế tích, tương tác lớp trước và lớp sau, hồ sơ diễn giải.', 'SEARCH'),
    ('04 – Web Du lịch; 13 – Quyết định của chủ dự án', None, 'Dự án 18 Hoàng Diệu', '2026-12-18', 'Tài liệu dự án chỉ đọc; route, sơ đồ 2D, mã QR chưa chốt, chức năng dự kiến.', 'LOCAL_READ_ONLY'),
]

sources = []
for number, (title, url, organization, published, evidence, access) in enumerate(source_rows, 1):
    source = {
        'id': ident('AVS', number), 'title': title, 'url': url, 'author': organization,
        'publisher': organization, 'publication_date': published, 'accessedAt': DAY,
        'accessed': DAY, 'resource_type': 'document' if number in (16, 17, 27, 30) else 'website',
        'kind': 'OTHER' if number == 30 else 'WEBSITE', 'confidence': 'VERIFIED',
        'license': 'CC BY-SA IGO 3.0 (description only)' if number == 1 else None,
        'rights': 'REFERENCE_ONLY', 'usage_rights': 'REFERENCE_ONLY',
        'verification_method': access, 'scope': evidence,
        'evidence_note': evidence, 'local_path': None, 'status': 'REFERENCE_ONLY',
        'limitations': 'Chỉ tham khảo dữ kiện; không lưu nguyên văn hay tài nguyên của nguồn.'
    }
    if number == 30:
        source['repository_reference'] = 'E:/GIT/heritage-project/docs/04-tourist-web.md; docs/13-decisions.md'
    if number == 1:
        source['license_url'] = 'https://creativecommons.org/licenses/by-sa/3.0/igo/'
    sources.append(source)
save('sources/article-visit-sources.json', sources)


def references(numbers):
    result = []
    for n in numbers:
        src = sources[n-1]
        stamp = src['publication_date']
        result.append({'kind': src['kind'], 'authors': src['author'], 'title': src['title'],
                       'publisher': src['publisher'], 'year': int(stamp[:4]) if stamp else None,
                       'pages': '26–29 (PDF)' if n == 16 else 'Mục 4.4' if n == 17 else None,
                       'url': src['url'], 'accessedAt': DAY, 'note': src['evidence_note']})
    return result


def common(prefix, n, source_numbers, confidence='VERIFIED', status='DRAFT', publishable=True):
    return {'id': ident(prefix, n), 'language': 'vi', 'status': status,
            'source_ids': ids('AVS', source_numbers), 'confidence': confidence,
            'data_type': 'DERIVED', 'created_at': DAY, 'updated_at': DAY,
            'publishable': publishable, 'media_ids': []}


def link_ids(relics=(), artifacts=(), periods=()):
    return {'relic_ids': ids('DT', relics), 'artifact_ids': ids('HV', artifacts), 'period_ids': ids('PER', periods)}


# title, sapo, topics, tags, periods, relics, artifacts, source IDs, sections
article_rows = [
    ('Đọc lịch sử từ lòng đất 18 Hoàng Diệu',
     'Từ một công trường khảo cổ, 18 Hoàng Diệu mở ra nhiều lớp ký ức về kinh đô Thăng Long, qua nền móng, giếng, gốm sứ và vật liệu kiến trúc.',
     (1, 3), (1, 5, 6), (1,2,3,4,5,6,7,9), (1,3,4,8,9), (), (1,7,8,27),
     [('Một địa điểm mang nhiều lớp thời gian', 'Đứng trước một hố khảo cổ, bạn có thể chỉ thấy những hàng gạch, những lỗ móng và phần đất còn dang dở. Đối với người nghiên cứu, thứ tự và vị trí của chúng lại là dữ kiện quan trọng. Tại 18 Hoàng Diệu, lớp dấu tích của các thời kỳ kế tiếp nhau cho phép nhận diện một khu vực đã được sử dụng qua nhiều thế hệ.'),
      ('Vì sao khu khảo cổ thuộc di sản thế giới?', 'Hãy hình dung kinh đô xưa qua hai loại tư liệu bổ sung nhau. Các công trình còn hiện diện trong khu Thành cổ giúp định hình không gian Hoàng thành, trong khi phía bên kia phố Hoàng Diệu là chứng cứ vật chất trong lòng đất. Cả hai hợp thành tài sản mà UNESCO ghi danh năm 2010.'),
      ('Nhìn gần để hiểu sâu', 'Thay vì tìm một cung điện nguyên vẹn, hãy chú ý đến dấu cột, mặt nền và mảnh vật liệu. Chúng cho biết cách tổ chức kiến trúc, kỹ năng chế tác và sự thay đổi của không gian qua thời gian. Với mỗi điểm, nội dung số có thể nối điều đang quan sát với tư liệu tham khảo và các hiện vật liên quan.')]),
    ('Đại La trước khi có kinh đô Thăng Long',
     'Những vật liệu màu xám, hệ thống giếng và cống cùng nền kiến trúc trong lớp đất sâu giúp nhận diện giai đoạn Đại La trước năm 1010.',
     (2,3), (1,4), (1,9), (13,), (9,), (4,18,27),
     [('Một lớp dấu tích sớm', 'Lịch sử tại địa điểm khảo cổ bắt đầu từ trước thời Lý. Ở tầng sâu, dấu kiến trúc bằng gỗ và các công trình dẫn nước cho thấy khu vực từng có hoạt động xây dựng. Gạch mang dấu chữ Giang Tây quân là một trong những vật chứng thường được dùng khi tìm hiểu lớp Đại La.'),
      ('Vật liệu như dấu mốc thời gian', 'Một viên gạch có thể mang thông tin vượt xa công dụng xây tường hay lát nền. Màu, kết cấu, cách nung và dấu chữ đều giúp nhà nghiên cứu đối chiếu vật liệu với các nhóm khác. Tuy vậy, vật liệu có thể được dùng lại; vì thế, niên đại của một viên gạch và thời điểm hình thành lớp kiến trúc chứa nó cần được xem xét cùng nhau.'),
      ('Di sản được tiếp nối', 'Khi khám phá lớp Đại La, ta hiểu rằng việc chọn Thăng Long làm kinh đô diễn ra trên nền tảng một địa điểm đã có lịch sử. Những chứng tích dưới các tầng thời Lý và về sau là bằng chứng trực tiếp cho chiều sâu ấy.')]),
    ('Năm 1010 và sự tiếp nối của một kinh đô',
     'Việc nhà Lý chuyển kinh đô về Đại La là bước ngoặt lịch sử; các dấu tích ở 18 Hoàng Diệu giúp nối sự kiện trong sử liệu với thực tế khảo cổ.',
     (2,), (1,2), (1,2,9), (3,4,10), (), (1,7,8),
     [('Từ Đại La đến Thăng Long', 'Năm 1010, vua Lý Công Uẩn quyết định chuyển kinh đô từ Hoa Lư về Đại La. Tên gọi Thăng Long gắn với bước chuyển này. Sự kiện giúp đặt những lớp kiến trúc thời Lý tại 18 Hoàng Diệu vào bối cảnh một kinh đô mới được xây dựng trên địa điểm có lịch sử trước đó.'),
      ('Câu chuyện được viết bằng dấu móng', 'Sử sách ghi lại những quyết định lớn, trong khi khảo cổ cho phép xem quá trình xây dựng từ góc độ vật chất. Một nền kiến trúc có hàng móng đều đặn đặt ra những câu hỏi về quy mô, nhịp cột và cách sắp xếp mặt bằng. Các tầng cũ còn lại bên dưới cho thấy việc sử dụng không gian liên tục qua nhiều đời.'),
      ('Một giới hạn cần nhớ khi tham quan', 'Ngày dời đô là mốc lịch sử của kinh thành. Từng hố khai quật chỉ có thể được định niên đại thông qua tài liệu và kết quả nghiên cứu tại chỗ. Vì thế, không nên dùng năm 1010 để gán ngày xây dựng cụ thể cho mọi nền móng mang đặc trưng thời Lý.')]),
    ('Những hàng chân cột kể chuyện kiến trúc',
     'Từ móng sỏi và chân tảng đá, người xem có thể tìm hiểu cấu trúc nhà gỗ và cách các nhà khảo cổ đọc lại mặt bằng cung đình.',
     (4,3), (2,1), (2,3), (3,4,5,10,11,14), (), (2,5,29),
     [('Dưới chân một ngôi nhà gỗ', 'Công trình gỗ cổ thường để lại ít cấu kiện trên mặt đất hơn công trình đá. Tại 18 Hoàng Diệu, các vị trí đỡ cột và phần nền đã cho nhà khảo cổ gợi ý về sự phân bố các gian kiến trúc. Hãy tìm những điểm lặp lại theo hàng, xem sự đều đặn và hướng của hàng móng để nhận diện tổ chức không gian.'),
      ('Chân tảng và móng sỏi', 'Chân tảng là bộ phận đỡ cột. Tầng Lý – Trần có cả dấu móng gia cố và chân tảng mang hình thức trang trí. Các dữ kiện này được đọc cùng với sân, lối nước và vật liệu xây dựng quanh chúng; chỉ nhìn một chân tảng riêng biệt thì chưa đủ để suy ra hình dáng toàn bộ tòa nhà.'),
      ('Từ bằng chứng đến diễn giải', 'Các bản vẽ, sơ đồ và mô hình là công cụ giúp du khách tưởng tượng cấu trúc kiến trúc đã mất. Khi có phần phục dựng, cần xem đó là cách diễn giải dựa trên tư liệu, với độ chắc chắn phụ thuộc vào kết quả nghiên cứu từng công trình.')]),
    ('Nước trong không gian cung đình',
     'Giếng, cống và dấu tích thoát nước không chỉ phục vụ sinh hoạt mà còn phản ánh cách người xưa xử lý địa hình và tổ chức không gian xây dựng.',
     (4,3), (4,1), (1,2,3,4,6), (6,13,15), (), (4,5,6,27),
     [('Từ nhu cầu hằng ngày', 'Mọi trung tâm cư trú đều cần nước. Với khu kiến trúc quy mô lớn, việc cung cấp nước và dẫn nước dư có ý nghĩa đặc biệt. Nghiên cứu tại 18 Hoàng Diệu ghi nhận các giếng và dấu cống trong nhiều tầng khảo cổ, tạo cơ hội so sánh kỹ thuật qua thời gian.'),
      ('Quan sát một công trình nước', 'Mỗi giếng có thể được nhận biết qua hình dạng thành, cách xếp vật liệu và quan hệ với mặt bằng xung quanh. Một cống lại cho thấy dấu hiệu về đường đi của nước. Khi đọc thông tin tại di tích, chú ý vật liệu nào đã được nhận diện và niên đại nào được tài liệu xác nhận.'),
      ('Kỹ thuật cũng là di sản', 'Những công trình phục vụ đời sống thường ít gây ấn tượng thị giác như tượng trang trí, nhưng cùng góp phần giải thích cách một kinh đô vận hành. Vị trí của từng giếng hoặc từng đoạn cống chưa được đo xác nhận phải được giữ ở mức thông tin nội dung, vì bản đồ số cần phản ánh dữ liệu thực tế.')]),
    ('Trang trí mái cung điện qua lá đề và đầu rồng',
     'Từ cấu kiện lá đề chim phượng thời Lý và tượng đầu rồng thời Trần, người xem có thể tìm hiểu nghệ thuật tạo hình của kiến trúc cung đình.',
     (4,5), (2,7,8), (2,3), (), (1,4), (5,13,14),
     [('Khi mái nhà trở thành tác phẩm nghệ thuật', 'Bên cạnh chức năng che mưa nắng, phần mái kiến trúc cung đình còn là nơi thợ thủ công thể hiện kỹ năng tạo hình. Những mảnh kiến trúc tìm thấy tại khu khảo cổ giúp nhận ra một phần nghệ thuật từng xuất hiện ở vị trí cao của công trình.'),
      ('Lá đề và hình chim phượng', 'Lá đề chim phượng thời Lý được giới thiệu trong trưng bày bảo vật quốc gia. Hình thức của nó gắn với cấu kiện mái, với bề mặt được tạo hình công phu. Quan sát ảnh được xác định đúng hiện vật sẽ giúp người xem phân biệt dáng chung của cấu kiện với các chi tiết trang trí.'),
      ('Đầu rồng thời Trần', 'Khối tượng đầu rồng tìm thấy tại 18 Hoàng Diệu cho thấy nghệ thuật điêu khắc thời Trần cũng có những sản phẩm nổi bật. Mỗi hiện vật cần được gắn với tên, niên đại và hồ sơ riêng. Sự tương đồng về mô típ rồng hay phượng không đủ để xác định một vật thuộc mái của công trình cụ thể nào.')]),
    ('Gốm sứ ngự dụng thời Lê sơ',
     'Hai chiếc bát sứ trắng thấu quang tìm thấy tại 18 Hoàng Diệu phản ánh trình độ kỹ thuật và thẩm mỹ của nghề gốm phục vụ hoàng cung.',
     (5,), (3,7,8), (4,), (), (2,3), (6,12,15),
     [('Từ đồ dùng tới chứng tích nghề thủ công', 'Khảo cổ học giúp ta biết về những vật dụng từng xuất hiện trong đời sống cung đình. Hai bát sứ thấu quang thời Lê sơ là trường hợp đặc sắc. Việc chúng được phát hiện trong khảo sát khu 18 Hoàng Diệu mở thêm hướng tìm hiểu kỹ thuật tạo xương sứ, phủ men và thực hiện hoa văn.'),
      ('Đọc hoa văn trên một chiếc bát', 'Khi xem tư liệu, hãy chú ý mối quan hệ giữa phần giữa lòng bát và phần trang trí xung quanh. Dấu chữ Quan và hình rồng là những chi tiết đáng lưu ý trong nhóm đồ sứ ngự dụng. Độ mỏng của thân bát cũng là yếu tố khiến họa tiết có thể được nhận ra dưới ánh sáng.'),
      ('Hai hiện vật, hai hồ sơ', 'Mỗi chiếc bát có mã đăng ký hoặc ký hiệu hiện vật riêng. Trưng bày số cần giữ những định danh đó để người đọc có thể xem đúng hình ảnh và tư liệu về từng chiếc. Việc gắn nhãn chính xác quan trọng không kém chất lượng của ảnh, nhất là khi các hiện vật có kiểu dáng gần nhau.')]),
    ('Dòng chữ trên viên gạch',
     'Gạch có minh văn là một loại chứng cứ đặc biệt, giúp nhà nghiên cứu tìm hiểu thời điểm chế tác, địa danh và tổ chức sản xuất vật liệu.',
     (3,5), (1,6,7), (1,2,3,4,6), (4,), (9,), (4,18,19),
     [('Vì sao một viên gạch được lưu hồ sơ?', 'Viên gạch có chữ cung cấp đồng thời hai nhóm thông tin. Chất liệu và hình thức thuộc về kỹ thuật xây dựng, còn dấu chữ có thể liên quan tên người, địa danh hoặc niên hiệu. Các nhà khảo cổ phải xem chữ cùng với vị trí phát hiện để hiểu đúng vai trò của hiện vật.'),
      ('Những ví dụ ở 18 Hoàng Diệu', 'Tư liệu khảo cổ nhắc đến gạch có chữ Giang Tây quân ở lớp Đại La. Có gạch ghi năm chế tác thuộc thế kỷ XI; một trường hợp khác mang hai tên Thu Vật, được tìm thấy ở hố B18 và được người nghiên cứu xếp vào niên đại Hậu Lê ở mức nhận định ban đầu.'),
      ('Một cách xem hiện vật', 'Trước khi suy luận từ dòng chữ, hãy kiểm tra hồ sơ xem chữ được in bằng khuôn, khắc hay viết, và vật được ghi nhận ở hố nào. Dấu chữ là dữ liệu hữu ích, nhưng không tự xác nhận tên của tòa nhà hoặc chủ nhân từng sử dụng nó.')]),
    ('Khu A, B và các dấu tích khai quật',
     'Hai khu A và B là các phần quan trọng của khu khảo cổ; những hàng móng, mặt nền và vật liệu giúp nhận ra các kiến trúc qua nhiều thời kỳ.',
     (3,4), (1,2,6), (2,3), (3,4,5,10,11), (), (2,5,10,29),
     [('Tên khu là cách tổ chức nghiên cứu', 'Khu A và Khu B là những đơn vị được dùng khi tổ chức khảo cổ và quản lý tư liệu tại 18 Hoàng Diệu. Việc đặt tên khu giúp nhà nghiên cứu liên hệ các kết quả đo đạc, bản vẽ và mẫu vật của các hố khác nhau một cách có hệ thống.'),
      ('Quan sát sự chồng xếp', 'Móng, nền gạch và các bộ phận liên quan đến kiến trúc Lý – Trần đã được nhận diện tại khu khảo cổ. Khi dấu móng xuất hiện gần nhau nhưng thuộc các lớp khác nhau, cần dùng mặt cắt địa tầng và hồ sơ khai quật để xác định thứ tự. Không gian nhìn từ trên cao có thể chứa nhiều giai đoạn xây dựng cùng một lúc.'),
      ('Một công việc tiếp diễn', 'Việc bàn giao A và B để quản lý vào cuối năm 2011 là bước chuyển trong công tác bảo tồn. Hành trình nghiên cứu, diễn giải và bảo vệ dấu tích vẫn cần tiếp tục. Trạng thái mở cửa của từng hố trưng bày phải được tra cứu riêng trước khi tham quan thực địa.')]),
    ('Từ cuộc khai quật đến di sản thế giới',
     'Các phát hiện ở 18 Hoàng Diệu trong những năm đầu thế kỷ XXI góp phần quan trọng vào hồ sơ ghi danh Khu Trung tâm Hoàng thành Thăng Long.',
     (2,6), (5,6), (), (1,), (), (1,8,9,28),
     [('Mốc khảo cổ 2002–2004', 'Đợt khai quật bắt đầu cuối năm 2002 đã mở rộng sự hiểu biết về khu vực trung tâm kinh đô. Đây là một công trường nghiên cứu quy mô lớn. Khảo cổ học đã tạo ra một hệ thống chứng cứ liên quan nhiều lớp cư trú và hoạt động xây dựng, để đặt cạnh sử liệu vốn đã biết.'),
      ('Từ thu thập đến bảo tồn', 'Các phát hiện làm xuất hiện nhu cầu vừa tiếp tục nghiên cứu, vừa giữ lại chứng tích có giá trị. Công tác hồ sơ, bàn giao quản lý và quy hoạch bảo tồn đã trở thành những bước quan trọng để bảo vệ địa điểm. Năm 2009 ghi nhận mốc bàn giao khu đất cho thành phố Hà Nội.'),
      ('Năm 2010', 'UNESCO ghi danh Khu Trung tâm Hoàng thành Thăng Long với ba tiêu chí về giá trị văn hóa. Khu khảo cổ là một thành phần quan trọng của tài sản này. Dịp kỷ niệm nghìn năm Thăng Long cũng đánh dấu việc giới thiệu khu khảo cổ rộng rãi hơn tới người dân.')]),
    ('Giữ gìn một di tích khảo cổ đang sống',
     'Bảo tồn 18 Hoàng Diệu đòi hỏi cân bằng giữa nghiên cứu, bảo vệ vật liệu và giúp công chúng tiếp cận những dấu tích nằm trong lòng đất.',
     (6,7), (5,1), (), (1,3,4,12), (), (16,17,20,29),
     [('Bảo tồn tại chỗ', 'Mỗi hố khảo cổ vừa là nơi chứa bằng chứng nghiên cứu vừa là đối tượng cần được bảo vệ trước tác động của môi trường. Khi đất, gạch và các cấu kiện cổ lộ ra, phương án trưng bày phải cân nhắc điều kiện bảo quản lâu dài. Có trường hợp vật được ghi nhận trong hồ sơ rồi bảo vệ dưới lớp đất thay vì giữ lộ thiên.'),
      ('Vai trò của mái che và tài liệu diễn giải', 'Mái bảo vệ, sàn quan sát hay sơ đồ có thể hỗ trợ khách tìm hiểu mà hạn chế tác động vào di tích. Mỗi phương án xây dựng mới phải được xem xét cùng bối cảnh di sản. Báo cáo tư vấn năm 2025 của UNESCO và ICOMOS mô tả phương án bảo tàng tại khu khảo cổ, kèm khuyến nghị nghiên cứu tác động.'),
      ('Hiểu về một kế hoạch', 'Bản vẽ dự án và hình phối cảnh mô tả ý tưởng tương lai ở thời điểm công bố. Để biết công trình nào thực sự được xây dựng và khu vực nào đang mở cửa, người tham quan cần xem thông tin cập nhật từ đơn vị quản lý.')]),
    ('Hướng dẫn đọc một hố khảo cổ',
     'Một số câu hỏi đơn giản giúp khách tìm hiểu dấu tích, so sánh tư liệu và tận dụng sơ đồ số khi khám phá 18 Hoàng Diệu.',
     (7,3), (1,6), (), (1,3,4), (), (4,5,23,30),
     [('Bắt đầu bằng vị trí', 'Tại một điểm giới thiệu, hãy xác định tên khu và loại dấu tích đang quan sát. Sơ đồ tương tác 2D của dự án dự kiến hỗ trợ mở nội dung theo từng điểm có vị trí xác định. Các điểm chưa xác định được vị trí vẫn có thể được đọc qua danh sách nội dung.'),
      ('Tiếp theo là thời kỳ và cấu tạo', 'Tìm thông tin về niên đại, loại vật liệu và bộ phận kiến trúc. Đọc chú thích ảnh trước khi so sánh với dấu tích trước mặt. Nếu hướng dẫn số có ảnh minh họa hay mô hình diễn giải, cần phân biệt ảnh tư liệu, phần nguyên gốc và phần phục dựng.'),
      ('Xem với ý thức bảo vệ', 'Giữ khoảng cách và tuân theo chỉ dẫn của khu di sản giúp bảo vệ phần khảo cổ. Khi có câu hỏi về một hiện vật hoặc điểm di tích, hãy đọc nguồn kèm theo. Nếu chưa có thông tin đủ chắc chắn, ghi nhận câu hỏi để hỏi người hướng dẫn hoặc tiếp tục tìm tư liệu.')]),
]


articles = []
for n, (title, summary, topics, tags, periods, relics, artifacts, source_numbers, sections) in enumerate(article_rows, 1):
    row = common('ART', n, source_numbers)
    row.update(link_ids(relics, artifacts, periods))
    row.update({'title': title, 'slug': slug(title), 'summary': summary, 'topics': ids('TOP', topics),
                'topic': ident('TOP', topics[0]), 'tags': ids('TAG', tags), 'cover': None,
                'gallery': [], 'images': [], 'author': 'Nhóm biên soạn nội dung dự án 18 Hoàng Diệu',
                'featured': n in (1,4,5,6,7,10), 'featuredOrder': n,
                'seoTitle': title, 'seoDescription': summary,
                'references': references(source_numbers), 'missing_fields': {'cover': 'Chờ ảnh đúng đối tượng có quyền tái sử dụng.'}})
    row['bodyHtml'] = ''.join(f'<h2>{html.escape(heading)}</h2><p>{html.escape(paragraph)}</p>' for heading, paragraph in sections)
    row['reading_minutes'] = max(1, round(sum(len(body.split()) for _, body in sections) / 180))
    row['content_path'] = f'processed/articles-content/{row["slug"]}.md'
    article_path = ROOT / row['content_path']
    article_path.parent.mkdir(parents=True, exist_ok=True)
    paragraphs = '\n\n'.join(f'## {heading}\n\n{body}' for heading, body in sections)
    refs = '\n'.join(f'- [{sources[s-1]["title"]}]({sources[s-1]["url"]}) (truy cập {DAY})' if sources[s-1]['url'] else f'- {sources[s-1]["title"]}, tài liệu nội bộ chỉ đọc.' for s in source_numbers)
    article_path.write_text(f'# {title}\n\n{summary}\n\n{paragraphs}\n\n## Nguồn tham khảo\n\n{refs}\n', encoding='utf-8')
    articles.append(row)
save('datasets/articles.json', articles)


def checkpoint(group, collected, verified, publishable, target, missing_image, note):
    progress_path = ROOT / 'sources/article-visit-progress.json'
    progress = json.loads(progress_path.read_text(encoding='utf-8')) if progress_path.exists() else {}
    progress[group] = {'target': target, 'discovered': collected, 'collected': collected,
                       'verified': verified, 'publishable': publishable, 'missing_image': missing_image,
                       'missing_source': 0, 'status': 'COMPLETE' if collected >= target and verified >= target else 'PARTIAL',
                       'next_steps': note}
    save('sources/article-visit-progress.json', progress)
    log = ROOT / 'sources/article-visit-log.md'
    previous = log.read_text(encoding='utf-8').splitlines() if log.exists() else []
    previous = [line for line in previous if line and not line.startswith(f'- {DAY} | {group} |')]
    line = f'- {DAY} | {group} | {collected} bản ghi, {verified} xác minh, {publishable} đủ điều kiện nội dung. {note}'
    log.write_text('\n'.join(previous + [line]) + '\n', encoding='utf-8')


checkpoint('articles', len(articles), len(articles), len(articles), 12, 12, 'Chờ gắn ảnh có quyền tái sử dụng. Bài viết biên soạn mới, không sao chép nguồn.')


# Dates for dynastic layers are broad dating ranges, not dates of individual constructions.
# title, time display, start year, end year, date, summary, details, periods, relics, artifacts, sources
event_rows = [
    ('Dấu tích Đại La', 'Thế kỷ VII–IX', 601, 900, None,
     'Những lớp đất sâu ghi nhận hoạt động xây dựng trước thời Lý.',
     'Cột gỗ, vật liệu kiến trúc và hệ thống giếng, cống của lớp Đại La giúp xác định một giai đoạn phát triển trước khi kinh đô Thăng Long hình thành.', (1,), (13,), (9,), (4,27)),
    ('Lớp văn hóa thế kỷ X', 'Thế kỷ X', 901, 1000, None,
     'Tư liệu ghi nhận lớp Đinh – Tiền Lê trong chuỗi địa tầng của khu khảo cổ.',
     'Các lớp trước thời Lý phản ánh sự tiếp nối lâu dài. Đây là niên đại lớp khảo cổ, cần thêm hồ sơ để chỉ rõ từng dấu tích tại từng hố.', (9,), (), (), (8,15,29)),
    ('Lý Công Uẩn dời đô về Đại La', 'Năm 1010', 1010, 1010, None,
     'Kinh đô được chuyển từ Hoa Lư đến Đại La, gắn với tên gọi Thăng Long.',
     'Sự kiện đặt cơ sở lịch sử để hiểu các lớp kiến trúc thời Lý tại khu khảo cổ. Ngày xây cụ thể của mỗi công trình cần căn cứ khảo cổ riêng.', (2,), (), (), (1,7)),
    ('Gạch ghi niên đại thời Lý', 'Năm 1057', 1057, 1057, None,
     'Dòng chữ trên vật liệu xây dựng lưu một mốc chế tác thuộc thời Lý.',
     'Tư liệu giới thiệu gạch có niên hiệu Long Thụy Thái Bình năm thứ tư (1057). Mốc này là dữ kiện của hiện vật được ghi chữ; nó không định niên đại tất cả dấu tích trong khu khảo cổ.', (2,), (), (), (18,)),
    ('Dấu tích kiến trúc và di vật thời Trần', 'Thế kỷ XIII–XIV', 1201, 1400, None,
     'Các nền kiến trúc, công trình nước và vật liệu trang trí phản ánh giai đoạn tiếp nối thời Lý.',
     'Hồ sơ khảo cổ nhận diện lớp Lý – Trần, cùng những hiện vật riêng thuộc thời Trần. Đây là một khoảng thời gian khảo cổ, không phải ngày xây công trình.', (3,), (6,11), (4,), (5,14)),
    ('Gốm ngự dụng thời Lê sơ', 'Thế kỷ XV–XVI', 1401, 1600, None,
     'Đồ sứ trắng thấu quang là một trong những chứng tích nghề thủ công phục vụ hoàng cung.',
     'Các bát sứ tìm thấy ở 18 Hoàng Diệu được quan tâm nhờ kỹ thuật chế tác, hoa văn và dấu chữ. Niên đại cụ thể của từng chiếc căn cứ hồ sơ hiện vật.', (4,), (), (2,3), (6,12)),
    ('Dấu tích kiến trúc và vật dụng thời Lê', 'Thế kỷ XV–XVIII', 1401, 1800, None,
     'Các lớp thời Lê chứa nhiều vật liệu xây dựng và đồ dùng cung đình.',
     'Gạch, ngói men, dấu móng, giếng và gốm sứ cho thấy sự biến đổi của không gian kiến trúc qua các lớp thời kỳ. Các mốc trên là khoảng niên đại tổng quát.', (4,6), (), (), (6,19)),
    ('Khai quật khảo cổ quy mô lớn', '12/2002 – 3/2004', 2002, 2004, '2002-12',
     'Đợt khai quật phát hiện nhiều dấu tích và hiện vật có giá trị tại 18 Hoàng Diệu.',
     'Viện Khảo cổ học khai quật trên diện tích khoảng 19.000 m² trong đợt này. Các phát hiện góp phần làm rõ lịch sử kinh đô qua chứng cứ trong lòng đất.', (), (1,), (), (8,20,27)),
    ('Chuẩn bị hồ sơ đề cử di sản thế giới', 'Từ năm 2006', 2006, None, None,
     'Thành phố và các cơ quan nghiên cứu phối hợp lập hồ sơ đề cử di sản.',
     'Hồ sơ đề cử bao gồm cả trục trung tâm Thành cổ và khu khảo cổ 18 Hoàng Diệu. ICOMOS ghi nhận tài sản vào Danh sách dự kiến ngày 21/6/2006. Quá trình chuẩn bị có sự tham gia của chuyên gia trong và ngoài nước.', (), (1,), (), (27,28)),
    ('Biên bản bàn giao khu đất', '19/5/2009', 2009, 2009, '2009-05-19',
     'Khu đất khảo cổ được chuyển giao về thành phố Hà Nội quản lý.',
     'Biên bản giao nhận ghi diện tích 45.383,1 m², loại phần dành cho dự án Nhà Quốc hội khỏi phạm vi bàn giao. Đây là thông tin của thời điểm bàn giao.', (), (1,), (), (9,)),
    ('UNESCO ghi danh di sản thế giới', '31/7/2010', 2010, 2010, '2010-07-31',
     'Khu Trung tâm Hoàng thành Thăng Long – Hà Nội được ghi vào Danh mục Di sản thế giới.',
     'Tài sản được ghi danh theo tiêu chí văn hóa (ii), (iii), (vi). Khu khảo cổ 18 Hoàng Diệu nằm trong tài sản này cùng các thành phần liên quan của Thành cổ.', (), (1,), (), (1,7)),
    ('Khu khảo cổ mở đón khách dịp Đại lễ', 'Năm 2010', 2010, 2010, None,
     'Địa điểm được mở đón khách lần đầu nhân dịp nghìn năm Thăng Long – Hà Nội.',
     'Việc đón khách đánh dấu bước phát huy giá trị của các dấu tích khảo cổ sau một giai đoạn nghiên cứu. Điều kiện tiếp cận hiện tại vẫn cần xác minh riêng.', (), (1,), (), (3,)),
    ('Bàn giao khu A và B', '28/12/2011', 2011, 2011, '2011-12-28',
     'Viện Khoa học xã hội Việt Nam bàn giao hai khu khảo cổ A và B cho Hà Nội quản lý.',
     'Mốc này khác mốc giao nhận khu đất năm 2009: nó liên quan việc chuyển giao hiện trạng khảo cổ tại hai khu để bảo tồn và phát huy giá trị.', (), (3,4), (), (2,10)),
    ('Phê duyệt quy hoạch tổng mặt bằng', '8/6/2012', 2012, 2012, '2012-06-08',
     'Quyết định 696/QĐ-TTg phê duyệt quy hoạch tổng mặt bằng khu 18 Hoàng Diệu.',
     'Quy hoạch hướng tới bảo tồn và diễn giải các dấu tích trong một công viên văn hóa lịch sử. Đây là quyết định quy hoạch, không phải chứng nhận công trình đã hoàn thành.', (), (1,), (), (2,11)),
    ('Cuộc thi phương án bảo tồn và trưng bày', 'Năm 2014', 2014, 2014, None,
     'Cuộc thi thiết kế đặt nền tảng cho ý tưởng bảo tàng tại khu khảo cổ.',
     'Báo cáo tư vấn năm 2025 xác nhận nguồn gốc phương án bảo tàng ngoài trời từ cuộc thi năm 2014. Thiết kế tiếp tục được xem xét để đáp ứng yêu cầu di sản.', (), (1,), (), (17,)),
    ('Lá đề chim phượng được công nhận bảo vật quốc gia', '25/12/2021', 2021, 2021, '2021-12-25',
     'Cấu kiện trang trí kiến trúc thời Lý được công nhận tại Quyết định 2198/QĐ-TTg.',
     'Hiện vật được phát hiện tại khu 18 Hoàng Diệu và là một trường hợp tiêu biểu trong việc giới thiệu nghệ thuật trang trí mái cung điện.', (2,), (), (1,), (13,)),
    ('Giới thiệu Báu vật Hoàng cung Thăng Long', 'Tháng 9/2022', 2022, 2022, '2022-09',
     'Trưng bày giới thiệu di vật tiêu biểu phát hiện từ cuộc khai quật tại 18 Hoàng Diệu.',
     'Bài giới thiệu của cơ quan quản lý vào tháng 9/2022 nêu việc sử dụng trình chiếu họa tiết để công chúng tìm hiểu kỹ hơn đồ gốm ngự dụng. Mốc là thời điểm giới thiệu, không xác định trưng bày còn mở hôm nay.', (), (), (2,3), (15,)),
    ('Đoàn tư vấn UNESCO và ICOMOS khảo sát', 'Tháng 7/2023', 2023, 2023, '2023-07',
     'Đoàn chuyên gia khảo sát khu di sản, trong đó có khu khảo cổ.',
     'Báo cáo mô tả tình trạng bảo vệ và diễn giải tại thời điểm khảo sát. Dữ liệu lịch sử về hiện trạng không đồng nghĩa với trạng thái tiếp cận hiện nay.', (), (1,3,4,12), (), (16,)),
    ('Tư vấn về phương án bảo tàng ngoài trời', 'Tháng 7/2025', 2025, 2025, '2025-07',
     'Đoàn tư vấn UNESCO và ICOMOS xem xét phương án bảo tàng 18 Hoàng Diệu.',
     'Khuyến nghị đề cao việc bảo vệ giá trị di sản, xem xét khối lượng xây dựng và đánh giá tác động của phương án. Công trình vẫn ở phạm vi đề xuất tại thời điểm báo cáo.', (), (1,), (), (17,)),
    ('Nghiệm thu dự án chỉnh lý hồ sơ khảo cổ 2021–2025', 'Năm 2026', 2026, 2026, None,
     'Viện Hàn lâm Khoa học xã hội Việt Nam công bố kết quả nghiệm thu dự án nghiên cứu.',
     'Dự án có nhiệm vụ lập hồ sơ khoa học, phân loại và nghiên cứu di tích, di vật từ các đợt khai quật vùng A–D, đồng thời có phạm vi riêng ở khu Nhà Quốc hội. Việc phân biệt phạm vi là cần thiết khi liên kết nội dung khu 18 Hoàng Diệu.', (), (1,), (), (20,)),
]
events = []
for n, (title, when, start, end, exact, summary, detail, periods, relics, artifacts, source_numbers) in enumerate(event_rows, 1):
    row = common('EVT', n, source_numbers)
    row.update(link_ids(relics, artifacts, periods))
    row.update({'title': title, 'date_text': when, 'start_year': start, 'end_year': end,
                'event_date': exact if exact and len(exact) == 10 else None,
                'event_month': exact if exact and len(exact) == 7 else None,
                'summary': summary, 'description': detail, 'bodyHtml': f'<p>{html.escape(detail)}</p>',
                'sortOrder': n, 'image': None, 'references': references(source_numbers)})
    events.append(row)
save('datasets/timeline-events.json', events)
checkpoint('timeline_events', len(events), len(events), len(events), 15, len(events), 'Mốc khoảng thời gian giữ nguyên khoảng; thiếu ảnh được cấp phép.')


# Visitor data separates verified organization-wide guidance from unknown site-specific conditions.
# key, title, scope, value, verified, sources, note, reference_value
visitor_rows = [
    ('address', 'Vị trí khu khảo cổ', 'ARQUEOLOGICAL_SITE', 'Số 18 phố Hoàng Diệu, Hà Nội; phía tây phố Hoàng Diệu, gần Nhà Quốc hội.', True, (3,9,27), 'Địa danh khu khảo cổ; không khẳng định cổng đang hoạt động.', None),
    ('management_office', 'Địa chỉ cơ quan quản lý', 'WHOLE_HERITAGE', 'Trung tâm Bảo tồn di sản Thăng Long – Hà Nội, số 19C phố Hoàng Diệu, phường Ba Đình, Hà Nội.', True, (21,), 'Địa chỉ văn phòng theo trang chính thức, không phải lối vào riêng 18 Hoàng Diệu.', None),
    ('website', 'Website cơ quan quản lý', 'WHOLE_HERITAGE', 'https://hoangthanhthanglong.vn/', True, (21,), 'Trang chính thức của đơn vị bảo tồn.', None),
    ('phone', 'Liên hệ tham quan', 'WHOLE_HERITAGE', '+84-437345427', True, (21,), 'Giữ nguyên cách ghi số điện thoại trên website; chưa xác nhận qua cuộc gọi.', None),
    ('opening_hours', 'Giờ mở cửa khu khảo cổ 18 Hoàng Diệu', 'ARQUEOLOGICAL_SITE', None, False, (21,25), 'Trang chủ đăng khung giờ chung, chưa xác nhận khung giờ riêng khu khảo cổ.', 'Khung giờ công bố cho toàn khu di sản: 08:00–17:00 mỗi ngày.'),
    ('opening_days', 'Ngày hoạt động riêng 18 Hoàng Diệu', 'ARQUEOLOGICAL_SITE', None, False, (21,25,26), 'Thông báo đặc biệt ngày 28–29/11/2025 hoặc 23–24/11/2026 đã hết hiệu lực.', 'Trang chủ ghi toàn di sản mở tất cả các ngày.'),
    ('opening_hours_general', 'Giờ tham quan công bố cho toàn Hoàng thành', 'WHOLE_HERITAGE', '08:00–17:00, tất cả các ngày trong tuần.', True, (21,), 'Giờ chung trên trang đơn vị quản lý; cần liên hệ để xác nhận điều kiện riêng của 18 Hoàng Diệu.', None),
    ('ticket_price', 'Giá vé riêng hoặc điều kiện vé vào khu 18 Hoàng Diệu', 'ARQUEOLOGICAL_SITE', None, False, (22,), 'Chưa có điều khoản xác nhận trực tiếp phí riêng, việc bao gồm khu khảo cổ hoặc quy tắc áp dụng hiện tại.', 'Toàn Khu Trung tâm Hoàng thành: 100.000 đồng/người/lượt từ 1/1/2025 theo thông báo chính thức.'),
    ('ticket_general', 'Mức vé công bố cho toàn Hoàng thành', 'WHOLE_HERITAGE', '100.000 đồng/người/lượt từ ngày 01/01/2025 theo thông báo ngày 02/01/2025.', True, (22,), 'Thông báo chung; chưa xác minh áp dụng riêng 18 Hoàng Diệu, không phải thông báo bán vé.', None),
    ('ticket_policy', 'Đối tượng miễn, giảm vé tại khu khảo cổ', 'ARQUEOLOGICAL_SITE', None, False, (22,26), 'Đề nghị xác nhận chính sách đang hiệu lực và phạm vi áp dụng với đơn vị quản lý. Không áp dụng sự kiện miễn vé đã kết thúc.', 'Thông báo toàn di sản ngày 02/01/2025 nêu mức giảm một nửa với người khuyết tật nặng, công dân Việt Nam từ 60 tuổi, người học từ 16 tuổi đủ giấy tờ và nhóm được hưởng ưu đãi văn hóa; miễn phí trẻ dưới 16 tuổi và người khuyết tật đặc biệt nặng theo điều kiện công bố.'),
    ('entrance', 'Cổng vào đang sử dụng', 'ARQUEOLOGICAL_SITE', None, False, (3,21,25), 'Nguồn năm 2013 nêu cổng số 18, trang chủ nêu địa chỉ cơ quan 19C. Không xác nhận cổng vào hiện tại.', 'Cổng số 18 được giới thiệu trong bài năm 2013.'),
    ('directions', 'Cách tiếp cận và phương tiện', 'ARQUEOLOGICAL_SITE', None, False, (9,24), 'Chưa có tuyến tiếp cận, điểm xuống xe và chỉ dẫn cổng vào được xác nhận hiện hành.', None),
    ('visit_rules', 'Quy định tham quan chung', 'WHOLE_HERITAGE', 'Theo chỉ dẫn tại chỗ; bảo vệ di tích và hiện vật; giữ vệ sinh; tuân thủ hướng dẫn của nhân viên.', True, (23,), 'Tóm lược nguyên tắc chung theo nội quy do Trung tâm công bố năm 2013. Xem nội quy hiện hành tại điểm đến.', None),
    ('photography', 'Quy định chụp ảnh cá nhân tại khu khảo cổ', 'ARQUEOLOGICAL_SITE', None, False, (23,), 'Nội quy chung đề cập quay/dựng phim và flycam, chưa nói đầy đủ điều kiện chụp ảnh cá nhân tại mọi điểm.', None),
    ('filming_general', 'Quay phim và thiết bị bay tại khu di sản', 'WHOLE_HERITAGE', 'Nội quy chung công bố yêu cầu được Trung tâm đồng ý khi quay/dựng phim và cấm thiết bị bay siêu nhẹ.', True, (23,), 'Dựa trên nội quy chung năm 2013; kiểm tra quy định tại chỗ.', None),
    ('facilities', 'Tiện ích tại khu khảo cổ', 'ARQUEOLOGICAL_SITE', None, False, (16,24), 'Chưa xác minh nhà vệ sinh, ghế nghỉ, nước uống hay điểm gửi xe riêng khu 18 Hoàng Diệu.', None),
    ('accessibility', 'Khả năng tiếp cận xe lăn', 'ARQUEOLOGICAL_SITE', None, False, (16,17), 'Chưa có khảo sát kích thước lối đi, độ dốc, thang và tuyến xe lăn đang hoạt động.', None),
    ('specific_access', 'Tình trạng mở cửa từng khu A, B, C, D', 'ARQUEOLOGICAL_SITE', None, False, (16,25), 'Không dùng quan sát năm 2023 hay thông báo 2025 để khẳng định tình trạng mở cửa chung hiện nay.', None),
    ('email', 'Email liên hệ tham quan', 'WHOLE_HERITAGE', None, False, (21,), 'Chưa xác minh email dành riêng cho khách tham quan.', None),
    ('advice', 'Lưu ý bảo vệ di sản', 'WHOLE_HERITAGE', 'Xem thông báo mới, xác nhận lối vào trước khi đến và làm theo giới hạn tiếp cận tại chỗ.', True, (23,25,26), 'Lời khuyên biên soạn dựa trên nội quy và các thông báo thay đổi lịch của cơ quan quản lý.', None),
]
visitors = []
for n, (key, title, scope, value, verified, source_numbers, note, reference_value) in enumerate(visitor_rows, 1):
    row = common('VIS', n, source_numbers, 'VERIFIED' if verified else 'UNKNOWN', publishable=verified)
    row.update({'key': key, 'name': title, 'title': title, 'scope': scope.replace('ARQUEOLOGICAL', 'ARCHAEOLOGICAL'),
                'value': value, 'verified': verified, 'verification_status': 'VERIFIED' if verified else 'UNVERIFIED',
                'verified_at': DAY if verified else None, 'checked_at': DAY,
                'verified_by': 'Nhóm nghiên cứu nội dung dự án' if verified else None,
                'reference_value': reference_value, 'note': note, 'references': references(source_numbers),
                'status': 'DRAFT'})
    visitors.append(row)
save('datasets/visitor-information.json', visitors)
checkpoint('visitor_information', len(visitors), sum(v['verified'] for v in visitors), sum(v['publishable'] for v in visitors), 14, 0, 'Thiếu xác nhận trực tiếp về cổng, tuyến, giờ, vé và điều kiện tiếp cận riêng khu khảo cổ; giữ value null.')


# question, answer, topic, keywords, sources, relics, artifacts, periods, classification
faq_rows = [
    ('18 Hoàng Diệu là nơi nào?', 'Đây là khu khảo cổ nằm phía tây phố Hoàng Diệu, thuộc Khu Trung tâm Hoàng thành Thăng Long – Hà Nội, nơi phát hiện nhiều lớp chứng tích từ thời Đại La đến các giai đoạn sau.', 'Tổng quan', ('18 Hoàng Diệu','khu khảo cổ'), (1,27), (1,), (), (), 'HISTORY'),
    ('18 Hoàng Diệu có phải toàn bộ Hoàng thành Thăng Long không?', 'Khu khảo cổ là một thành phần của di sản thế giới; khu Thành cổ phía bên kia phố Hoàng Diệu còn có các công trình và dấu tích liên quan. Diện tích và thông tin tham quan của toàn di sản không tự động áp dụng riêng cho khu khảo cổ.', 'Tổng quan', ('phạm vi','Hoàng thành'), (1,7,27), (1,), (), (), 'HISTORY'),
    ('UNESCO ghi danh Hoàng thành Thăng Long năm nào?', 'Năm 2010, Khu Trung tâm Hoàng thành Thăng Long – Hà Nội được ghi danh theo tiêu chí văn hóa (ii), (iii), (vi). Khu 18 Hoàng Diệu là một bộ phận của tài sản.', 'Tổng quan', ('UNESCO','2010'), (1,), (1,), (), (), 'HISTORY'),
    ('Vì sao các dấu tích dưới đất có giá trị?', 'Các lớp móng, nền, vật dụng và vật liệu được ghi nhận trong địa tầng giúp tìm hiểu sự thay đổi của kiến trúc, đời sống và vai trò của địa điểm trong nhiều thời kỳ lịch sử.', 'Khảo cổ', ('địa tầng','dấu tích'), (1,5,8), (), (), (), 'HISTORY'),
    ('Khai quật khu 18 Hoàng Diệu bắt đầu khi nào?', 'Đợt khai quật quy mô lớn bắt đầu tháng 12/2002 và kéo dài đến tháng 3/2004. Đây là mốc của đợt khai quật, không phải toàn bộ chương trình nghiên cứu về sau.', 'Khảo cổ', ('2002','khai quật'), (8,), (1,), (), (), 'HISTORY'),
    ('Diện tích ghi danh UNESCO là bao nhiêu?', 'Trang UNESCO ghi diện tích tài sản là 18,395 ha và vùng đệm 108 ha. Các số này dành cho toàn tài sản ghi danh, gồm khu khảo cổ và khu Thành cổ, chứ không phải diện tích 18 Hoàng Diệu riêng.', 'Tổng quan', ('diện tích','vùng đệm'), (1,), (), (), (), 'HISTORY'),
    ('Khu khảo cổ đã có lớp di tích nào trước thời Lý?', 'Có các dấu tích thuộc Đại La và tư liệu ghi nhận giai đoạn Đinh – Tiền Lê. Lớp Đại La đặc biệt có chứng cứ về nền, cột, giếng, cống và vật liệu xây dựng.', 'Lịch sử', ('Đại La','Đinh Tiền Lê'), (4,8), (13,), (), (1,9), 'HISTORY'),
    ('Nhà vua nào dời đô năm 1010?', 'Lý Công Uẩn (Lý Thái Tổ) chuyển kinh đô từ Hoa Lư về Đại La năm 1010. Sự kiện này tạo bối cảnh lịch sử cho các dấu tích kinh thành Thăng Long thời Lý.', 'Lịch sử', ('Lý Công Uẩn','1010'), (7,), (), (), (2,), 'HISTORY'),
    ('Có phải mọi công trình thời Lý ở đây xây năm 1010?', 'Không có căn cứ gán năm 1010 cho từng công trình. Đó là mốc dời đô; niên đại từng kiến trúc cần dựa trên kết quả nghiên cứu, địa tầng và vật liệu liên quan.', 'Lịch sử', ('niên đại','dời đô'), (5,7), (), (), (2,), 'HISTORY'),
    ('Thế nào là lớp địa tầng?', 'Đó là lớp đất và dấu tích hình thành trong quá trình sử dụng một địa điểm. Nhà nghiên cứu xác định quan hệ chồng xếp để phân biệt các giai đoạn, kết hợp hiện vật và tư liệu để định niên đại.', 'Khảo cổ', ('địa tầng','chồng lớp'), (4,29), (), (), (), 'HISTORY'),
    ('Có dấu tích thời Trần tại 18 Hoàng Diệu không?', 'Có. Các tài liệu giới thiệu lớp kiến trúc Lý – Trần và hiện vật riêng thời Trần, chẳng hạn tượng đầu rồng. Từng đối tượng cần được đối chiếu hồ sơ riêng.', 'Lịch sử', ('Trần','đầu rồng'), (5,14), (11,), (4,), (3,), 'HISTORY'),
    ('Lớp thời Lê chứa những gì?', 'Có dấu kiến trúc, móng, giếng, vật liệu xây dựng và đồ dùng. Đồ sứ ngự dụng tinh xảo là một nhóm di vật đáng chú ý trong các phát hiện thời Lê.', 'Lịch sử', ('Lê','gốm ngự dụng'), (6,12), (), (2,3), (4,6), 'HISTORY'),
    ('Chân tảng là gì?', 'Chân tảng là bộ phận đỡ chân cột. Dấu tảng đá và hệ trụ móng được nghiên cứu cùng mặt nền để nhận diện bố cục kiến trúc ở khu khảo cổ.', 'Kiến trúc', ('chân tảng','móng cột'), (5,), (5,), (), (2,3), 'HISTORY'),
    ('Vì sao có nhiều hàng móng lặp lại?', 'Các hàng móng có thể phản ánh vị trí cột và quy luật tổ chức gian kiến trúc. Cần đọc quan hệ địa tầng và bản vẽ khai quật trước khi kết luận các móng thuộc cùng công trình.', 'Kiến trúc', ('móng sỏi','gian nhà'), (2,5,29), (10,14), (), (2,3), 'HISTORY'),
    ('Gạch và ngói cổ giúp xác định những gì?', 'Hình thức, vật liệu, dấu chữ và vị trí phát hiện của gạch ngói hỗ trợ nghiên cứu niên đại, kỹ thuật xây dựng và trang trí kiến trúc.', 'Hiện vật', ('gạch','ngói'), (4,5,19), (), (), (), 'HISTORY'),
    ('Tại sao các giếng cổ quan trọng?', 'Giếng là dấu tích liên quan nhu cầu nước trong không gian cư trú. Vật liệu và kỹ thuật xây giếng ở những lớp khác nhau giúp nghiên cứu sự biến đổi kỹ thuật xây dựng.', 'Kiến trúc', ('giếng cổ','nước'), (4,6), (6,13), (), (1,3,4), 'HISTORY'),
    ('Có hệ thống cống thời Lý không?', 'Có dấu cống được ghi nhận trong tầng Lý – Trần và các lớp khác. Vị trí từng đoạn chỉ có thể khẳng định khi có hồ sơ bản đồ và khảo sát đủ căn cứ.', 'Kiến trúc', ('cống','thoát nước'), (2,5), (15,), (), (2,), 'HISTORY'),
    ('Khu A và B có liên quan gì tới cuộc khai quật?', 'A và B là tên phân khu khảo cổ trong khu vực 18 Hoàng Diệu, lưu dấu nhiều nền kiến trúc và lớp di vật. Hai khu được bàn giao cho thành phố quản lý vào cuối năm 2011.', 'Khảo cổ', ('khu A','khu B'), (2,10), (3,4), (), (), 'HISTORY'),
    ('Có thông tin gì về D4–D6?', 'Nguồn chính thức ghi nhận các lớp nền chồng nhau ở khu D4–D6, trong đó có mặt bằng kiến trúc Lý – Trần nhận diện qua các vị trí móng. Điều kiện nhìn thấy và vào tham quan hiện tại chưa xác minh.', 'Khảo cổ', ('khu D','D4–D6'), (2,), (8,14), (), (2,3), 'HISTORY'),
    ('Lá đề chim phượng là hiện vật gì?', 'Đây là cấu kiện trang trí mái kiến trúc thời Lý, phát hiện tại 18 Hoàng Diệu; trường hợp được công nhận bảo vật quốc gia ngày 25/12/2021 mang mô típ chim phượng.', 'Hiện vật', ('lá đề','phượng'), (13,), (), (1,), (2,), 'HISTORY'),
    ('Đầu rồng thời Trần được phát hiện ở đâu?', 'Đơn vị quản lý giới thiệu khối tượng đầu rồng thời Trần được tìm thấy tại khu khảo cổ 18 Hoàng Diệu. Hồ sơ hiện vật riêng cung cấp định danh cụ thể.', 'Hiện vật', ('đầu rồng','Trần'), (14,), (), (4,), (3,), 'HISTORY'),
    ('Bát sứ thấu quang thuộc thời kỳ nào?', 'Hai chiếc bát được đơn vị quản lý giới thiệu thuộc thời Lê sơ. Thân bát mỏng và kỹ thuật trang trí cho phép nhìn thấy chi tiết dưới ánh sáng.', 'Hiện vật', ('bát sứ','thấu quang'), (12,), (), (2,3), (4,), 'HISTORY'),
    ('Hai bát sứ có phải cùng một hiện vật không?', 'Đó là hai hiện vật riêng, cần giữ đúng mã và tư liệu hình ảnh từng chiếc dù kiểu dáng, hoa văn có nhiều điểm gần nhau.', 'Hiện vật', ('mã hiện vật','bát sứ'), (12,), (), (2,3), (4,), 'HISTORY'),
    ('Chữ Quan trên đồ sứ gợi ý điều gì?', 'Nguồn giới thiệu đồ sứ thời Lê liên hệ dấu chữ Quan với nhóm sản phẩm lò quan hoặc đồ dùng của cung đình. Việc xác định chức năng từng món vẫn dựa trên đặc điểm và hồ sơ hiện vật.', 'Hiện vật', ('chữ Quan','men trắng'), (6,12), (), (2,3), (4,), 'HISTORY'),
    ('Gạch Giang Tây quân được biết đến từ tầng nào?', 'Gạch có dấu chữ Giang Tây quân được ghi nhận trong tầng văn hóa Đại La; vật liệu có thể được sử dụng lại ở thời kỳ sau nên cần xét cả lớp phát hiện.', 'Hiện vật', ('gạch Giang Tây quân','Đại La'), (4,18), (), (9,), (1,), 'HISTORY'),
    ('Tại sao nói Thăng Long có giao lưu văn hóa?', 'UNESCO giải thích giá trị tài sản qua sự gặp gỡ nhiều ảnh hưởng văn hóa ở đồng bằng sông Hồng. Tư liệu hiện vật khu khảo cổ cũng ghi nhận đồ gốm và tiền từ những vùng khác.', 'Văn hóa', ('giao lưu','gốm'), (1,7,18), (), (), (), 'HISTORY'),
    ('Khi nào khu khảo cổ mở cửa cho khách lần đầu?', 'Trang giới thiệu chính thức cho biết khu khảo cổ mở đón khách lần đầu vào dịp kỷ niệm một nghìn năm Thăng Long – Hà Nội năm 2010.', 'Bảo tồn', ('Đại lễ','mở cửa 2010'), (3,), (1,), (), (), 'HISTORY'),
    ('Bảo tàng ngoài trời 18 Hoàng Diệu đã hoàn thành chưa?', 'Báo cáo UNESCO/ICOMOS năm 2025 mô tả phương án bảo tàng và các khuyến nghị chỉnh sửa. Bộ dữ liệu chưa xác minh tình trạng thi công hoặc hoàn thành tại thời điểm hiện tại.', 'Bảo tồn', ('bảo tàng','quy hoạch'), (17,), (1,), (), (), 'LIMITATION'),
    ('Có thể nhìn thấy chiếc thuyền cổ ở khu khảo cổ hôm nay không?', 'Tài liệu khảo sát năm 2023 ghi nhận thuyền được lấp lại để bảo vệ. Tình trạng trưng bày và khả năng tiếp cận hiện tại cần xác nhận với đơn vị quản lý.', 'Bảo tồn', ('thuyền cổ','bảo tồn'), (16,), (12,), (), (), 'LIMITATION'),
    ('Khu 18 Hoàng Diệu mở cửa lúc mấy giờ?', 'Trang đơn vị quản lý công bố giờ mở cửa toàn di sản 08:00–17:00 hằng ngày. Giờ mở cửa riêng và điều kiện vào khu khảo cổ 18 Hoàng Diệu chưa được xác nhận; nên kiểm tra thông báo mới.', 'Tham quan', ('giờ mở cửa','tham quan'), (21,25), (1,), (), (), 'LIMITATION'),
    ('Giá vé vào riêng khu 18 Hoàng Diệu là bao nhiêu?', 'Thông báo áp dụng từ 01/01/2025 ghi mức 100.000 đồng/người/lượt cho toàn Khu Trung tâm Hoàng thành Thăng Long. Chưa có xác nhận về mức phí riêng hoặc điều kiện sử dụng vé để vào 18 Hoàng Diệu.', 'Tham quan', ('giá vé','vé'), (22,), (1,), (), (), 'LIMITATION'),
    ('Khu khảo cổ có mở vào cuối tuần không?', 'Trang chủ cơ quan quản lý đăng lịch toàn khu di sản cho mọi ngày trong tuần. Chưa xác minh điều kiện riêng của 18 Hoàng Diệu và các hố trưng bày vào cuối tuần.', 'Tham quan', ('cuối tuần','lịch'), (21,25), (1,), (), (), 'LIMITATION'),
    ('Khách nên đến cổng nào?', 'Bài giới thiệu năm 2013 nêu cổng số 18 Hoàng Diệu. Chưa xác minh cổng hiện đang hoạt động, nên xem thông báo và liên hệ Trung tâm trước khi đến.', 'Tham quan', ('cổng vào','địa chỉ'), (3,21), (2,), (), (), 'LIMITATION'),
    ('Website chính thức của đơn vị quản lý là gì?', 'Trung tâm Bảo tồn di sản Thăng Long – Hà Nội công bố trang https://hoangthanhthanglong.vn/ với thông tin hoạt động và dành cho du khách.', 'Tham quan', ('website','liên hệ'), (21,), (), (), (), 'VISITOR'),
    ('Có thể liên hệ tham quan ở đâu?', 'Trang chính thức công bố số liên hệ tham quan +84-437345427 và địa chỉ cơ quan 19C Hoàng Diệu, Hà Nội. Thông tin này dành cho toàn khu di sản.', 'Tham quan', ('điện thoại','Trung tâm'), (21,), (), (), (), 'VISITOR'),
    ('Có được vào sát hoặc chạm các dấu tích không?', 'Khách cần làm theo chỉ dẫn và quy định bảo vệ hiện vật tại chỗ. Không nên tiếp cận khu vực ngoài ranh cho phép hoặc tự tác động vào vật liệu khảo cổ.', 'Tham quan', ('nội quy','hiện vật'), (23,), (), (), (), 'VISITOR'),
    ('Có được quay phim hoặc dùng flycam không?', 'Nội quy chung công bố việc quay/dựng phim cần được Trung tâm đồng ý và cấm thiết bị bay siêu nhẹ. Cần hỏi quy định hiện hành tại điểm đến.', 'Tham quan', ('quay phim','flycam'), (23,), (), (), (), 'VISITOR'),
    ('18 Hoàng Diệu có tuyến phù hợp cho xe lăn không?', 'Bộ dữ liệu chưa xác minh điều kiện tuyến xe lăn riêng của khu khảo cổ, gồm độ dốc và lối kết nối. Cần liên hệ đơn vị quản lý trước khi đi.', 'Tham quan', ('xe lăn','tiếp cận'), (16,17,21), (), (), (), 'LIMITATION'),
    ('Dự án có bản đồ 3D không?', 'Theo quyết định thiết kế hiện tại, MVP dùng sơ đồ 2D. Bản đồ 3D là phạm vi giai đoạn sau; không có mô hình 3D hoàn chỉnh để khám phá trong dataset này.', 'Website dự kiến', ('sơ đồ 2D','3D'), (30,), (), (), (), 'PROJECT_GUIDE'),
    ('Dùng sơ đồ 2D để xem di tích thế nào?', 'Theo đặc tả, khách có thể kéo hoặc phóng to sơ đồ, chọn một marker đã công khai để xem thẻ tóm tắt và mở chi tiết. Giao diện cũng dự kiến cung cấp danh sách điểm.', 'Website dự kiến', ('marker','bản đồ'), (30,), (), (), (), 'PROJECT_GUIDE'),
    ('Tại sao một di tích có thể không hiện trên sơ đồ?', 'Đặc tả chỉ cho hiển thị marker gắn với nội dung đã xuất bản và được bật. Di tích chưa xác định vị trí cũng chưa có marker; vẫn có thể tìm qua danh sách khi nội dung được công khai.', 'Website dự kiến', ('tọa độ','marker'), (30,), (), (), (), 'PROJECT_GUIDE'),
    ('Mã QR dẫn tới đâu?', 'Thiết kế giữ mã bất biến của di tích hoặc hiện vật để dẫn tới trang chi tiết. Định dạng cuối và domain QR đang chờ chốt; đường dẫn /qr/{code} là phương án nháp.', 'Website dự kiến', ('QR','mã di tích'), (30,), (), (), (), 'PROJECT_GUIDE'),
    ('Có cần đăng nhập để đọc nội dung du lịch?', 'Đặc tả xác định khách có thể xem nội dung công khai, sử dụng sơ đồ hoặc mở liên kết QR mà không cần đăng nhập.', 'Website dự kiến', ('đăng nhập','khách'), (30,), (), (), (), 'PROJECT_GUIDE'),
    ('Có thể tìm kiếm bằng tiếng Việt không dấu không?', 'Chức năng tìm kiếm dự kiến hỗ trợ truy vấn không dấu trên nội dung đã công khai, ví dụ viết “gieng co” khi tìm giếng cổ.', 'Website dự kiến', ('tìm kiếm','không dấu'), (30,), (), (), (), 'PROJECT_GUIDE'),
    ('Có thể nghe thuyết minh tất cả hiện vật không?', 'Đặc tả hỗ trợ phát audio khi nội dung đã có file được liên kết. Nếu chưa có âm thanh, khách có thể đọc nội dung hoặc transcript nếu có. Chưa có căn cứ khẳng định mọi điểm đã có file audio.', 'Website dự kiến', ('audio','thuyết minh'), (30,), (), (), (), 'PROJECT_GUIDE'),
    ('Có thể hỏi trợ lý AI về di tích đang xem không?', 'Thiết kế dự kiến cho phép gửi câu hỏi theo ngữ cảnh trang di tích hoặc hiện vật. Câu trả lời có nguồn tham khảo và cần thừa nhận khi dữ liệu chưa đủ.', 'Website dự kiến', ('AI','chatbot'), (30,), (), (), (), 'PROJECT_GUIDE'),
    ('Có phải website bán vé trực tuyến không?', 'Phạm vi hiện tại chỉ hiển thị thông tin tham quan và vé khi đã xác minh. Bán vé hoặc thanh toán trực tuyến nằm ngoài phạm vi.', 'Website dự kiến', ('vé','thanh toán'), (30,), (), (), (), 'PROJECT_GUIDE'),
]
faqs = []
for n, (question, answer, topic, keywords, source_numbers, relics, artifacts, periods, classification) in enumerate(faq_rows, 1):
    is_guide = classification == 'PROJECT_GUIDE'
    limitation = classification == 'LIMITATION'
    row = common('FAQ', n, source_numbers, 'UNKNOWN' if limitation else 'VERIFIED', publishable=not is_guide and not limitation)
    row.update(link_ids(relics, artifacts, periods))
    row.update({'question': question, 'answer': answer, 'topic': topic, 'keywords': list(keywords),
                'classification': classification, 'references': references(source_numbers),
                'knowledge_document_ids': [], 'use_for_chatbot': not is_guide and not limitation,
                'note': 'Hướng dẫn thiết kế dự kiến; chưa kiểm tra website đang chạy.' if is_guide else 'Chưa đủ căn cứ xác nhận điều kiện hiện tại.' if limitation else None})
    faqs.append(row)
save('datasets/faqs.json', faqs)
checkpoint('faqs', len(faqs), sum(f['confidence']=='VERIFIED' for f in faqs), sum(f['publishable'] for f in faqs), 40, 0, 'FAQ giới hạn dữ liệu và hướng dẫn thiết kế giữ riêng, không dùng như câu trả lời lịch sử chính thức.')
