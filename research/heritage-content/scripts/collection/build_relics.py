"""Chuẩn hóa POI đã nghiên cứu, biên soạn nội dung và sinh sơ đồ 2D từ dữ liệu OSM.

Chạy từ bất kỳ thư mục nào. Chỉ đọc snapshot nghiên cứu trước; ghi trong heritage-content.
"""
import csv
import hashlib
import html
import json
import re
import shutil
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PRIOR = ROOT.parent / 'heritage-18-hoang-dieu'
TODAY = '2026-12-19'


def load(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def put(relative, obj):
    path = ROOT / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def write(relative, text):
    path = ROOT / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8')


def slug(text):
    text = unicodedata.normalize('NFD', text.lower().replace('đ', 'd'))
    return re.sub(r'[^a-z0-9]+', '-', ''.join(c for c in text if not unicodedata.combining(c))).strip('-')


# Đọc catalog gốc, giữ nguyên ID ngoại trừ các nguồn mới của Phase 02.
with (PRIOR / 'sources.csv').open(encoding='utf-8-sig') as f:
    catalog = {row['id']: row for row in csv.DictReader(f)}

points = load(PRIOR / 'datasets/points-of-interest.json')['points']
ids = sorted({x for poi in points for x in poi['source_ids']} | {'DOC-05', 'DOC-06', 'DOC-17'})
sources = {}
for sid in ids:
    row = catalog[sid]
    is_osm = sid == 'GEO-01'
    sources[sid] = {
        'id': sid, 'title': row['title'], 'url': row['url'], 'author': row['author'],
        'publisher': row['author'], 'publication_date': row['publication_or_capture_date'],
        'accessed_at': row['accessed'], 'confidence': row['confidence'],
        'resource_type': row['resource_type'], 'license': row['license'],
        'license_url': row['license_url'] or None,
        'rights': 'REUSABLE' if is_osm else ('PERMISSION_REQUIRED' if sid == 'DOC-20' else 'REFERENCE_ONLY'),
        'local_path': 'raw/geospatial/osm-boundary-full.json' if is_osm else None,
        'notes': row['limitations'], 'verification_method': 'Kế thừa catalog nguồn đã kiểm tra ngày 18/12/2026.',
        'inherited_from': '../heritage-18-hoang-dieu/sources.csv',
    }


def new_source(sid, title, url, author, published, note):
    sources[sid] = dict(id=sid, title=title, url=url, author=author, publisher=author,
                        publication_date=published, accessed_at=TODAY, confidence='VERIFIED',
                        resource_type='WEBSITE', license=None, license_url=None, rights='REFERENCE_ONLY',
                        local_path=None, notes=note,
                        verification_method='Đọc kết quả và nội dung công khai qua web search/open trong Phase 02.')


center = 'Trung tâm Bảo tồn Di sản Thăng Long – Hà Nội'
new_source('REL-DOC-21', 'Central Sector of the Imperial Citadel of Thang Long - Hanoi',
           'https://whc.unesco.org/en/list/1328/', 'UNESCO World Heritage Centre', None,
           'Hồ sơ di sản thế giới số 1328; diện tích ghi danh áp dụng toàn bộ khu trung tâm.')
new_source('REL-DOC-22', 'Tầng văn hóa Lý – Trần trong khu khảo cổ 18 Hoàng Diệu',
           'https://hoangthanhthanglong.vn/tang-van-hoa-ly-tran-trong-khu-khao-co-18-hoang-dieu/', center, '2023-05-15',
           'Kết quả chỉ mục tìm kiếm của trang nguồn; đối chiếu bản tiếng Anh.')
new_source('REL-DOC-23', 'Tầng văn hóa thời Lê trong khu khảo cổ 18 Hoàng Diệu',
           'https://hoangthanhthanglong.vn/tang-van-hoa-thoi-le-trong-khu-khao-co-18-hoang-dieu/', center, '2023-05-15',
           'Mô tả tầng văn hóa thế kỷ XV–XVIII; không gán mỗi đồ vật cho một triều đại nếu niên đại chưa tách.')
new_source('REL-DOC-24', 'Nghiên cứu giá trị di sản Hoàng thành Thăng Long',
           'https://hoangthanhthanglong.vn/nghien-cuu-gia-tri-di-san-hoang-thanh-thang-long/', center, '2013',
           'Công bố các lớp văn hóa và lưu ý mức độ chắc chắn với lớp Đinh–Tiền Lê.')
new_source('REL-DOC-25', 'Ly Tran Cultural Layer in 18 Hoang Dieu archaeological area',
           'https://hoangthanhthanglong.vn/en/ly-tran-cultural-layer-in-18-hoang-dieu-archaeological-area/', center, '2013-08-20',
           'Bản tiếng Anh cùng tổ chức với REL-DOC-22, không tính là nguồn độc lập.')
for sid in ('DOC-01', 'DOC-02', 'DOC-04', 'DOC-16', 'DOC-17'):
    sources[sid]['verification_method'] += ' Phase 02 kiểm tra lại văn bản/chỉ mục công khai trực tiếp.'


def refs(sids):
    result = []
    for sid in sids:
        s = sources[sid]
        year = re.search(r'\b(?:19|20)\d{2}\b', s['publication_date'] or '')
        result.append(dict(kind='OTHER' if sid == 'GEO-01' else 'WEBSITE', authors=s['author'], title=s['title'],
                           publisher=s['publisher'], year=year[0] if year else None,
                           pages='26–29' if sid == 'DOC-04' else None, url=s['url'],
                           accessedAt=s['accessed_at'] if re.fullmatch(r'\d{4}-\d{2}-\d{2}', s['accessed_at'] or '') else TODAY,
                           note=s['notes'][:1000]))
    return result


def period_id(n):
    return f'PER-{n:04d}'


def relic_id(n):
    return f'DT-{n:04d}'


# Mỗi mục là nội dung biên soạn độc lập dựa trên catalog, không sao chép văn bản nguồn.
# Trường tọa độ và giới hạn tiếp cận lấy trực tiếp từ POI.
relic_content = [
    (1, 'Khu khảo cổ 18 Hoàng Diệu', 'RT-SITE', [1,9,2,3,8,4,5,6,7], 'Thế kỷ VII–XX',
     'Khu khảo cổ ở phía tây phố Hoàng Diệu lưu giữ nhiều tầng văn hóa, từ thời Đại La đến các triều đại phong kiến Việt Nam.',
     'Cuộc khảo cổ quy mô lớn cuối năm 2002 đã đưa ra ánh sáng cả một hệ thống di tích nằm dưới lòng đất. Các nhà nghiên cứu gọi bốn khu khai quật là A, B, C và D.',
     'Các dấu vết kiến trúc, công trình thủy và di vật thuộc nhiều thời kỳ giúp tìm hiểu quá trình hình thành, sử dụng và biến đổi không gian kinh đô. Khu khảo cổ là thành phần của di sản thế giới Khu trung tâm Hoàng thành Thăng Long, được UNESCO ghi danh năm 2010.',
     'Hãy bắt đầu bằng việc quan sát các lớp đất và những đường nét còn lại của kiến trúc. Từng viên gạch và nền móng là manh mối của đời sống kinh đô nhiều thế kỷ. Tại khu khảo cổ này, các dấu vết của những thời kỳ khác nhau có thể nằm ngay trên nhau. Sự nối tiếp ấy là điều khiến địa điểm trở nên đặc biệt. Hãy dành thời gian đọc bảng giới thiệu ở những điểm được phép tham quan để hiểu câu chuyện sau các hiện vật.', ['REL-DOC-21','DOC-17']),
    (2, 'Cổng số 18 đường Hoàng Diệu', 'RT-ENTRANCE', [], None,
     'Địa chỉ nhận diện của khu khảo cổ trên phố Hoàng Diệu. Vị trí cổng trên sơ đồ là ứng viên OSM cần xác nhận thực địa.',
     'Cổng gắn với địa chỉ 18 Hoàng Diệu, điểm tiếp cận khu đất khảo cổ ở phía tây phố Hoàng Diệu. Tư liệu được tổng hợp trong hồ sơ khảo cổ ghi nhận khu này đã đón khách từ năm 2010.',
     'Điểm nhận diện giúp khách phân biệt khu khảo cổ với phần Thành cổ nằm bên kia phố. Điều kiện vào từng cổng cần đối chiếu thông báo chính thức tại ngày tham quan.',
     'Bạn đang tìm hiểu địa chỉ của khu khảo cổ 18 Hoàng Diệu. Đây là một phần trong di sản Hoàng thành Thăng Long. Khi đến khu vực, hãy theo biển chỉ dẫn và hỏi nhân viên tại chỗ để biết lối vào đang hoạt động. Thông tin về cổng và tổ chức tham quan có thể thay đổi trong quá trình bảo tồn.', []),
    (3, 'Khu A', 'RT-ZONE', [2,3], 'Lý–Trần; các lớp văn hóa khác trong khu khai quật',
     'Khu A là một trong bốn khu khai quật, nổi bật với bằng chứng về các kiến trúc quy mô lớn thời Lý–Trần.',
     'Các nhà khảo cổ xác định ở phía bắc Khu A một hệ thống móng cột của kiến trúc nhiều gian. Phần phía nam ghi nhận những đơn nguyên có nền, chân tảng và sân gạch.',
     'Cách bố trí móng cho phép hình dung chiều hướng cùng nhịp điệu của công trình cổ. Khu A là một địa điểm quan trọng trong việc nghiên cứu kết cấu cung điện qua các thời kỳ.',
     'Nhìn xuống nền khảo cổ Khu A, bạn có thể tập trung vào những hàng móng từng nâng đỡ cột của công trình. Việc nhận ra các hàng lặp lại giúp người xem hiểu vì sao các nhà nghiên cứu có thể đọc được hình dạng một kiến trúc đã mất. Hãy chú ý sự khác biệt giữa chân tảng còn lộ và những vị trí chỉ được xác định nhờ dấu vết dưới đất. Từ đó, hình dung quy mô của các công trình gỗ trong kinh đô xưa.', ['REL-DOC-22']),
    (4, 'Khu B', 'RT-ZONE', [2,3], 'Lý–Trần; các lớp văn hóa khác trong khu khai quật',
     'Khu B bảo lưu nền kiến trúc nhiều giai đoạn, trong đó nổi bật là dấu tích chân tảng và mặt bằng kiến trúc tại hố B16.',
     'Hố B16 thuộc Khu B chứa bằng chứng về một công trình thời Trần, với các chân tảng đá chạm hoa sen. UNESCO/ICOMOS ghi nhận hệ thống mái che và lối quan sát trên cao trong chuyến khảo sát năm 2023.',
     'Các cấu kiện chịu lực và lớp nền chồng lên nhau giúp nghiên cứu nghệ thuật kiến trúc, đồng thời cho biết cách không gian hoàng cung biến đổi qua thời gian.',
     'Ở Khu B, hãy tìm các dấu tích liên quan đến việc đặt cột. Dù phần thân nhà bằng gỗ đã không còn, những khối đá và nền đầm vẫn giúp ta hiểu cách người xưa xây dựng. Các nhà khảo cổ còn nghiên cứu mối quan hệ giữa những mặt bằng chồng xếp để phân biệt từng giai đoạn. Khu B là một dịp để quan sát kiến trúc bằng chứng cứ dưới đất, thay vì chỉ nhìn một công trình hoàn chỉnh trên mặt đất.', ['REL-DOC-22']),
    (5, 'Chân tảng bằng đá thời Lý–Trần', 'RT-DISPLAY', [2,3], 'Thế kỷ XI–XIV (tên nhóm trưng bày)',
     'Nhóm chân tảng đá được giới thiệu tại khu khảo cổ, giúp nhận biết bộ phận kê chân cột trong các kiến trúc cung đình.',
     'Báo cáo của đoàn chuyên gia UNESCO/ICOMOS năm 2023 ghi nhận khu trưng bày chân tảng từ khai quật. Điểm tên tương ứng trong OSM nằm trên đường vào không gian khai quật.',
     'Đá kê cột là một phần cấu trúc quan trọng để truyền lực của cột xuống nền. Cần hồ sơ khai quật mới có thể khẳng định chân tảng cụ thể thuộc công trình nào.',
     'Khi nhìn những chân tảng đá, hãy tưởng tượng một cột gỗ được đặt lên mặt trên của khối đá. Bộ phận nhỏ này giữ một vai trò quan trọng đối với cả ngôi nhà. Hình dáng, cách chạm trang trí và sự phân bố của các chân tảng giúp nghiên cứu kiến trúc cổ. Mỗi viên đá còn có một câu chuyện riêng về vị trí tìm thấy và cấu kiện từng gắn với nó. Đó là lý do hồ sơ xuất xứ khảo cổ rất quan trọng.', ['REL-DOC-25']),
    (6, 'Giếng nước thời Trần', 'RT-WELL', [3], 'Thế kỷ XIII–XIV',
     'Giếng xây bằng gạch được ghi nhận tại khu khảo cổ, là bằng chứng về hệ thống cấp nước trong không gian cư trú thời Trần.',
     'Ảnh trong báo cáo UNESCO/ICOMOS năm 2023 cho thấy một giếng và biển giới thiệu ở khu khảo cổ. Các chùm ảnh tư liệu cùng năm mô tả giếng Trần sâu khoảng 2,4 m, với kết cấu xếp gạch.',
     'Giếng cho thấy tri thức chọn vị trí và sử dụng vật liệu xây dựng để phục vụ đời sống. Những thông số từ tư liệu cần được kiểm tra lại bằng hồ sơ đo đạc trước khi dựng không gian số chi tiết.',
     'Nước là điều kiện thiết yếu cho cuộc sống. Một chiếc giếng cổ còn lại dưới nền đất cho thấy người xưa đã tổ chức việc lấy nước ra sao. Hãy quan sát hình dạng vòng giếng và các hàng gạch nếu điểm này đang mở cho khách. Cách những viên gạch được đặt để tạo thành một vòng tròn là dấu vết của kỹ thuật xây dựng. Giếng cũng giúp ta nhận ra hoàng cung từng có cả những hạ tầng phục vụ sinh hoạt hàng ngày.', ['REL-DOC-22']),
    (7, 'Dấu tích nhà bát giác', 'RT-FOUNDATION', [2], 'Thời Lý (theo tư liệu ảnh năm 2023)',
     'Mặt bằng kiến trúc hình bát giác được ghi nhận ở Khu C. Hiện trạng bảo vệ và khả năng tiếp cận đang chờ xác nhận.',
     'Bài ảnh tháng 5/2023 mô tả dấu tích nhà bát giác thời Lý tại Khu C, khi điểm này được che bảo vệ. Bản đồ OSM ghi một đối tượng tên nhà bát giác tương ứng.',
     'Hình học của nền kiến trúc gợi mở nghiên cứu các dạng mặt bằng khác nhau thời Lý. Cần bản vẽ khai quật chi tiết để xác định bố cục và chức năng nguyên gốc.',
     'Nhà bát giác có tên gọi gợi nhớ một hình có tám cạnh. Tại khu khảo cổ, dấu tích dưới nền đất giúp các nhà nghiên cứu nhận biết hình dạng của mặt bằng. Kiểu bố trí này là một chủ đề thú vị khi so sánh với các kiến trúc nhiều gian. Nếu hiện trường đang được bảo vệ và chưa mở cho khách, bạn vẫn có thể tìm hiểu câu chuyện thông qua tư liệu khảo cổ và phần giới thiệu số.', []),
    (8, 'Khu D', 'RT-ZONE', [2,3], 'Nhiều giai đoạn; dấu tích rõ thời Lý–Trần',
     'Khu D ở phía tây khu khảo cổ có bảy hố khai quật; D4–D6 ghi nhận mặt bằng Lý–Trần và dấu tích chồng xếp.',
     'Đợt khai quật Khu D cho thấy nhiều nền kiến trúc ở các lớp khác nhau. Tư liệu bàn giao năm 2014 ghi nhận khu vực này, cũng như việc xử lý hiện vật sau khai quật.',
     'Khu D mở rộng hiểu biết về không gian cung đình về phía tây. Địa điểm phát hiện và địa điểm lưu giữ hiện vật hiện nay cần được ghi riêng trong hồ sơ.',
     'Khu D nằm về phía tây của địa điểm khảo cổ. Qua những hố khai quật, các nhà nghiên cứu nhận thấy nhiều kiến trúc đã từng xuất hiện và thay đổi tại đây. Một số dấu vết thuộc thời Lý và thời Trần được nhận diện rõ. Những đồ vật tìm thấy trong lớp đất giúp bổ sung manh mối về các công trình. Khi tham quan trên bản đồ số, hãy đọc thông tin với lưu ý rằng khu vực nghiên cứu và khu vực mở cửa thực tế có thể khác nhau.', []),
    (9, 'Khu C', 'RT-ZONE', [2], 'Nhiều giai đoạn; dấu tích thời Lý tại C3',
     'Khu C là một khu khảo cổ đã được xác nhận, nơi hố C3 ghi nhận dấu móng kê cột và cọc gỗ liên quan đến kiến trúc thời Lý.',
     'Khu C thuộc bốn phân khu do Viện Khảo cổ học đặt tên. Tư liệu khu C ghi nhận kết cấu nền và cọc ở hố C3. Một số dấu tích tại khu này đã từng được che bảo vệ.',
     'Bằng chứng nền móng và cọc giúp tìm hiểu kỹ thuật xử lý nền đất của kiến trúc cổ. Chưa có tọa độ chính xác cho ranh giới phân khu C trong sơ đồ sử dụng hiện tại.',
     'Một kiến trúc chắc chắn cần nền móng phù hợp với điều kiện đất. Khu C cho thấy những dấu vết có thể giúp hiểu cách người xưa chuẩn bị nền cho công trình. Hố C3 cung cấp thông tin về móng và các cọc gỗ liên quan. Dù chỉ còn các phần bên dưới, những chi tiết ấy là cơ sở để nghiên cứu cách xây dựng của những người thợ thời Lý.', []),
    (10, 'Dấu tích kiến trúc nhiều gian Khu A', 'RT-FOUNDATION', [2,3], 'Lý–Trần',
     'Mặt bằng kiến trúc lớn ở bắc Khu A được nhận diện nhờ 40 móng trụ sỏi xếp theo hệ thống hàng cột.',
     'Hồ sơ khảo cổ của Trung tâm nêu 40 móng cột, bố trí thành 10 hàng với bốn trụ mỗi hàng, tạo mặt bằng chín gian. Phạm vi phát lộ đạt hơn 70 m chiều dài và 18 m chiều rộng.',
     'Sự đều đặn của hàng móng là bằng chứng về tổ chức mặt bằng, đồng thời phản ánh quy mô đáng kể của kiến trúc trong khu vực cung đình.',
     'Hãy thử đếm các hàng dấu móng khi đọc sơ đồ khai quật của Khu A. Mỗi hàng là một gợi ý về nhịp của công trình gỗ. Việc xác lập vị trí tương đối của những điểm ấy giúp các nhà khảo cổ suy đoán mặt bằng kiến trúc. Dù không thể nhìn thấy mái và thân nhà như thời xưa, các dấu vết dưới nền vẫn tiết lộ quy mô của cả công trình. Mỗi kết quả phục dựng cần dựa trên các bằng chứng này và những tư liệu bổ sung.', ['REL-DOC-25']),
    (11, 'Hố B16', 'RT-FOUNDATION', [3], 'Thời Trần',
     'Hố B16 ở phía bắc Khu B chứa dấu tích chân tảng đá chạm hoa sen của một công trình thời Trần.',
     'Chân tảng gắn với hệ cột của công trình lớn. Tư liệu mô tả đường kính cột vào khoảng 52 cm, một thông số về cấu kiện được suy ra từ bằng chứng khảo cổ.',
     'Kỹ thuật đỡ cột kết hợp với trang trí hoa sen cung cấp dữ liệu về cấu trúc và thẩm mỹ kiến trúc. Việc xác định hình dáng phần trên của công trình vẫn phụ thuộc nghiên cứu chuyên môn.',
     'Hố B16 giúp chúng ta tìm hiểu cách các cấu kiện gỗ được nâng đỡ trên một mặt nền. Hãy chú ý chân tảng trang trí và cách chúng liên hệ với nhau. Hình hoa sen làm cho một bộ phận kỹ thuật của kiến trúc trở thành chi tiết nghệ thuật. Các dấu vết cho phép nghiên cứu quy mô cột và bố trí nền. Việc phục dựng toàn bộ công trình cần có thêm dữ liệu và được các nhà chuyên môn thẩm định.', ['REL-DOC-22','REL-DOC-25']),
    (12, 'Dấu tích thuyền gỗ cổ', 'RT-BURIED', [], None,
     'Một thuyền gỗ cổ từng được phát hiện tại khu khảo cổ và được bảo tồn tại chỗ dưới lớp phủ theo báo cáo năm 2023.',
     'Báo chí năm 2006 đưa tin phát hiện thuyền trong khu vực. Đoàn UNESCO/ICOMOS năm 2023 xác nhận thuyền đang được lưu giữ tại chỗ bằng cách phủ bảo vệ.',
     'Thuyền là một bằng chứng về sự hiện diện của đồ vật gỗ ở môi trường khảo cổ và đặt ra vấn đề bảo tồn vật liệu hữu cơ. Niên đại chính xác và tình trạng trưng bày hiện hành cần hồ sơ chuyên ngành.',
     'Đất không chỉ giữ lại gạch và đá. Một số điều kiện trong môi trường khảo cổ có thể bảo lưu cả gỗ. Thuyền gỗ được ghi nhận tại địa điểm này là một ví dụ. Báo cáo bảo tồn năm 2023 cho biết hiện vật được che phủ tại chỗ để tránh tổn hại. Vì vậy, khi tìm hiểu câu chuyện thuyền cổ, hãy lưu ý rằng việc trưng bày còn phụ thuộc công tác bảo quản lâu dài.', []),
    (13, 'Giếng nước thời Đại La', 'RT-WELL', [1], 'Thế kỷ VII–IX',
     'Giếng cổ thuộc tầng văn hóa trước khi Thăng Long trở thành kinh đô nhà Lý, cung cấp dữ liệu về kỹ thuật xây giếng thời Đại La.',
     'Trung tâm Bảo tồn giới thiệu một giếng Đại La ở 18 Hoàng Diệu có độ sâu 5,9 m. Thành giếng sử dụng gạch xám xếp khít theo các lớp. Tư liệu còn đề cập việc tiếp tục sử dụng các giếng cũ trong thời Lý.',
     'Giếng là bằng chứng về hạ tầng của khu cư trú trước thời Thăng Long. Kỹ thuật xây và việc kế thừa công trình qua thời gian giúp hiểu sự liên tục của địa điểm.',
     'Trước thời nhà Lý, vùng đất này đã có các công trình phục vụ sinh hoạt. Giếng Đại La là một dấu vết quan trọng. Hãy hình dung những hàng gạch được xếp rất sát để tạo thành thành giếng sâu dưới lòng đất. Việc phát hiện những giếng có niên đại khác nhau cũng nhắc ta rằng nhiều thế hệ cư dân đã cùng sử dụng và biến đổi không gian nơi đây.', []),
    (14, 'Hố D4–D6', 'RT-FOUNDATION', [2,3], 'Lý–Trần; các lớp chồng xếp',
     'Tổ hợp hố D4–D6 ghi nhận dấu tích một mặt bằng kiến trúc khoảng 450 m², gồm bảy gian, cùng các lớp di tích khác.',
     'Các hàng trụ sỏi tại hố D4–D6 là căn cứ nhận diện mặt bằng kiến trúc Lý–Trần. Tư liệu còn ghi nhận mảnh trang trí bằng vàng thời Lý và mảnh ngói có chữ thuộc các giai đoạn Trần, Lê.',
     'Những vật liệu kiến trúc và chữ khắc kết hợp với dấu vết nền móng giúp nghiên cứu không gian cung điện. Không thể suy ra chính xác một hiện vật đang trưng bày ngay tại hố từ nơi phát hiện của nó.',
     'Hãy tìm hiểu cách những dấu tích ở hố D4 đến D6 hỗ trợ nhau. Trước hết là dấu móng dưới đất, cho biết mặt bằng công trình. Sau đó là những vật liệu và đồ trang trí tìm thấy trong quá trình khai quật, cung cấp thêm thông tin về niên đại và đời sống hoàng cung. Sự kết hợp giữa hai loại tư liệu giúp các nhà khảo cổ giải thích lịch sử của một khu vực qua nhiều giai đoạn.', []),
    (15, 'Đường cống nước thời Lý', 'RT-HYDRAULIC', [2], 'Thế kỷ XI–XII (theo tư liệu ảnh)',
     'Dấu cống nước thời Lý được ghi nhận ở khu khảo cổ, phản ánh cách tổ chức thoát nước cho không gian kiến trúc cung đình.',
     'Các nguồn khảo cổ mô tả hệ thống thoát nước tại địa điểm. Tư liệu ảnh năm 2023 có giới thiệu đường cống thời Lý. Từng đoạn cống cần được lập hồ sơ vị trí trước khi đánh dấu trên bản đồ.',
     'Công trình thoát nước cho thấy người xây dựng đã quan tâm điều kiện nền đất và môi trường. Đây là một phần của kỹ thuật kiến trúc mà dấu vết dưới lòng đất còn lưu lại.',
     'Nhìn một đường cống cổ, ta có thể đặt câu hỏi về cách nước mưa được đưa ra khỏi các công trình lớn. Nền và sân gạch sẽ cần hạ tầng thoát nước để phục vụ sinh hoạt. Những đoạn cống được khai quật giúp các nhà khảo cổ tìm hiểu cách người xưa xử lý vấn đề ấy. Hãy ngắm bố cục và vật liệu còn lại nếu có cơ hội quan sát dấu tích này tại khu tham quan.', ['REL-DOC-25']),
    (16, 'Dấu tích hồ nước thời Trần', 'RT-HYDRAULIC', [3], 'Thế kỷ XIII–XIV (theo chú thích ảnh)',
     'Một dấu tích hồ nước được tư liệu ảnh năm 2023 nhận diện là thời Trần. Cần đối chiếu hồ sơ khảo cổ chi tiết.',
     'Tên và niên đại của dấu tích dựa trên chú thích trong bài ảnh. Chưa tìm được mặt bằng khai quật định vị hồ cũng như bản ghi chuyên ngành riêng.',
     'Dấu tích gợi mở việc nghiên cứu vai trò mặt nước trong không gian kinh đô. Cần thêm chứng cứ trước khi khẳng định kích thước, hình dạng hoặc công dụng cụ thể.',
     None, []),
    (17, 'Dòng sông cổ đào đầu thời Lê sơ', 'RT-HYDRAULIC', [4], 'Đầu thời Lê sơ (theo tư liệu ảnh)',
     'Dải nước giữa Khu A và B được tư liệu ảnh giới thiệu là dấu tích dòng sông cổ đầu thời Lê sơ.',
     'Các bài ảnh ghi nhận dải nước ngăn cách hai khu khảo cổ. Một vùng nước trên snapshot OSM xuất hiện ở vị trí tương ứng. Phạm vi chính xác và bằng chứng cho niên đại cần đối chiếu hồ sơ khai quật.',
     'Dòng nước cổ là một chủ đề nghiên cứu mối quan hệ giữa kiến trúc và cảnh quan kinh đô. Điểm đại diện OSM chỉ phục vụ nhận diện sơ đồ nháp.',
     'Giữa hai khu A và B, các tư liệu giới thiệu có nhắc đến dấu tích một dòng sông cổ. Chủ đề này cho thấy thiên nhiên và kiến trúc có liên hệ mật thiết với nhau. Khi xem sơ đồ, hãy lưu ý rằng các dấu tích thủy hệ thường thay đổi qua thời gian. Việc xác định phạm vi dòng nước trong quá khứ cần những hồ sơ khảo cổ và địa hình chi tiết hơn.', []),
    (18, 'Mô hình khung nhà gỗ 13 gian thời Lý', 'RT-DISPLAY', [2], 'Mô hình trưng bày hiện đại; kiến trúc được diễn giải thuộc thời Lý',
     'Bài ảnh năm 2023 ghi nhận mô hình trưng bày khung cột của kiến trúc nhiều gian, được dùng để diễn giải nền móng khảo cổ.',
     'Tư liệu ảnh mô tả mô hình khung nhà 13 gian tại phần trong khu trưng bày. Tình trạng trưng bày và các thông số mô hình cần kiểm tra lại.',
     'Mô hình diễn giải giúp người xem liên hệ mặt bằng khai quật với kiến trúc từng tồn tại. Cần gắn nhãn phục dựng khi sử dụng tư liệu về mô hình này.',
     None, []),
]

relics = []
markers = []
mapping = []
for item in relic_content:
    n, name, category, periods, dating, summary, desc, significance, transcript, extra = item
    poi = points[n-1]
    rid = relic_id(n)
    sids = list(dict.fromkeys(poi['source_ids'] + extra))
    anchor = poi['anchor']
    eligible = poi['confidence'] in ('VERIFIED', 'CORROBORATED') and n not in (2, 17)
    record = dict(id=rid, code=rid, name=name, name_en=poi['name_en'], slug=slug(name),
                  altNames=[poi['name_vi']] if poi['name_vi'] != name else [],
                  type=category, typeId=category, periods=[period_id(p) for p in periods],
                  periodIds=[period_id(p) for p in periods], datingText=dating, summary=summary,
                  locationText=poi['relative_location'].replace('UNKNOWN', 'chưa xác định'),
                  bodyHtml=f'<h2>Khám phá dấu tích</h2><p>{desc}</p>',
                  significanceHtml=f'<p>{significance}</p>', audioTranscript=transcript,
                  seoTitle=f'{name} | 18 Hoàng Diệu', seoDescription=summary, sortOrder=n,
                  cover=None, coverMediaId=None, gallery=[], audioMediaId=None, ogImageMediaId=None,
                  references=refs(sids), source_ids=sids, media_ids=[],
                  related_artifact_ids=[], related_article_ids=[],
                  language='vi', status='DRAFT', confidence=poi['confidence'], data_type='DERIVED',
                  publication_eligible=eligible, created_at=TODAY, updated_at=TODAY,
                  metadata=dict(poi_id=poi['id'], poi_reference_image_ids=poi['image_reference_ids'],
                                access_confidence='UNKNOWN', exact_visitor_anchor_verified=False,
                                location_confidence=anchor['position_confidence'] if anchor else 'UNKNOWN',
                                editorial_note='Cần cơ quan quản lý đối chiếu tình trạng mở cửa và vị trí khách đứng xem.',
                                rights='REUSABLE', rights_note='Nội dung diễn giải tự biên soạn; tư liệu gốc chỉ dùng dẫn nguồn.',
                                missing_fields={'cover': 'Chờ ảnh xác định đúng đối tượng và quyền sử dụng.',
                                                'audioMediaId': 'Chưa có file âm thanh.',
                                                'datingText': 'Chưa có niên đại đủ căn cứ.'} if dating is None else
                                               {'cover': 'Chờ ảnh xác định đúng đối tượng và quyền sử dụng.', 'audioMediaId': 'Chưa có file âm thanh.'}))
    relics.append(record)
    mid = f'MK-{n:04d}' if anchor else None
    spatial = dict(id=f'SP-{n:04d}', relic_id=rid, poi_id=poi['id'], marker_id=mid,
                   source_ids=sids, osm_feature_id=anchor['osm_feature_id'] if anchor else None,
                   east_m=anchor['east_m'] if anchor else None, north_m=anchor['north_m'] if anchor else None,
                   geographic={'longitude': anchor['longitude'], 'latitude': anchor['latitude']} if anchor else None,
                   x=None, y=None, z=None, mesh=None, camera=None, height_m=None,
                   mapping_3d_note='Chưa có mô hình GLB, cao độ đo và điểm nhìn được nghiệm thu. Tương lai Three.js x=east_m, z=-north_m sau xác minh.',
                   confidence=anchor['position_confidence'] if anchor else 'UNKNOWN',
                   location_note=poi['relative_location'],
                   status='CANDIDATE' if anchor else 'UNPLACED')
    mapping.append(spatial)
    if anchor:
        marker = dict(id=mid, relic_id=rid, name=name, label=name[:40], marker_type='ZONE' if category in ('RT-ZONE','RT-SITE') else 'POINT',
                      type='ZONE' if category in ('RT-ZONE','RT-SITE') else 'POINT', icon='map-pin', summary=summary,
                      east_m=anchor['east_m'], north_m=anchor['north_m'], longitude=anchor['longitude'], latitude=anchor['latitude'],
                      detail_path=f'/di-tich/{record["slug"]}', source_ids=['GEO-01'], confidence='ESTIMATED',
                      location_method=anchor['method'], osm_feature_id=anchor['osm_feature_id'], visible=False,
                      status='CANDIDATE', version=1, x=None, y=None, z=None, mesh=None, camera=None,
                      mapping_3d_note=spatial['mapping_3d_note'])
        markers.append(marker)


period_content = [
    (1, 'Đại La', 'Dai La period', 601, 900, 'Thế kỷ VII–IX theo cách phân kỳ tầng văn hóa của Trung tâm.',
     'Giai đoạn trước khi Thăng Long trở thành kinh đô nhà Lý. Tầng dưới cùng ghi nhận công trình nền, cột, cống và giếng cùng nhiều di vật.',
     'Đại La là địa điểm có hoạt động cư trú và xây dựng từ trước khi thành lập kinh đô Thăng Long.',
     'Vật liệu gạch và ngói, cùng các đồ gốm, phản ánh hoạt động chế tác và sử dụng vật dụng trong giai đoạn này.',
     'Di tích giếng, dấu cột gỗ và công trình tiêu thoát nước được phát hiện trong tầng đất sớm.', '#827464', ['DOC-01','DOC-16']),
    (2, 'Lý', 'Ly dynasty', 1009, 1225, 'Niên đại triều đại theo DOC-01; tầng khảo cổ thường ghi thế kỷ XI–XII.',
     'Thời Lý đánh dấu việc đặt kinh đô tại Thăng Long năm 1010. Dấu tích ở 18 Hoàng Diệu phản ánh quy mô kiến trúc cung đình.',
     'Nhà Lý chọn Thăng Long làm kinh đô. Khu khảo cổ cung cấp chứng cứ vật chất cho việc nghiên cứu kinh thành.',
     'Hoa văn sen, linh vật và trang trí trên ngói, cấu kiện phản ánh nghệ thuật thời kỳ này.',
     'Móng trụ sỏi, nền gạch và hệ thống thủy đạo nằm trong nhóm di tích Lý–Trần; một số nền kiến trúc được nhận diện riêng thời Lý.', '#A45C40', ['DOC-01','REL-DOC-22','REL-DOC-21']),
    (3, 'Trần', 'Tran dynasty', 1226, 1400, 'Niên đại theo DOC-01; không dùng năm triều đại để gán ngày tuyệt đối cho hiện vật.',
     'Thời Trần tiếp tục gắn với kinh đô Thăng Long. Các nền kiến trúc, giếng và chân tảng mang giá trị nghiên cứu khảo cổ.',
     'Dưới triều Trần, Thăng Long tiếp tục là trung tâm chính trị quan trọng của Đại Việt.',
     'Chân tảng hoa sen và vật liệu trang trí kiến trúc trong nhóm Lý–Trần phản ánh nghề thủ công và thẩm mỹ cung đình.',
     'Hố B16 và giếng có niên đại Trần là những điểm nghiên cứu riêng có chứng cứ từ nguồn giới thiệu.', '#56665B', ['DOC-01','REL-DOC-25','DOC-04']),
    (4, 'Lê sơ', 'Early Le dynasty', 1428, 1527, 'Niên đại theo DOC-01; nhiều di vật tầng Lê chỉ xác định thế kỷ XV–XVIII.',
     'Giai đoạn Lê sơ thuộc phần lịch sử được ghi nhận trong các lớp khảo cổ trên tầng Lý–Trần tại 18 Hoàng Diệu.',
     'Sau khi thành lập nhà Lê, Thăng Long tiếp tục giữ vai trò trung tâm quyền lực.',
     'Tư liệu tầng văn hóa Lê ghi nhận gốm sứ ngự dụng và đồ trang trí mang biểu tượng rồng, phượng.',
     'Tầng Lê chứa dấu móng, giếng và vật liệu gạch; cần niên đại riêng trước khi gán một cấu kiện cho Lê sơ.', '#BD924E', ['DOC-01','REL-DOC-23']),
    (5, 'Mạc', 'Mac dynasty', 1527, 1592, 'Niên đại theo DOC-01; nguồn khảo cổ thường gộp Lê sơ–Mạc–Lê Trung hưng.',
     'Thời Mạc nằm trong chuỗi giai đoạn thế kỷ XV–XVIII có dấu vết tại khu khảo cổ; phân loại riêng cần tài liệu cụ thể.',
     'Giai đoạn Mạc nối tiếp thời Lê sơ trong lịch sử kinh đô.',
     'Tài liệu tổng hợp xếp thời Mạc vào chuỗi văn hóa nhiều triều đại; không suy ra riêng hoa văn hay chất liệu cho hiện vật chưa định niên đại.',
     'Chưa có tài liệu chi tiết để tách mặt bằng kiến trúc cụ thể thời Mạc trong bộ dữ liệu này.', '#8D7352', ['DOC-01','REL-DOC-24']),
    (6, 'Lê Trung hưng', 'Restored Le dynasty', 1592, 1789, 'Khoảng năm theo DOC-01 xét lịch sử Thăng Long; không áp dụng chung mọi vùng.',
     'Giai đoạn Lê Trung hưng thuộc chuỗi tầng văn hóa muộn hơn của khu khảo cổ. Nhiều dấu vết được công bố theo nhóm thời Lê.',
     'Giai đoạn Lê Trung hưng gắn với những thay đổi của chính quyền và không gian kinh thành.',
     'Tầng văn hóa Lê có đồ gốm, vật liệu kiến trúc và đồ kim loại thuộc các giai đoạn khác nhau; chưa tách niên đại từng món trong mô tả tổng quát.',
     'Các chân tảng và móng tầng Lê có thể nằm cao hơn tầng Lý–Trần. Việc liên kết riêng với giai đoạn Lê Trung hưng cần hồ sơ chi tiết.', '#686E7F', ['DOC-01','REL-DOC-23','REL-DOC-24']),
    (7, 'Nguyễn', 'Nguyen dynasty', 1802, 1945, 'Mốc triều Nguyễn theo DOC-01; dấu vết khảo cổ ở một số vị trí có niên đại muộn.',
     'Thời Nguyễn được ghi nhận trong hồ sơ khảo cổ ở một số vị trí, phản ánh những biến đổi của thành Hà Nội.',
     'Kinh đô triều Nguyễn đặt tại Huế; khu Thăng Long chuyển đổi vai trò trong lịch sử Hà Nội.',
     'Bộ dữ liệu này chưa có hiện vật được định danh và định niên đại riêng thời Nguyễn từ 18 Hoàng Diệu.',
     'Nguồn của Trung tâm cho biết một số vết tích muộn còn chưa rõ. Chưa có mặt bằng riêng thời Nguyễn trong các POI hiện tại.', '#787E78', ['DOC-01','DOC-02']),
    (8, 'Hồ', 'Ho dynasty', 1400, 1407, 'Niên đại triều đại theo DOC-01; chưa gán di vật/kiến trúc riêng ở 18 Hoàng Diệu.',
     'Nhà Hồ thuộc chuỗi giai đoạn lịch sử được Trung tâm liệt kê trong kết quả khai quật 18 Hoàng Diệu.',
     'Nhà Hồ tồn tại ở đầu thế kỷ XV, giữa các thời Trần và Lê trong niên biểu dự án.',
     'Cần bổ sung tư liệu chuyên biệt để nhận diện các đặc điểm hiện vật thuộc thời Hồ tại địa điểm.',
     'Chưa có dấu tích kiến trúc cụ thể thời Hồ được định danh trong bộ POI hiện tại.', '#81785F', ['DOC-01']),
    (9, 'Đinh–Tiền Lê', 'Dinh and Early Le dynasties', 901, 1000, 'Mốc 901–1000 biểu diễn thế kỷ X trong phân kỳ khảo cổ, không phải năm trị vì chính xác của hai triều.',
     'Một số vị trí được nguồn giới thiệu liên hệ với dấu tích thời Đinh–Tiền Lê; phân kỳ tại địa điểm vẫn cần nghiên cứu thêm.',
     'Thời Đinh và Tiền Lê thuộc thế kỷ X, trước khi nhà Lý dời đô đến Thăng Long.',
     'Tư liệu tổng quan chỉ nêu sự có mặt của dấu vết ở một số vị trí; chưa xác định hiện vật đơn lẻ trong nhóm này.',
     'Chưa tách được mặt bằng kiến trúc riêng thời Đinh–Tiền Lê trong bộ di tích hiện có.', '#8F8067', ['DOC-01','DOC-02','REL-DOC-24']),
]

periods = []
for n, name, en, start, end, note, summary, context, cultural, architecture, color, sids in period_content:
    pid = period_id(n)
    periods.append(dict(id=pid, name=name, name_en=en, type='HISTORICAL_PERIOD', slug=slug(name),
                        start_year=start, end_year=end, startYear=start, endYear=end, source_note=note,
                        sourceNote=note, summary=summary, description=summary, historical_context=context,
                        cultural_features=cultural, architectural_features=architecture,
                        relic_ids=[r['id'] for r in relics if pid in r['periods']], artifact_ids=[],
                        cover=None, coverMediaId=None, media_ids=[], color=color, language='vi',
                        status='DRAFT', active=True, sortOrder=start, source_ids=sids, references=refs(sids),
                        confidence='CORROBORATED' if n != 9 else 'ESTIMATED',
                        data_type='DERIVED', publication_eligible=n != 9, created_at=TODAY,
                        updated_at=TODAY, metadata={'rights':'REUSABLE', 'dating_basis':note}))

site_sids = ['DOC-01','DOC-02','DOC-03','DOC-04','DOC-06','DOC-17','GEO-01','REL-DOC-21']
site = dict(id='SITE-0001', name='Khu di tích khảo cổ học 18 Hoàng Diệu',
            name_en='18 Hoang Dieu Archaeological Site', slug='18-hoang-dieu',
            address='18 phố Hoàng Diệu, phường Ba Đình, Hà Nội, Việt Nam',
            geography='Phía tây phố Hoàng Diệu, phía bên kia phần Thành cổ. Ranh GIS dùng cho sơ đồ chỉ là ranh đại diện OSM.',
            geographic={'longitude':105.8383921414358,'latitude':21.037662039327994,'confidence':'ESTIMATED',
                        'note':'Tâm ranh OSM chiếu UTM, không phải điểm vào tham quan.'},
            card_description='Dấu ấn kinh đô qua nhiều tầng văn hóa dưới lòng đất Hà Nội.',
            summary='Khám phá khu khảo cổ 18 Hoàng Diệu, nơi các dấu tích và di vật từ nhiều thời kỳ lịch sử được bảo lưu dưới những lớp đất nối tiếp.',
            introduction='Cuộc khai quật từ tháng 12/2002 khởi đầu quá trình nhận diện một quần thể kiến trúc và hiện vật đặc biệt ở 18 Hoàng Diệu. Các khu A, B, C và D ghi nhận nhiều giai đoạn xây dựng; những nền móng cột, chân tảng, dấu tích giếng, cống nước và đồ trang trí kiến trúc giúp nghiên cứu sự phát triển của kinh đô. Khu khảo cổ là thành phần của Khu trung tâm Hoàng thành Thăng Long, được UNESCO ghi danh di sản thế giới năm 2010. Các dấu tích dưới lòng đất là nguồn chứng cứ cho việc tìm hiểu di sản, với những phần đã và đang được bảo tồn. Phạm vi tiếp cận trong thực tế phụ thuộc điều kiện mở cửa do cơ quan quản lý xác nhận.',
            introduction_en='Large-scale excavations beginning in December 2002 exposed traces of buildings and artefacts at 18 Hoang Dieu. The four excavation zones, A to D, contain archaeological evidence of successive periods, including foundations, stone column bases, wells and drainage features. The archaeological site is part of the Central Sector of the Imperial Citadel of Thang Long, inscribed on the World Heritage List in 2010. Access to individual areas depends on current conservation and visitor arrangements.',
            historical_value='Chứng tích quá trình sử dụng và biến đổi địa điểm qua nhiều thời kỳ lịch sử.', cultural_value='Dữ liệu vật chất về đời sống và nghệ thuật cung đình.',
            architectural_value='Dấu nền, kết cấu kê cột và hệ thống công trình thủy cung cấp dữ liệu nghiên cứu không gian kiến trúc.',
            management='Trung tâm Bảo tồn Di sản Thăng Long – Hà Nội', official_website='https://hoangthanhthanglong.vn/',
            highlights=['Bốn phân khu khảo cổ A–D','Tầng văn hóa Đại La và các triều đại Việt Nam','Nền móng, chân tảng và nhiều loại vật liệu kiến trúc','Các dấu tích giếng và thủy hệ','Một bộ phận của di sản thế giới được ghi danh năm 2010'],
            key_relic_ids=[relic_id(n) for n in (3,4,5,6,10,13)], historic_period_ids=[p['id'] for p in periods],
            area_observations=[{'area_m2':45383.1,'meaning':'Diện tích bàn giao 19/05/2009','source_id':'DOC-06'},
                               {'area_m2':19000,'meaning':'Diện tích khai quật 12/2002–3/2004','source_id':'DOC-17'},
                               {'area_m2':44835.8,'meaning':'Diện tích tính theo polygon OSM, 18/12/2026','source_id':'GEO-01'}],
            cover=None, gallery=[], media_ids=[], source_ids=site_sids, references=refs(site_sids),
            data_type='DERIVED', confidence='CORROBORATED', status='DRAFT', publication_eligible=True,
            language='vi', created_at=TODAY, updated_at=TODAY, metadata={'rights':'REUSABLE'})

put('datasets/site-profile.json', site)
put('datasets/relics.json', relics)
put('datasets/historical-periods.json', periods)
put('datasets/map-markers.json', markers)
put('datasets/spatial-content-mapping.json', mapping)
put('sources/relic-sources.json', list(sources.values()))

write('site-overview.md', '# Khu di tích khảo cổ học 18 Hoàng Diệu\n\n'+site['summary']+'\n\n'
      +site['introduction']+'\n\n## Vị trí, diện tích và giới hạn thông tin\n\n'
      +'Khu khảo cổ thuộc quần thể di sản Hoàng thành Thăng Long, tại phía tây phố Hoàng Diệu. Hồ sơ bàn giao năm 2009 ghi diện tích 45.383,1 m²; đợt khai quật 12/2002–3/2004 là 19.000 m². Polygon OSM dùng cho sơ đồ có diện tích tính toán 44.835,8 m². Các số liệu có phạm vi khác nhau; ranh quản lý hiện hành cần xác nhận.\n\n'
      +'## Điểm nổi bật\n\n'+'\n'.join('- '+h for h in site['highlights'])+'\n\n'
      +'## English introduction\n\n'+site['introduction_en']+'\n\n## Nguồn\n\n'
      +'\n'.join(f'- [{sources[s]["title"]}]({sources[s]["url"]}) ({s})' for s in site_sids)+'\n')

# Bản nền SVG theo đúng hệ local XY, Bắc lưới hướng lên, không đặt marker trang trí.
spatial_data = load(PRIOR / 'datasets/spatial-objects.json')
objects = spatial_data['objects']
min_east, min_north, max_east, max_north = -162.72, -154.09, 128.47, 130.56
width, height = max_east-min_east, max_north-min_north


def xy(p):
    return f'{p[0]-min_east:.3f},{max_north-p[1]:.3f}'


def path(rings):
    return ' '.join('M '+' L '.join(xy(p) for p in ring)+' Z' for ring in rings)


def svg_shape(obj):
    geom, category = obj['local_geometry_xy_m'], obj['category']
    coordinates = geom['coordinates']
    tags = obj.get('tags', {})
    if geom['type'] == 'Polygon':
        fill, stroke = ('#EEE7D9','#85745D') if category == 'Terrain' else ('#D4C5A9','#938065')
        if category == 'Vegetation':
            fill, stroke = '#D2DEC3','#9BAB8E'
        if tags.get('natural') == 'water' or tags.get('water'):
            fill, stroke = '#B7D1D5','#82A9AD'
        if category == 'Roof Structures':
            fill, stroke = '#D8C09B','#8D7253'
        if category == 'Archaeological Remains':
            fill, stroke = '#C5A483','#8A6549'
        return f'<path d="{path(coordinates)}" fill="{fill}" stroke="{stroke}" stroke-width="0.55" fill-rule="evenodd" />'
    if geom['type'] == 'LineString':
        color = '#B19B7E' if category == 'Fences and Railings' else '#C2AB8B'
        return f'<polyline points="{" ".join(xy(p) for p in coordinates)}" stroke="{color}" stroke-width="0.75" fill="none" stroke-linecap="round" stroke-linejoin="round" />'
    if geom['type'] == 'Point' and category == 'Vegetation':
        x, y = xy(coordinates).split(',')
        return f'<circle cx="{x}" cy="{y}" r="1.5" fill="#A5BA8B" stroke="#82936E" stroke-width="0.2" />'
    return ''


priority = {'Terrain':0, 'Vegetation':1, 'Decorative Objects':2, 'Architecture':3, 'Roof Structures':4, 'Archaeological Remains':5, 'Walkways':6, 'Fences and Railings':7}
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1165" height="1139" viewBox="0 0 {width:.2f} {height:.2f}" preserveAspectRatio="none" role="img">',
       '<title>Sơ đồ mặt bằng 18 Hoàng Diệu</title><desc>© OpenStreetMap contributors, ODbL 1.0. Hình học đại diện, chưa đo khảo sát.</desc>',
       f'<rect width="{width:.2f}" height="{height:.2f}" fill="#F8F5EE"/>']
