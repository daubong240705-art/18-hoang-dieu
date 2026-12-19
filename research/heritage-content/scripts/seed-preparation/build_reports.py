"""Tổng hợp báo cáo bàn giao từ các bộ đã kiểm định, không gọi mạng hay DB."""
import collections
from common import *


LABELS = {'site':'Hồ sơ tổng quan', 'relics':'Di tích/POI', 'artifacts':'Hiện vật/nhóm', 'periods':'Thời kỳ', 'timeline':'Dòng thời gian',
          'articles':'Bài viết', 'media':'Tài nguyên (metadata)', 'visitor':'Thông tin tham quan', 'faq':'FAQ', 'map':'Marker 2D',
          'homepage':'Banner', 'narration':'Kịch bản audio', 'qr':'QR (cấu hình)', 'knowledge':'Tài liệu tri thức', 'ai_evaluation':'Test case AI',
          'sources':'Nguồn khảo sát', 'categories':'Danh mục', 'search':'Từ điển tìm kiếm', 'demo_admins':'Tài khoản demo', 'demo_roles':'Vai trò demo',
          'demo_feedbacks':'Phản hồi demo', 'demo_ai_sessions':'Phiên AI demo', 'demo_analytics':'Sự kiện analytics demo', 'demo_audit':'Nhật ký demo'}


def table(headers, rows_):
    def clean(value):
        return str(value if value is not None else '—').replace('|','/').replace('\n',' ')
    return '\n'.join(['| ' + ' | '.join(headers) + ' |', '|'+'|'.join(['---']*len(headers))+'|', *['| '+' | '.join(clean(v) for v in row)+' |' for row in rows_]])


