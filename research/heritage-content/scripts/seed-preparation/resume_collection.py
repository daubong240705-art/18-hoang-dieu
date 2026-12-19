"""Khôi phục checkpoint từ các nhóm đã ghi file và đồng bộ các tài nguyên đến sau."""
from common import *
from build_derived import unify_sources
from normalize_content import main as normalize
from package_delivery import candidate, ready_media


def main():
    # Hai ảnh cuối được thu thập sau lần tổng hợp nguồn trước.
    sources = unify_sources()
    source_index = {key for row in sources for key in [row['id'], *row['aliases']]}
    media = rows('media-assets')
    base = next(row for row in media if row['id'] == 'MAP-BASE-01')
    raster = 'processed/images/site/map-base.png'
    vector = 'processed/images/site/map-base.svg'
    if (ROOT / raster).is_file():
        # T-018 hiện nhận ảnh raster từ thư viện. Giữ SVG gốc để truy vết.
        base.update(filename='map-base.png', originalFilename='map-base.png',
                    local_path=raster, raw_path=vector, mimeType='image/png',
                    sizeBytes=(ROOT / raster).stat().st_size, sha256=checksum(raster),
                    original_sha256=checksum(vector))
        base['metadata']['notes'] = ('PNG chuyển từ SVG cùng kích thước và khung bao, không đổi hình học. '
                                     'SVG gốc giữ trong raw_path; © OpenStreetMap contributors, ODbL 1.0.')
        config = load('datasets/map-config.json')
        config.update(background_path=raster, bytes=base['sizeBytes'], sha256=base['sha256'])
        write('datasets/map-config.json', config)
    write('datasets/media-assets.json', media)
    normalize()

    # Các quan hệ banner bị ghi đè khi nhóm ảnh kết thúc muộn hơn nhóm trang chủ.
    relations = rows('media-relations')
    media_index = {r['id']: r for r in media}
    banners = rows('banners')
    for banner in banners:
        ident = banner.get('desktop_media_id')
        if ident and not any(r['entity_id'] == banner['id'] and r['role'] == 'BANNER' for r in relations):
            relations.append({'id': 'MR-' + banner['id'], 'media_id': ident, 'entity_id': banner['id'],
                              'entity_type': 'BANNER', 'role': 'BANNER', 'caption': banner['alt_text'], 'sort_order': 1})
    for relation in relations:
        asset = media_index[relation['media_id']]
        if relation['entity_id'] not in asset['entity_ids']:
            asset['entity_ids'].append(relation['entity_id'])
    write('datasets/media-relations.json', relations)
    write('datasets/media-assets.json', media)
    relics = rows('relics')
    for row in relics:
        row['related_artifact_ids'] = row['artifact_ids']
        row['related_article_ids'] = row['article_ids']
    write('datasets/relics.json', relics)

    groups = [
        ('site', 'site-profile', 1, True, 'Bổ sung ảnh tổng quan và kiểm tra bản dịch; hiện có ảnh đại diện và gallery.'),
        ('relics', 'relics', '10–20', True, 'Thiếu ảnh riêng cho từng điểm; 4 bản ghi nháp cần xác nhận thêm; đo thực địa.'),
        ('artifacts', 'artifacts', '30–50', True, 'Thiếu ảnh đúng tiêu bản có quyền sử dụng, kích thước và định danh kiểm kê ở nhiều bản ghi.'),
        ('periods', 'historical-periods', 'Theo chứng cứ', True, 'Đối chiếu lớp Đinh–Tiền Lê và bổ sung ảnh theo thời kỳ.'),
        ('timeline', 'timeline-events', '15–25', True, 'Bổ sung ảnh được cấp phép cho các mốc.'),
        ('articles', 'articles', '12–20', True, 'Bổ sung ảnh đúng chủ đề cho bài chưa có ảnh.'),
        ('visitor', 'visitor-information', 'Mục xác minh được', False, 'Cần xác nhận trực tiếp 11 mục: giờ, vé, lối vào, tiện ích, tiếp cận và quy định riêng.'),
        ('faq', 'faqs', '40–60', False, '16 FAQ giữ nháp vì thiếu căn cứ hiện hành hoặc thuộc thiết kế/demo.'),
    ]
    for group, dataset, target, expects_cover, next_step in groups:
        value = load(f'datasets/{dataset}.json')
        records = value if isinstance(value, list) else [value]
        checkpoint(group, len(records), sum(r.get('confidence') in CONFIRMED for r in records),
                   sum(candidate(r, dataset) for r in records), target, next_step,
                   sum(not (r.get('cover') or r.get('image')) for r in records) if expects_cover else 0,
                   sum(not source_ids(r) or any(i not in source_index for i in source_ids(r)) for r in records))

    ready = [r for r in media if ready_media(r)]
    pending = [r for r in media if not ready_media(r)]
    checkpoint('media', len(media), len(ready), len(ready), '15–30 tổng quan, 30–80 di tích, 60–150 hiện vật',
               f'Còn {len(pending)} mục metadata chưa có tệp; {sum(rights(r)=="REUSABLE" for r in pending)} ảnh có giấy phép cần tải/kiểm tra, các ảnh khác cần quyền hoặc xác minh. Ảnh Commons còn bị giới hạn tải 429.',
               len(media)-len(ready), sum(any(i not in source_index for i in source_ids(r)) for r in media))
    markers = rows('map-markers')
    checkpoint('map', len(markers), sum(r.get('confidence') in CONFIRMED for r in markers),
               sum(r.get('confidence') in CONFIRMED and r['visible'] for r in markers), '8 anchor đã có',
               '8 tọa độ ứng viên giữ ẩn, 10 POI chưa có marker. Cần xác nhận vị trí thực địa.')
    roles = rows('demo-roles', 'demo-only')
    checkpoint('demo_roles', len(roles), 0, 0, '2 vai trò', None)
    checkpoint('demo', sum(len(rows(n, 'demo-only')) for n in ['demo-admins','demo-roles','demo-feedbacks','demo-ai-sessions','demo-analytics-events','demo-audit-logs']),
               0, 0, '20–30 phản hồi, 20–30 chat, 30–90 ngày, 50–100 audit',
               'Đã có đủ nhóm dữ liệu vận hành; thiếu audio_play do chưa có tệp âm thanh.')
    progress = load('collection-progress.json')
    progress['phase'] = 'VALIDATION'
    progress['next'] = 'Đóng gói, kiểm định schema, quan hệ và tệp, lập báo cáo bàn giao.'
    progress['checkpoints'] = [p for p in progress['checkpoints'] if (ROOT / p).is_file()]
    write('collection-progress.json', progress)


if __name__ == '__main__':
    main()
