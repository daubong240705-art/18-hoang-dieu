"""Xử lý lại ảnh đã có quyền từ kho nghiên cứu trước; giữ nguyên ảnh gốc.

Không tải ảnh chưa rõ quyền. URL của các ứng viên trong catalog chỉ để đối chiếu.
"""
import csv
import hashlib
import json
import shutil
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
PREVIOUS = ROOT.parent / "heritage-18-hoang-dieu"
DATE = "2026-12-19"
assets = []
sources = []
relations = []


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, value):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def entry(id, title, page, author, license, license_url, rights, caption, *,
          direct=None, captured=None, entities=(), notes=None, width=None, height=None,
          previous_id=None, mime=None, owner=None):
    sid = "SRC-" + id
    sources.append(dict(id=sid, title=title, url=page, direct_url=direct, author=author,
                        publisher=owner, license=license, license_url=license_url, confidence="VERIFIED",
                        rights=rights, accessed=DATE, accessedAt=DATE, captured=captured,
                        kind="IMAGE", previous_source_id=previous_id, notes=notes))
    item = dict(id=id, kind="IMAGE", title=title, filename=None, originalFilename=None,
                url=direct, original_url=direct, source_page=page, author=author, owner=owner,
                license=license, license_url=license_url, accessedAt=DATE, capture_date=captured,
                description=caption, altText=caption, caption=caption,
                sourceNote=f"Ảnh: {author or owner or 'chưa rõ tác giả'}; {license or 'chưa xác định giấy phép'}; {page}",
                width=width, height=height, sizeBytes=None, mimeType=mime, sha256=None,
                original_sha256=None, entity_ids=list(entities), local_path=None, raw_path=None,
                rights=rights, isIllustrative=False, status="NOT_DOWNLOADED", collection_status="REFERENCE_LINK",
                publishable=False, source_ids=[sid], metadata={"notes":notes, "previous_source_id":previous_id},
                derivatives=[])
    assets.append(item)
    return item


def local_image(item, input_file, folder, output_name, *, convert=True):
    source_path = ROOT / "raw/images" / output_name
    source_path = source_path.with_suffix(input_file.suffix.lower())
    source_path.parent.mkdir(parents=True, exist_ok=True)
    if input_file.resolve() != source_path.resolve():
        shutil.copyfile(input_file, source_path)
    with Image.open(source_path) as check:
        check.verify()
    with Image.open(source_path) as source:
        source.load()
        width, height = source.size
        if convert:
            dest = ROOT / folder / (output_name + ".webp")
            dest.parent.mkdir(parents=True, exist_ok=True)
            image = source.copy().convert("RGB")
            image.thumbnail((1600, 1600), Image.Resampling.LANCZOS)
            image.save(dest, "WEBP", quality=88, method=6)
            thumb = ROOT / "processed/images/thumbnails" / (output_name + "-thumb.webp")
            thumb.parent.mkdir(parents=True, exist_ok=True)
            image.thumbnail((320, 320), Image.Resampling.LANCZOS)
            image.save(thumb, "WEBP", quality=85, method=6)
            item["derivatives"] = [
                dict(variant="web", local_path=dest.relative_to(ROOT).as_posix(), sha256=sha(dest),
                     sizeBytes=dest.stat().st_size),
                dict(variant="thumb", local_path=thumb.relative_to(ROOT).as_posix(), sha256=sha(thumb),
                     sizeBytes=thumb.stat().st_size)]
        else:
            dest = ROOT / folder / source_path.name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source_path, dest)
        with Image.open(dest) as result:
            mime = Image.MIME[result.format]
        item.update(filename=dest.name, originalFilename=input_file.name, width=width, height=height,
                    mimeType=mime, sizeBytes=dest.stat().st_size,
                    sha256=sha(dest), raw_path=source_path.relative_to(ROOT).as_posix(),
                    original_sha256=sha(source_path), local_path=dest.relative_to(ROOT).as_posix(),
                    status="READY", collection_status="DOWNLOADED_INHERITED", publishable=True)


with (PREVIOUS / "datasets/image-references.csv").open(encoding="utf-8-sig", newline="") as f:
    earlier = list(csv.DictReader(f))