def main():
    result = load('reports/validation-results.json')
    if result['status'] != 'PASS':
        raise SystemExit('Cần sửa lỗi validation trước khi bàn giao.')
    progress = load('collection-progress.json')
    data = {p.stem: load(p.relative_to(ROOT)) for p in (ROOT / 'datasets').glob('*.json')}
    public = load('deliverables/publishable-dataset.json')['datasets']
    demo = {p.stem: load(p.relative_to(ROOT)) for p in (ROOT / 'demo-only').glob('*.json')}
    sources = load('sources/sources.json')
    media = data['media-assets']
    ready = [r for r in media if r['status']=='READY' and rights(r)=='REUSABLE']
    photographs = [r for r in ready if r['id'] not in {'MED-0002','MAP-BASE-01'}]
    asset_bytes = sum(r['sizeBytes'] for r in ready)
    repository_bytes = sum(p.stat().st_size for folder in ['raw','processed'] for p in (ROOT/folder).rglob('*') if p.is_file())
    statuses = collections.Counter(rights(r) for r in media)
    scopes = collections.Counter(r['metadata']['record_scope'] for r in data['artifacts'])
    cover_counts = {name: sum(bool(r.get('cover')) for r in data[name]) for name in ['relics','artifacts','historical-periods','articles']}
    analytics = collections.Counter(r['event_type'] for r in demo['demo-analytics-events'])
    days = len({r['at'][:10] for r in demo['demo-analytics-events']})
    verified_source_count = sum(r['confidence'] in CONFIRMED for r in sources)
    progress['groups']['search']['publishable'] = len(public['search-dictionary'])
    progress['groups']['categories']['publishable'] = len(public['categories'])
    progress['groups']['categories']['verified'] = len(public['categories'])
    progress['groups']['categories']['next'] = 'Một danh mục thời kỳ còn ước lượng, chỉ dùng nháp.'
    progress['groups']['categories']['status'] = 'PARTIAL'
    progress['groups']['search']['next'] = 'Chỉ mục công khai lọc các đối tượng đủ điều kiện; 107 mục trong demo.'
    progress['groups']['search']['status'] = 'DONE'
    write('collection-progress.json', progress)
    coverage = table(['Nhóm dữ liệu','Target','Collected','Verified','Publishable','Missing / công việc còn lại'],
                     [(label_, progress['groups'][key]['target'], progress['groups'][key]['collected'], progress['groups'][key]['verified'],
                       progress['groups'][key]['publishable'], progress['groups'][key].get('next') or '—') for key,label_ in LABELS.items()])
    coverage += '\n\nVerified là có căn cứ theo hồ sơ nghiên cứu; đối với media, là có file đã kiểm tra. Publishable là đủ điều kiện để đưa vào tập ứng viên xuất bản, vẫn phải duyệt CMS. Dữ liệu vận hành giả lập có số verified/publishable bằng 0 theo quy ước phân loại. QR là bản định danh, audio là kịch bản.\n'
    write_text('reports/dataset-coverage.md', '# Độ bao phủ dataset\n\n'+coverage)

    licensing = '# Báo cáo quyền sử dụng tài nguyên\n\nTheo D2 và §20 của TASK.md, hồ sơ nghiên cứu giữ quyền, giấy phép và tác giả; trường nhập CMS là `sourceNote` và cờ `isIllustrative`.\n\n'
    licensing += table(['Phân loại','Số metadata','Tệp sử dụng'], [(s,statuses[s],sum(rights(r)==s for r in ready)) for s in sorted(RIGHTS)])
    licensing += '\n\n## Tài nguyên đủ điều kiện\n\n'+table(['Mã','Tên/tác giả','Giấy phép','File','Nguồn'], [(r['id'], f"{r['title']} / {r.get('author')}",r['license'],r['local_path'],r['source_page'] or r.get('sourceNote')) for r in ready])
    licensing += '\n\nGiữ ghi nhận tác giả, liên kết nguồn và giấy phép trên trang sử dụng; bản WebP/thumbnail giữ giấy phép tương ứng. Dữ liệu và hình nền OSM giữ dòng © OpenStreetMap contributors, ODbL 1.0. Ảnh vệ tinh giữ ghi nhận nguồn Copernicus.\n\n## Tài liệu/ảnh chưa được phép đưa vào công khai\n\n'
    licensing += table(['Mã','Tên','Quyền','Trạng thái','Nguồn'], [(r['id'],r['title'],rights(r),r['collection_status'],r['source_page']) for r in media if r not in ready])
    licensing += '\n\nTài liệu tham khảo từ UNESCO, cơ quan quản lý, bảo tàng và bài báo được trích dẫn/tóm lược tiếng Việt. Chưa tải nguyên văn báo cáo hay ảnh cần xin phép. Danh mục nguồn đầy đủ tại `sources/sources.json` và `source-verification.md` cùng thư mục.\n'
    write_text('sources/licensing-report.md', licensing)

    image_report = '# Độ bao phủ hình ảnh\n\n'+f'{len(media)} metadata, {len(ready)} tệp chính sẵn sàng gồm {len(photographs)} ảnh chụp lịch sử/ảnh hiện trường hoặc trưng bày, 1 ảnh vệ tinh và 1 nền sơ đồ. Các nguyên bản và thumbnail được lưu riêng.\n\n'
    image_report += table(['Nhóm','Có ảnh đại diện','Tổng số','Tỷ lệ'], [(n,c,len(data[n]),f'{c/len(data[n]):.1%}') for n,c in cover_counts.items()])
    image_report += '\n\nẢnh hiện trường chỉ liên kết POI tổng quan hoặc bài theo chủ đề khi chưa định danh được hố. Ảnh lá đề MED-0031 dùng banner hiện vật và bài trang trí mái; chưa xác định số kiểm kê để gắn riêng HV-0001 hay HV-0006. Ảnh giếng MED-0032 dùng bài về nước, chú thích khu khai quật Ba Đình 2003, chưa gán giếng cụ thể.\n\n'
    image_report += table(['ID thiếu ảnh','Tên','Nhóm'], [(r['id'],label(r),n) for n in cover_counts for r in data[n] if not r.get('cover')])
    image_report += '\n\nMED-0011 còn lỗi HTTP 429, nên giữ metadata. 27 mục cần xin phép, 12 mục chưa rõ quyền, 3 mục chỉ tham khảo. Không gán hình vào đối tượng khi chưa đối chiếu hoặc lấy ảnh từ địa điểm khác.\n'
    write_text('reports/image-coverage.md', image_report)

    missing = '# Dữ liệu còn thiếu\n\n'
    missing += '\n'.join(f'- **{label_}** — {progress["groups"][key]["next"]}' for key,label_ in LABELS.items() if progress['groups'][key].get('next'))
    missing += '\n\n## Thông tin tham quan cần xác nhận trực tiếp\n\n'+table(['ID','Mục','Lý do'], [(r['id'], r['name'], r['note']) for r in data['visitor-information'] if not r['verified']])
    missing += '\n\n## Nội dung/điểm giữ nháp\n\n'+table(['ID','Nội dung','Độ tin cậy'], [(r['id'],label(r),r['confidence']) for n in ['relics','historical-periods'] for r in data[n] if not r.get('publication_eligible')])
    missing += '\n\nĐối chiếu vị trí, cổng và khả năng tiếp cận với Trung tâm Bảo tồn. Chủ dự án cung cấp BASE_URL cho QR, audio ghi âm phù hợp quyền và cấu hình model AI. Các module chưa hiện thực cần adapter khi tích hợp.\n'
    write_text('reports/missing-data.md', missing)

    quality = '# Báo cáo chất lượng và kiểm định\n\n'+f'Kết quả **{result["status"]}**, {result["schemas"]} JSON Schema Draft 2020-12 và {sum(result["checks"].values()):,} lượt kiểm tra. Không phát hiện lỗi trong phạm vi validator.\n\n'
    quality += table(['Loại kiểm tra','Lượt kiểm tra'],[(k,v) for k,v in result['checks'].items()])
    quality += '\n\nKiểm tra chạy bằng `.venv/Scripts/python.exe -X utf8 scripts/dataset-validation/validate.py`. Kết quả máy đọc được tại `reports/validation-results.json`. Tính hợp lệ cấu trúc và tham chiếu đã kiểm cục bộ; chưa import vào database, chưa thực hiện kiểm thử API hoặc chatbot. Ảnh được kiểm tra file và quyền; độ tin cậy lịch sử dựa trên hồ sơ nguồn.\n'
    write_text('reports/data-quality-report.md',quality)
    relation_report = '# Báo cáo quan hệ dữ liệu\n\n'+f'{sum(len(r["artifact_ids"]) for r in data["relics"])} liên kết di tích–hiện vật theo nguồn, {len(data["media-relations"])} quan hệ media, {len(data["spatial-content-mapping"])} ánh xạ không gian. Các ID nguồn có {result["source_aliases"]} định danh chính/alias từ {len(sources)} nguồn duy nhất.\n\n'
    relation_report += 'Đã kiểm tra liên kết danh mục, thời kỳ, hiện vật, ảnh, bài viết, QR, script audio, FAQ, AI và thống kê demo. Các ánh xạ POI kế thừa Phase 01 là metadata truy vết. Bộ công khai lược bỏ liên kết tới bản ghi chưa đủ điều kiện. Mọi quan hệ mới ảnh–đối tượng được gắn theo chủ đề có căn cứ, không gán tiêu bản chưa xác định.\n'
    write_text('reports/relationship-report.md',relation_report)

    knowledge = data['knowledge-documents']
    kb = collections.Counter(r['source_type'] for r in knowledge)
    ai = collections.Counter(r['expected_behavior'] for r in data['ai-evaluation-dataset'])
    kb_report = '# Cơ sở tri thức chatbot (D6)\n\n'+f'{len(knowledge)} bản ghi và {result["rag_chunks"]} đoạn JSONL, gồm {kb["CMS"]} tài liệu gắn nội dung CMS và {kb["FILE"]} tài liệu biên soạn dạng Markdown; 4 bản tóm lược nguồn chuyên đề KB-REF. Không tải tài liệu gốc toàn văn vì chưa có căn cứ quyền tái sử dụng phù hợp.\n\n'
    kb_report += 'Cờ `use_for_chatbot` xác định tài liệu dùng cho AI. Cờ `requires_published_cms` yêu cầu đợi nội dung CMS PUBLISHED trước khi chỉ mục. Khi lưu trữ/ẩn nội dung thì rút khỏi chỉ mục. Tài liệu nguồn ghi ID nguồn và locator. Kiểm tra cục bộ đã đạt, chưa tạo embedding hoặc gọi model.\n\n'
    kb_report += table(['Hành vi kỳ vọng','Số test case'],ai.items())+'\n\nCác case gồm câu hỏi thiếu dữ liệu, ngoài phạm vi, giả định sai và theo ngữ cảnh. Chạy thử chatbot sau khi có model, giới hạn chi phí và cấu hình ingest.\n'
    write_text('reports/knowledge-base-report.md',kb_report)

    matrix = [
        ('Admin – Dashboard','demo-analytics-events, demo-ai-sessions',f'{len(demo["demo-analytics-events"])} sự kiện / {days} ngày, 24 hội thoại','PARTIAL','Thiếu audio_play vì không có audio; thống kê demo có is_mock'),
        ('Admin – Di tích','relics, categories, media-relations','18 POI, 14 đủ điều kiện, 1 ảnh đại diện','PARTIAL','Thiếu ảnh từng POI, 4 nháp'),
        ('Admin – Hiện vật','artifacts, categories','32 bản ghi, 32 đủ điều kiện nội dung, 0 ảnh đúng tiêu bản','PARTIAL','Ảnh, định danh, số đo còn thiếu; module chưa hiện thực'),
        ('Admin – Bài viết lịch sử','articles, timeline-events','12 bài và 20 sự kiện, 7 bài có ảnh','PARTIAL','Thiếu ảnh 5 bài và mốc'),
        ('Admin – Danh mục','categories, tags','45 danh mục thuộc 6 loại; 44 ứng viên xuất bản','READY','1 thời kỳ ước lượng, giữ nháp'),
        ('Admin – Thư viện tài nguyên','media-assets, media-relations',f'{len(ready)}/{len(media)} tệp chính, {len(data["media-relations"])} quan hệ','PARTIAL','43 chỉ metadata; còn thiếu quyền/ảnh'),
        ('Admin – Sơ đồ 2D','map-config, map-markers, spatial-content-mapping','1 PNG, 8 marker ẩn, 18 mapping','PARTIAL','0 marker đã xác minh, 10 POI chưa vị trí'),
        ('Admin – QR','qr-codes','50 cấu hình, 46 đích đủ điều kiện, 0 PNG','PARTIAL','BASE_URL và định dạng D3'),
        ('Admin – Tri thức/AI','knowledge-documents, rag-ingestion, ai-evaluation-dataset','111 tài liệu/chunk, 75 test case','PARTIAL','Chưa model/embedding, CMS cần PUBLISHED'),
        ('Admin – Nội dung website','homepage, banners, website-settings','4/4 banner, 6 di tích, 8 hiện vật, 6 bài nổi bật','PARTIAL','Tên chủ thể vận hành, liên hệ website demo, ALT/attribution cần hiển thị'),
        ('Admin – Phản hồi','demo-feedbacks','24 phản hồi, 3 trạng thái','READY','Dữ liệu giả lập'),
        ('Admin – Tài khoản/phân quyền','demo-admins, demo-roles','3 tài khoản, 2 vai trò','READY','Cấp mật khẩu từ biến môi trường khi tạo'),
        ('Admin – Nhật ký','demo-audit-logs','72 sự kiện','READY','Dữ liệu giả lập'),
        ('Admin – Cài đặt','website-settings','1 cấu hình, AI tắt, duyệt bật','PARTIAL','BASE_URL, tổ chức, model chưa xác định'),
        ('Public – Trang chủ/giới thiệu','site-profile, homepage, banners','1 hồ sơ, 4 banner','READY','Cần biên tập duyệt và kiểm tra trình bày'),
        ('Public – Di tích','relics, map-markers','14 bản ghi có thể duyệt, 1 có ảnh','PARTIAL','Thiếu gallery đích danh và tọa độ'),
        ('Public – Hiện vật','artifacts','32 bản ghi có căn cứ; 0 ảnh đúng tiêu bản','PARTIAL','Thiếu ảnh chính xác, thông số'),
        ('Public – Bản đồ','map-config, map-markers','1 nền, 0 marker công khai','PARTIAL','Chờ xác minh thực địa'),
        ('Public – QR','qr-codes','46 đích có căn cứ','PARTIAL','Chưa PNG hoặc backend QR'),
        ('Public – Bài viết/dòng thời gian','articles, timeline-events','12 bài, 20 mốc','PARTIAL','7/12 ảnh đại diện bài, 0/20 ảnh mốc'),
        ('Public – Thuyết minh','narration-scripts, audio-manifest','46 kịch bản, 0 audio','PARTIAL','Có văn bản, chưa phát file'),
        ('Public – Chatbot','knowledge-documents, ai-evaluation-dataset','111 tài liệu, 75 test case','PARTIAL','Chưa ingest, model hoặc chạy test thật'),
        ('Public – Tìm kiếm','search-dictionary, categories','107 mục demo, 102 công khai','READY','Bộ từ khóa có dấu/không dấu'),
        ('Public – Tham quan/FAQ','visitor-information, faqs','9/20 mục xác minh, 31/47 FAQ có thể công khai','PARTIAL','Cần xác nhận giờ/vé/lối vào riêng'),
        ('Public – Phản hồi','demo-feedbacks','24 phản hồi mẫu','READY','Dữ liệu demo cho quản trị'),
        ('Public – Lỗi/không khả dụng','qr-codes, trạng thái nội dung','4 QR trỏ bản nháp, 8 marker ẩn','READY','Kiểm thử UI khi module tương ứng sẵn sàng'),
        ('Public – Chính sách riêng tư','website-settings','Thông tin chủ thể vận hành chưa có','BLOCKED','Chủ dự án xác định đơn vị và chính sách trước xuất bản'),
        ('3D, panorama, tuyến tham quan, TTS hệ thống','spatial-content-mapping','Trường 3D null','NOT_APPLICABLE','D5 và phạm vi MVP'),
    ]
    write_text('reports/feature-data-matrix.md','# Ma trận dữ liệu theo chức năng\n\nĐánh giá khả năng trình diễn của dataset theo D1–D7, không đồng nghĩa với module code đã triển khai. Số đếm trên tổng là tỷ lệ bao phủ tương ứng; READY cho các nhóm vận hành là đủ dữ liệu giả lập.\n\n'+table(['Chức năng','Dataset','Độ bao phủ','Sẵn sàng','Còn thiếu / điều kiện'],matrix))

    overview = f'# Báo cáo nghiên cứu Phase 02\n\nNgày {DATE}. Đã khảo sát {len(sources)} nguồn, {verified_source_count} có căn cứ VERIFIED/CORROBORATED. Kế thừa nguồn và 18 POI Phase 01; đối chiếu hồ sơ UNESCO, Trung tâm Bảo tồn, bảo tàng và bài nghiên cứu. Tài nguyên Commons được đối chiếu giấy phép và tệp gốc; nguồn chi tiết theo từng bản ghi và danh mục `sources/`.\n\n'
    overview += f'Có 18 bản ghi di tích/POI (14 ứng viên xuất bản), 32 bản ghi hiện vật gồm {scopes["OBJECT"]} cá thể, {scopes["TYPE_GROUP"]} nhóm loại hình, {scopes["COLLECTION"]} sưu tập. Không đồng nhất nhóm với số tiêu bản kiểm kê. 9 thời kỳ, 20 mốc và 12 bài viết được biên soạn.\n\n'
    overview += 'Nguồn ưu tiên: [UNESCO hồ sơ 1328](https://whc.unesco.org/en/list/1328/), [Giới thiệu khu khảo cổ của Trung tâm](https://hoangthanhthanglong.vn/di-tich-khao-co-hoc-18-hoang-dieu/), [Trưng bày trực tuyến bảo vật lá đề](https://trungbayonline.hoangthanhthanglong.vn/BaoVatQuocGia/detailLaDeChimPhuong). Các thông tin chung của Hoàng thành về giờ/vé được ghi rõ phạm vi. Mốc, niên đại, tọa độ chưa xác định giữ nguyên tình trạng.\n\n'
    overview += f'Kho có {len(photographs)} ảnh chụp, một ảnh vệ tinh và nền 2D, tổng file chính sẵn sàng {asset_bytes:,} byte; toàn bộ file raw/processed {repository_bytes:,} byte. {len(media)-len(ready)} asset chỉ metadata. Dùng dữ liệu nguồn OSM theo giấy phép và không coi anchor ứng viên là vị trí khách đã đo.\n\n'+coverage
    write_text('reports/research-report.md',overview)

    final = '# Bàn giao nghiên cứu 18 Hoàng Diệu\n\n'
    final += f'**Hoàn tất đóng gói và kiểm định cục bộ, còn dữ liệu thực địa/quyền cần bổ sung.** {len(sources)} nguồn ({verified_source_count} xác minh), 18 POI, 32 hiện vật hoặc nhóm, 9 thời kỳ, 20 mốc, 12 bài, 47 FAQ. {len(photographs)} ảnh chụp + 1 ảnh vệ tinh + 1 sơ đồ 2D ({asset_bytes:,} byte tệp chính). 0 tài liệu khảo cổ gốc toàn văn đã tải; 111 file tri thức biên soạn, gồm 4 tóm lược nguồn chuyên đề.\n\n'
    final += f'46 kịch bản, 0 audio; 8 marker ứng viên và 10 POI chưa vị trí; 50 cấu hình QR (46 đích đủ điều kiện, 0 PNG); 111 tài liệu tri thức và {result["rag_chunks"]} chunk, 75 test case AI. Vận hành demo gồm 24 phản hồi, 24 hội thoại, {len(demo["demo-analytics-events"]):,} sự kiện/{days} ngày và 72 nhật ký. Có 11 phản hồi câu trả lời AI trong hội thoại giả lập.\n\n'
    final += f'Kiểm định **{result["status"]}** ({result["schemas"]} schema, {sum(result["checks"].values()):,} lượt kiểm tra, 0 lỗi). Dữ liệu source/content có tham chiếu hợp lệ, file tồn tại, checksum khớp, không trùng ID trong từng bảng. Các bản ghi xuất bản là ứng viên DRAFT.\n\n'
    final += coverage+'\n## Tệp sử dụng\n\n- `demo-dataset.json` gồm nội dung, bản ghi nháp, danh mục nguồn và dữ liệu vận hành demo.\n- `publishable-dataset.json` gồm ứng viên nội dung đủ điều kiện và 11 tài nguyên REUSABLE có file.\n- `asset-manifest.json`, `seed-manifest.json`, `seed-payloads.json`, `id-map.json` và `import-guide.md` dùng khi tạo importer.\n- Xem `../sources/licensing-report.md` để biết tài nguyên được phép và chỉ tham khảo; `../reports/missing-data.md` và `../reports/feature-data-matrix.md` để kiểm tra giới hạn và độ bao phủ theo chức năng.\n'
    write_text('deliverables/final-report.md',final)
    progress['groups']['validation'] = {'target':'32 schema, toàn bộ quan hệ và tệp', 'discovered':result['schemas'], 'collected':result['schemas'], 'verified':result['schemas'], 'publishable':0, 'missing_image':0, 'missing_source':0, 'status':'DONE', 'next':None, 'checks':result['checks'], 'errors':0}
    progress['phase'] = 'DELIVERED_PARTIAL'
    progress['audit']['next'] = None
    progress['next'] = 'Bộ bàn giao đã kiểm định PASS. Lượt sau chỉ bổ sung ảnh đúng tiêu bản/quyền và MED-0011, xác minh thực địa và tham quan, ghi âm, BASE_URL, model; cập nhật checkpoint từng nhóm trước khi chạy package_delivery.py, validate.py, build_reports.py.'
    progress['checkpoints'] = ['sources/relic-progress.json', 'sources/article-visit-progress.json', 'reports/validation-results.json']
    write('collection-progress.json',progress)
    log = ROOT / 'research-log.md'
    summary = f'\n- Bàn giao: {len(sources)} nguồn, 18 POI, 32 hiện vật/nhóm, {len(ready)} asset có file, 12 bài, 47 FAQ. Đã đóng gói hai dataset, seed/asset manifest, 32 schema; validation PASS ({sum(result["checks"].values()):,} lượt kiểm tra). Các việc còn thiếu được ghi tại collection-progress.json và reports/missing-data.md.\n'
    if summary not in log.read_text(encoding='utf-8-sig'):
        with log.open('a',encoding='utf-8') as stream:
            stream.write(summary)


if __name__ == '__main__':
    main()