for obj in sorted(objects, key=lambda o:priority.get(o['category'],8)):
    shape = svg_shape(obj)
    if shape:
        svg.append(shape)
svg.append('</svg>')
write('processed/images/site/map-base.svg','\n'.join(svg)+'\n')
raw_dir = ROOT / 'raw/geospatial'
raw_dir.mkdir(exist_ok=True,parents=True)
for f in ('osm-boundary-full.json', 'osm-bbox.json'):
    shutil.copy2(PRIOR / 'raw/geospatial' / f, raw_dir / f)
shutil.copy2(PRIOR / 'datasets/spatial-objects.json', raw_dir / 'spatial-objects.json')
svg_path = ROOT / 'processed/images/site/map-base.svg'
map_config = dict(id='MAP-CONFIG-01', base_media_id='MAP-BASE-01', background_path='processed/images/site/map-base.svg',
                  min_east_m=min_east,min_north_m=min_north,max_east_m=max_east,max_north_m=max_north,
                  crs='EPSG:32648', origin={'easting_m':587113.5473902894,'northing_m':2326544.6181093706},
                  source_ids=['GEO-01'], attribution='© OpenStreetMap contributors', license='ODbL 1.0',
                  license_url='https://www.openstreetmap.org/copyright', width=1165,height=1139,
                  bytes=svg_path.stat().st_size,sha256=hashlib.sha256(svg_path.read_bytes()).hexdigest(),
                  note='Nền giản lược từ hình học OSM; sử dụng cho demo sơ đồ 2D, không xác nhận lối đi đang mở.',
                  source_data_paths=['raw/geospatial/osm-boundary-full.json','raw/geospatial/osm-bbox.json','raw/geospatial/spatial-objects.json'])