first = earlier[0]
site = entry("MED-0001", "Bên trong mái che khu khảo cổ 18 Hoàng Diệu, 2018",
             first["url"], first["author"], first["license"], first["license_url"], "REUSABLE",
             "Dấu tích gạch và đất dưới hệ mái che tại khu khảo cổ, ảnh chụp tháng 12/2018; chưa xác định mái khu A hay B.",
             direct=first["direct_url"], captured=first["publication_or_capture_date"], entities=["SITE-0001","DT-0001"],
             notes="Đối chiếu ảnh gốc trực quan. Bản WebP thay định dạng, giảm dung lượng, giữ tỷ lệ, CC BY-SA 2.0. Ảnh lịch sử 2018.",
             previous_id="IMG-01", owner="Isabell Schulz / Flickr")
local_image(site, PREVIOUS / first["local_path"], "processed/images/site", "site-cover-2018")
site["sourceNote"] = "Ảnh: Isabell Schulz, Hoang Thanh Historical Site, Flickr, CC BY-SA 2.0; chụp 14/12/2018. Bản WebP thay định dạng, phân phối theo CC BY-SA 2.0."

sat = entry("MED-0002", "Ảnh vệ tinh Sentinel-2 ngày 28/11/2026", 
            "https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_48QWJ_20261128_0_L2A",
            "European Union / ESA", "Copernicus Sentinel open data",
            "https://registry.opendata.aws/sentinel-2-l2a-cogs/", "REUSABLE",
            "Cửa sổ ảnh màu thật quanh 18 Hoàng Diệu, độ phân giải 10 m/pixel; chỉ dùng đối chiếu không gian.",
            captured="2026-11-28", entities=["SITE-0001"], previous_id="GEO-03",
            notes="Tiếp nhận raster đã cắt ở nghiên cứu trước; không dùng làm ảnh hero vì độ phân giải rất thấp.")
local_image(sat, PREVIOUS / "processed/reference-images/sentinel-2-20261128-tci.png",
            "processed/images/site", "site-sentinel-2-20261128", convert=False)
sat["sourceNote"] = "Contains modified Copernicus Sentinel data 2026. Nguồn: European Union / ESA, Element84 Earth Search. Raster cửa sổ từ khảo sát 18/12/2026."
sat["isIllustrative"] = True

map_path = ROOT / "processed/images/site/map-base.svg"
base = entry("MAP-BASE-01", "Sơ đồ mặt bằng 2D OpenStreetMap", 
             "https://www.openstreetmap.org/way/1559808651", "OpenStreetMap contributors",
             "ODbL 1.0", "https://www.openstreetmap.org/copyright", "REUSABLE",
             "Sơ đồ mặt bằng dựng từ footprint và ranh đại diện OSM; không phải bản đồ địa chính.",
             captured="2026-12-18", entities=["SITE-0001"], width=1165, height=1139, mime="image/svg+xml",
             notes="Sơ đồ SVG do nhóm nghiên cứu vẽ lại theo hệ tọa độ cục bộ. Dùng thao tác tải ảnh nền bản đồ chuyên biệt, không nhập qua API upload ảnh thường. Dữ liệu nguồn OSM kèm ghi nhận.",
             previous_id="GEO-01", owner="OpenStreetMap contributors")
base.update(filename=map_path.name, originalFilename=map_path.name, sizeBytes=map_path.stat().st_size,
            sha256=sha(map_path), local_path=map_path.relative_to(ROOT).as_posix(),
            sourceNote="© OpenStreetMap contributors. ODbL 1.0. https://www.openstreetmap.org/copyright",
            source_ids=["GEO-01"], status="READY", collection_status="GENERATED_FROM_REUSABLE_DATA",
            publishable=True, isIllustrative=True)
sources.pop()  # GEO-01 đã được nhóm POI kế thừa.


def relate(media, entity, kind, role, caption):
    order = 1 + sum(r["entity_id"] == entity and r["role"] == role for r in relations)
    relations.append(dict(id=f"MR-{len(relations)+1:04}", media_id=media, entity_id=entity,
                          entity_type=kind, role=role, caption=caption, sort_order=order))


