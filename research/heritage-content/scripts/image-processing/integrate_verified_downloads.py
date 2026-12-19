"""Đưa bốn ảnh Commons đã tải và đối chiếu bằng mắt ở lượt tiếp tục vào kho."""
import sys
from pathlib import Path
from PIL import Image, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'seed-preparation'))
from common import *


DOWNLOADS = {
    'MED-0007': ('covered-excavation-2011.jpg', 'https://upload.wikimedia.org/wikipedia/commons/6/6a/Hanoi_Citadel_Covered_Excavation.jpg',
                 'Mái che và lối đi trên cao bên các nền móng ở khu khảo cổ, ảnh năm 2011; chưa xác định hố cụ thể.',
                 '2011-02-07', [('SITE-0001','SITE','GALLERY'), ('DT-0001','RELIC','GALLERY'), ('ART-0011','ARTICLE','COVER')]),
    'MED-0009': ('hanoi-explorer-site2.jpg', 'https://upload.wikimedia.org/wikipedia/commons/1/19/Hoang_Thanh_Historical_Site_2.jpg',
                 'Các ô vuông lấp sỏi, nền gạch và hàng cột trắng trong khu mái che 18 Hoàng Diệu năm 2018; chưa định danh hố hay từng cấu kiện.',
                 '2018-08-04', [('SITE-0001','SITE','GALLERY'), ('DT-0001','RELIC','GALLERY'), ('ART-0004','ARTICLE','COVER')]),
    'MED-0031': ('phoenix-leaf-2020.jpg', 'https://upload.wikimedia.org/wikipedia/commons/4/46/The_phoenix_leaf_of_Thang_Long_Citadel%2C_Hoang_Dieu_Archaeological_Site%2C_October_2020.jpg',
                 'Tủ trưng bày lá đề và các cấu kiện trang trí kiến trúc tại khu khảo cổ, ảnh tháng 10/2020 theo hồ sơ Commons; chưa đối chiếu mã kiểm kê từng tiêu bản.',
                 '2020-10-14', [('SITE-0001','SITE','GALLERY'), ('ART-0006','ARTICLE','COVER'), ('BN-0003','BANNER','BANNER')]),
    'MED-0032': ('gieng-co-hanoi.jpg', 'https://upload.wikimedia.org/wikipedia/commons/d/d8/Gieng_co_hanoi.JPG',
                 'Giếng và dấu tích gạch trong đợt khai quật ở Ba Đình năm 2003 theo mô tả ảnh; chưa xác định hố khai quật hoặc niên đại của giếng.',
                 None, [('ART-0005','ARTICLE','COVER')]),
}