put('datasets/map-config.json',map_config)

rows = '\n'.join(f'| {r["id"]} | {r["name"]} | {m["east_m"] if m["east_m"] is not None else "—"} | {m["north_m"] if m["north_m"] is not None else "—"} | {m["status"]} |' for r,m in zip(relics,mapping))
write('reports/3d-content-integration.md',f'''# Liên kết nội dung và sơ đồ 2D (D5)

Kế thừa 18 POI từ Phase 01 với 18 ID `DT-0001` đến `DT-0018`. 8 điểm có tọa độ ứng viên OSM và 10 điểm chưa có anchor. Mọi marker ứng viên để `visible: false` cho tới khi xác nhận; nội dung di tích có thể độc lập được duyệt theo D4.

## Nền bản đồ

`processed/images/site/map-base.svg` được sinh từ `raw/geospatial/spatial-objects.json` mà Phase 01 đã chuẩn hóa. Có bản snapshot OSM gốc để tái tạo hình học (`raw/geospatial/`), ghi nhận © OpenStreetMap contributors, ODbL 1.0. Tải/công khai phải giữ dòng ghi nhận nguồn. Không sử dụng bản vẽ quy hoạch làm mặt bằng hiện trạng.

- Hệ UTM 48N EPSG:32648, gốc E0 = 587113.5473902894 m, N0 = 2326544.6181093706 m.
- Khung bao ảnh nền đã cộng lề 10 m: đông {min_east} đến {max_east} m, bắc {min_north} đến {max_north} m. Bắc lưới hướng lên.
- X ảnh = (east_m − min_east_m) / (max_east_m − min_east_m) × chiều rộng ảnh. Y ảnh = (max_north_m − north_m) / (max_north_m − min_north_m) × chiều cao ảnh.
- Dữ liệu nguồn GIS có độ tin cậy ESTIMATED; chưa phải ranh pháp lý hoặc điểm đứng xem đã đo.

## Mapping

| Mã | Di tích | east_m | north_m | Trạng thái |
|---|---|---:|---:|---|
{rows}

## Giai đoạn sau

Các trường x, y, z, mesh, camera, height_m trong mapping để null vì chưa có GLB và cao độ/điểm nhìn đã khảo sát. Sau khi nghiệm thu tọa độ, ánh xạ theo hệ Three.js: x = east_m, z = −north_m, y = cao độ tương đối theo datum chính thức. Không tính y từ DSM. Điểm chưa xác định vị trí chỉ hiển thị trong danh sách.

Nguồn tọa độ kế thừa từ `../heritage-18-hoang-dieu/deliverables/coordinate-system.md` (chỉ đọc) và [OpenStreetMap](https://www.openstreetmap.org/way/1559808651).
''')