relate("MED-0001", "SITE-0001", "SITE", "COVER", site["caption"])
relate("MED-0001", "DT-0001", "RELIC", "COVER", site["caption"])

# Tham chiếu cũ, dùng siêu dữ liệu. Không sao chép ảnh có quyền hạn chế.
for row in earlier[1:]:
    if row["id"] == "AER-03":
        continue
    license = row["license"]
    rights = ("REUSABLE" if license.startswith("CC BY-SA") else
              "REFERENCE_ONLY" if "NC-ND" in license else
              "PERMISSION_REQUIRED" if "All rights reserved" in license else "UNKNOWN")
    e = entry(f"MED-{len(assets)+1:04}", row["title"], row["url"], row["author"],
              license, row["license_url"] or None, rights, row["site_area"] + ". " + row["intended_use"],
              direct=row["direct_url"] or None, captured=row["publication_or_capture_date"],
              previous_id=row["id"], notes=row["limitations"], owner=row["author"])
    e["collection_status"] = "DOWNLOAD_BLOCKED" if "BLOCKED" in row["status"] else "REFERENCE_LINK"
    if e["collection_status"] == "DOWNLOAD_BLOCKED":
        e["metadata"]["notes"] += " Máy chủ Wikimedia kiểm tra lại ngày 19/12/2026 vẫn trả 429 ở hai yêu cầu tệp; giữ metadata."
    if row["id"] in ("IMG-03", "IMG-04"):
        e["confidence"] = "UNKNOWN"

# Bốn ảnh có giấy phép mở đã được các nhà xuất bản độc lập công bố công khai,
# ghi rõ ghi công và link nguồn Commons. Bản tệp nhận được có giảm độ phân giải,
# được lưu nguyên byte ở raw; không phải bản gốc độ phân giải cao của tác giả.
explorer_page = "https://thehanoiexplorer.com/imperial-citadel-of-thang-long/"
daumoc_page = "https://daumoc.com/viet-nam/di-san-unesco/hoang-thanh-thang-long"
published_copies = [
    ("MED-0008", "hanoi-explorer-site1", explorer_page,
     "https://content.thehanoiexplorer.com/wp-content/uploads/imperial-citadel-of-thang-long-hoang-dieu-site.jpg",
     "Khung mái che cùng nền móng gạch và các ô chân cột, góc chụp năm 2018; chưa xác định chính xác khu A hay B."),
    ("MED-0010", "hanoi-explorer-site3", explorer_page,
     "https://content.thehanoiexplorer.com/wp-content/uploads/imperial-citadel-of-thang-long-hoang-dieu-footings.jpg",
     "Những ô móng cột, lớp đất và rãnh tại khu khảo cổ, dưới mái che năm 2018."),
]


def published_copy(e, file_stem, publisher_page, received_url, caption):
    src = next(s for s in sources if s["id"] == e["source_ids"][0])
    note = ("Ảnh tác giả được sao lại công khai bởi nguồn độc lập với ghi công/giấy phép tương ứng. "
            "Giữ nguyên tệp bản đăng lại; đã xem nội dung ảnh; WebP giữ tỷ lệ, thay định dạng và giảm dung lượng.")
    src.update(republication_url=publisher_page, direct_url=received_url, notes=note)
    e.update(caption=caption, altText=caption, description=caption, original_url=None,
             url=received_url, received_url=received_url, received_page=publisher_page,
             entity_ids=["SITE-0001","DT-0001"],
             sourceNote=f"Ảnh: {e['author']}, Wikimedia Commons, {e['license']}. Bản đăng lại: {publisher_page}. WebP thay định dạng, giữ giấy phép {e['license']}. Nguồn gốc: {e['source_page']}.",
             metadata={"notes":note, "received_version":"Bản đăng lại được cấp phép", "previous_source_id":src.get("previous_source_id")})
    local_image(e, ROOT / "raw/images" / (file_stem + ".jpg"), "processed/images/site", file_stem)
    e["collection_status"] = "DOWNLOADED_LICENSED_REPUBLICATION"
    relate(e["id"], "SITE-0001", "SITE", "GALLERY", caption)
    relate(e["id"], "DT-0001", "RELIC", "GALLERY", caption)