def main():
    media = rows('media-assets')
    relations = rows('media-relations')
    for asset in media:
        if asset['id'] not in DOWNLOADS:
            continue
        raw_name, url, caption, captured, links = DOWNLOADS[asset['id']]
        raw = Path('raw/images') / raw_name
        stem = raw.stem
        web = Path('processed/images/site') / (stem + '.webp')
        thumb = Path('processed/images/thumbnails') / (stem + '-thumb.webp')
        with Image.open(ROOT / raw) as original:
            # Một số ảnh Commons có nhiều frame; ảnh đầu là góc chụp đã kiểm tra.
            photo = ImageOps.exif_transpose(original).convert('RGB')
            photo.thumbnail((1600, 1600), Image.Resampling.LANCZOS)
            photo.save(ROOT / web, 'WEBP', quality=85, method=6)
            width, height = photo.size
            photo.thumbnail((320, 320), Image.Resampling.LANCZOS)
            photo.save(ROOT / thumb, 'WEBP', quality=83, method=6)
        paths = [web.as_posix(), thumb.as_posix()]
        asset.update(filename=web.name, originalFilename=raw.name, url=url, original_url=url,
                     description=caption, altText=caption, caption=caption, capture_date=captured,
                     local_path=paths[0], raw_path=raw.as_posix(), width=width, height=height,
                     sizeBytes=(ROOT / web).stat().st_size, mimeType='image/webp', sha256=checksum(web), original_sha256=checksum(raw),
                     status='READY', collection_status='DOWNLOADED_VERIFIED', publishable=True,
                     sourceNote=f"Ảnh: {asset['author']}, Wikimedia Commons, {asset['license']} ({asset['license_url']}); {asset['source_page']}. Chuyển WebP, giảm kích thước; cùng giấy phép.",
                     entity_ids=[entity for entity, _, _ in links],
                     derivatives=[{'variant': variant, 'local_path': path, 'sha256': checksum(path), 'sizeBytes': (ROOT / path).stat().st_size}
                                  for variant, path in zip(['web', 'thumb'], paths)])
        asset['metadata']['notes'] = 'Đã tải file gốc từ Commons, kiểm tra pixel và đối chiếu mô tả/giấy phép ngày 19/12/2026. ' + caption
        for entity, category, role in links:
            ident = f'MR-{asset["id"]}-{entity}'
            if any(r['id'] == ident for r in relations):
                continue
            sort_order = max((r['sort_order'] for r in relations if r['entity_id']==entity and r['role']==role), default=0)+1
            relations.append({'id': ident, 'media_id': asset['id'], 'entity_id': entity, 'entity_type': category,
                              'role': role, 'caption': caption, 'sort_order': sort_order})
    pending = next(r for r in media if r['id']=='MED-0011')
    pending['original_url'] = 'https://upload.wikimedia.org/wikipedia/commons/b/b2/Hoang_Thanh_Historical_Site_4.jpg'
    pending['metadata']['notes'] += ' Lượt tiếp tục xác nhận lại metadata, tải file vẫn nhận HTTP 429; dừng yêu cầu tải.'
    write('datasets/media-assets.json', media)
    write('datasets/media-relations.json', relations)
    catalog = load('sources/artifact-media-sources.json')
    updated_assets = {r['source_ids'][0]: r for r in media if r['id'] in DOWNLOADS or r['id']=='MED-0011'}
    for source in catalog:
        if source['id'] in updated_assets:
            asset = updated_assets[source['id']]
            source.update(direct_url=asset['original_url'], local_path=asset['raw_path'], notes=asset['metadata']['notes'], captured=asset['capture_date'])
    write('sources/artifact-media-sources.json', catalog)
    banners = rows('banners')
    photo = next(r for r in media if r['id']=='MED-0031')
    for banner in banners:
        if banner['id']=='BN-0003':
            banner.update(desktop_media_id=photo['id'], enabled=True, missing_reason=None, alt_text=photo['altText'])
        if banner['id']=='BN-0002':
            banner['description'] = 'Khám phá sơ đồ mặt bằng khu khảo cổ. Vị trí từng điểm đang chờ xác nhận.'
    write('datasets/banners.json', banners)
    checkpoint('media', len(media), sum(r['status']=='READY' for r in media), sum(r['status']=='READY' and rights(r)=='REUSABLE' for r in media),
               '15–30 tổng quan, 30–80 di tích, 60–150 hiện vật', 'Còn 43 mục metadata chưa có tệp; MED-0011 vẫn HTTP 429. Cần xin phép hoặc xác minh ảnh còn lại và ảnh đúng tiêu bản.',
               sum(r['status']!='READY' for r in media))
    checkpoint('homepage', len(banners), len(banners), sum(r['enabled'] for r in banners), '3–5 banner', None,
               sum(not r['enabled'] for r in banners))
    log = ROOT / 'research-log.md'
    with log.open('a', encoding='utf-8') as stream:
        stream.write('\n- Lượt tiếp tục tải và xem được 4 ảnh Commons (MED-0007, MED-0009, MED-0031, MED-0032), giữ file gốc và sinh WebP/thumbnail. MED-0011 trả HTTP 429; dừng tải. Ảnh lá đề dùng trang chủ/bài viết, ảnh giếng dùng bài viết chủ đề nước; chưa gán mã tiêu bản hay giếng cụ thể.\n')


if __name__ == '__main__':
    main()