assert len(relics) == 18 and len(periods) == 9 and len(markers) == 8 and len(mapping) == 18
assert all(20 <= len(r['summary']) <= 300 and len(r['locationText']) <= 200 for r in relics)
assert len({r['slug'] for r in relics}) == 18
assert all(min_east <= m['east_m'] <= max_east and min_north <= m['north_m'] <= max_north for m in markers)
assert all(r['source_ids'] and set(r['source_ids']) <= sources.keys() for r in relics)
put('sources/relic-progress.json', {
    'site_profile':{'target':1,'discovered':1,'collected':1,'verified':1,'publishable':1,'missing_images':1,'missing_sources':0,'status':'PARTIAL','next':'Bổ sung liên kết tài nguyên đúng quyền sử dụng.'},
    'relics':{'target':'10–20','discovered':18,'collected':18,'verified':sum(r['confidence'] in ('VERIFIED','CORROBORATED') for r in relics),
              'publishable':sum(r['publication_eligible'] for r in relics),'missing_images':18,'missing_sources':0,'status':'PARTIAL','next':'Đồng bộ ảnh/hiện vật/bài viết với nhóm liên quan; xác nhận các điểm ứng viên và tình trạng tiếp cận.'},
    'historical_periods':{'target':'theo dữ liệu xác minh','discovered':9,'collected':9,'verified':8,'publishable':8,
                          'missing_images':9,'missing_sources':0,'status':'PARTIAL','next':'Xác minh chi tiết lớp Đinh–Tiền Lê, các thời kỳ Hồ, Mạc, Nguyễn theo hồ sơ chuyên ngành.'},
    'map_markers':{'target':'8 ứng viên','discovered':8,'collected':8,'verified':0,'publishable':0,'missing_images':0,'missing_sources':0,'status':'PARTIAL','next':'Đo thực địa và đối chiếu cổng, điểm đứng xem; 10 POI chưa có marker.'},
    'source_count':len(sources), 'updated_at':TODAY})