for id, stem, page, file, caption in published_copies:
    published_copy(next(e for e in assets if e["id"] == id), stem, page, file, caption)

# Các ứng viên ảnh Commons mới có mô tả trực tiếp liên quan 18 Hoàng Diệu.
commons = [
    ("The phoenix leaf of Thang Long Citadel, Hoang Dieu Archaeological Site, October 2020.jpg",
     "https://upload.wikimedia.org/wikipedia/commons/4/46/The_phoenix_leaf_of_Thang_Long_Citadel%2C_Hoang_Dieu_Archaeological_Site%2C_October_2020.jpg",
     "Damian Vo", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", 4000, 3000,
     "Ảnh lá đề phượng ở khu khảo cổ theo mô tả Commons. Chưa kiểm tra ảnh gốc để phân biệt tiêu bản A20 và lá đề lệch.", "DOWNLOAD_BLOCKED"),
    ("Gieng co hanoi.JPG", "https://upload.wikimedia.org/wikipedia/commons/d/d8/Gieng_co_hanoi.JPG",
     "Vanminhhanoi", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0", 1152, 864,
     "Giếng cổ trong đợt khai quật 2003 ở Ba Đình theo mô tả Commons; cần xác minh trước khi liên kết một giếng cụ thể.", "REFERENCE_LINK"),
]
for filename, url, author, lic, licurl, w, h, caption, status in commons:
    page = "https://commons.wikimedia.org/wiki/File:" + filename.replace(" ", "_")
    e = entry(f"MED-{len(assets)+1:04}", filename, page, author, lic, licurl, "REUSABLE", caption,
              direct=url, width=w, height=h, mime="image/jpeg", owner="Wikimedia Commons")
    e["collection_status"] = status
    e["metadata"]["notes"] = "Metadata giấy phép đã kiểm qua API Commons 19/12/2026; chưa nhận tệp, chưa gán ảnh cho hiện vật cụ thể."

# Các ảnh bài viết và ảnh hồ sơ do đơn vị quản lý/cơ quan nghiên cứu công bố,
# phục vụ đối chiếu nguồn; chưa có giấy phép tái sử dụng.
artifact_refs = [
    ("Ảnh bảo vật lá đề chim phượng A20", "SRC-HV-01", ["HV-0001"], None),
    ("Ảnh cặp bát sứ thấu quang – nguồn cơ quan quản lý", "SRC-HV-02", ["HV-0002","HV-0003"],
     "https://hoangthanhthanglong.vn/wp-content/uploads/2023/05/batsuthauquang01-768x513-1.jpg"),
    ("Ảnh bổ sung bát sứ thấu quang", "SRC-HV-02", ["HV-0002","HV-0003"],
     "https://hoangthanhthanglong.vn/wp-content/uploads/2023/05/batsuthauquang02-768x468-1.jpg"),
    ("Ảnh thứ ba cặp bát sứ thấu quang", "SRC-HV-02", ["HV-0002","HV-0003"],
     "https://hoangthanhthanglong.vn/wp-content/uploads/2023/05/batsuthauquang03-768x576-1.jpg"),
    ("Ảnh đầu rồng Trần, góc chính", "SRC-HV-03", ["HV-0004"],
     "https://hoangthanhthanglong.vn/wp-content/uploads/2026/11/daurong1.jpg"),
    ("Ảnh đầu rồng Trần, góc bổ sung 1", "SRC-HV-03", ["HV-0004"],
     "https://hoangthanhthanglong.vn/wp-content/uploads/2026/11/daurong2.jpg"),
    ("Ảnh đầu rồng Trần, góc bổ sung 2", "SRC-HV-03", ["HV-0004"],
     "https://hoangthanhthanglong.vn/wp-content/uploads/2026/11/daurong3.jpg"),
    ("Ảnh hồ sơ đao cẩn tam khí", "SRC-HV-04", ["HV-0005"], None),
    ("Ảnh hồ sơ lá đề lệch phượng", "SRC-HV-05", ["HV-0006"], None),
    ("Ảnh bộ bát đĩa hoa lam ngự dụng", "SRC-HV-06", ["HV-0007"], None),
    ("Ảnh bình ngự dụng và phần phục hồi", "SRC-HV-07", ["HV-0008"], None),
    ("Ảnh bộ sưu tập đầu phượng thời Lý", "SRC-HV-12", ["HV-0013"], None),
    ("Ảnh bộ sưu tập gốm Trường Lạc", "SRC-HV-12", ["HV-0014"], None),
    ("Ảnh viên gạch chữ Chăm (chú thích riêng trong bài)", "SRC-HV-10", ["HV-0015"], None),
    ("Ảnh vũ nữ trên mô hình tháp men trắng", "SRC-HV-10", ["HV-0016"], None),
    ("Ảnh hoa dây trên đá tại 18 Hoàng Diệu", "SRC-HV-10", ["HV-0017"], None),
    ("Ảnh lá đề lệch trang trí rồng", "SRC-HV-10", ["HV-0018"], None),
    ("Ảnh mặt hổ phù đất nung", "SRC-HV-10", ["HV-0019"], None),
    ("Ảnh gạch Tráng phong quân, hình 3", "SRC-HV-11", ["HV-0026"], None),
    ("Ảnh gạch Dương Vũ quân, hình 6", "SRC-HV-11", ["HV-0027"], None),
]
artifact_sources = json.loads((ROOT / "sources/artifact-content-sources.json").read_text(encoding="utf-8"))
by_source = {x["id"]:x for x in artifact_sources}
for title, sid, ids, direct in artifact_refs:
    s = by_source[sid]
    e = entry(f"MED-{len(assets)+1:04}", title, s["url"], None, None, None,
              "PERMISSION_REQUIRED", title + ". Ứng viên ảnh dùng nếu được cấp quyền.",
              direct=direct, entities=ids, notes="Chỉ lưu siêu dữ liệu và dẫn nguồn; không tải tệp, chưa xác định kích thước.", owner=s["publisher"])
    e["source_ids"].append(sid)

wall = entry(f"MED-{len(assets)+1:04}", "Cảnh tường gạch và chân tảng đá cạnh nhà Quốc hội",
             "https://commons.wikimedia.org/wiki/File:National_Assembly_Building_of_Vietnam_1.jpg",
             "Christophe95", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "REUSABLE",
             "Tường gạch và các chân tảng đá bày ngoài trời, nhà Quốc hội ở phía sau. Chưa xác định tầng niên đại của từng hiện vật.",
             owner="Wikimedia Commons")
published_copy(wall, "hanoi-explorer-wall", explorer_page,
               "https://content.thehanoiexplorer.com/wp-content/uploads/imperial-citadel-of-thang-long-hoang-dieu-national-assembly.jpg",
               wall["caption"])
panorama = entry(f"MED-{len(assets)+1:04}", "Toàn cảnh khu khảo cổ tháng 10/2010",
                 "https://commons.wikimedia.org/wiki/File:Thang_Long_Citadel_relic_panorama.jpg",
                 "Grenouille vert", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0", "REUSABLE",
                 "Toàn cảnh nền gạch và dấu tích khảo cổ dưới mái che năm 2010; ảnh tư liệu lịch sử.",
                 captured="2010-10-09", owner="Wikimedia Commons")
published_copy(panorama, "daumoc-panorama", daumoc_page,
               "https://daumoc.com/img/vn/thang-long-khu-khao-co-01-1280.jpg", panorama["caption"])

assert len({x["id"] for x in assets}) == len(assets)
assert len({x["sha256"] for x in assets if x["sha256"]}) == sum(bool(x["sha256"]) for x in assets)
write("datasets/media-assets.json", assets)
write("datasets/media-relations.json", relations)
write("sources/artifact-media-sources.json", artifact_sources + sources)
print(f"Media entries: {len(assets)}, actually local: {sum(bool(x['local_path']) for x in assets)}, usable relations: {len(relations)}")