write('sources/relic-log.md',f'''# Nhật ký nhóm di tích, thời kỳ và sơ đồ

Ngày {TODAY}, đọc AGENTS.md, D1–D7, mô hình dữ liệu, ADM-03/08, Web Du lịch và DTO hiện thực. Kế thừa catalog Phase 01, POI, thông số EPSG:32648 và phân tích dấu tích; đọc các nguồn bổ sung về tầng văn hóa và UNESCO. Tạo {len(relics)} di tích, {len(periods)} thời kỳ, một hồ sơ khu và {len(markers)} marker OSM; giữ toàn bộ marker ẩn do vị trí ứng viên, 10 điểm chỉ có nội dung/mapping. Sinh SVG với lề 10 m từ dữ liệu local XY, lưu snapshot OSM và dữ liệu dẫn xuất để tái lập. Kiểm tra độ dài mô tả, ID/slug, nguồn và khung tọa độ. Hình ảnh, hiện vật liên quan và bài viết cần tổng hợp từ nhóm phụ trách tương ứng. Không tải bản sao hình ảnh hay tài liệu tại các nguồn tham khảo không có quyền sao chép.\n''')

print(f'{len(relics)} di tích, {len(periods)} thời kỳ, {len(markers)} marker, {len(sources)} nguồn; SVG {map_config["bytes"]} bytes, SHA-256 {map_config["sha256"]}')
