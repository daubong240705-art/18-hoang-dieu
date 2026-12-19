"""Tạo hai bộ bàn giao, UUID, manifest và payload tương thích trường đã hiện thực."""
import copy
from common import *

CONTENT_DATASETS = ["site-profile", "relics", "artifacts", "historical-periods", "timeline-events", "articles", "visitor-information", "faqs"]
DEMO_DATASETS = ["demo-admins", "demo-roles", "demo-feedbacks", "demo-analytics-events", "demo-audit-logs", "demo-ai-sessions"]


def ready_media(row):
    return rights(row) == "REUSABLE" and row.get("status") == "READY" and row.get("local_path") and (ROOT / row["local_path"]).is_file()


def candidate(row, dataset):
    if not eligible(row):
        return False
    if dataset in {"relics", "artifacts"}:
        # BR-03-3/BR-04-2: thời kỳ, loại, ảnh là cảnh báo; không suy đoán khi chưa biết.
        return bool(row.get("name") and row.get("slug") and row.get("bodyHtml") and 20 <= len(row.get("summary") or "") <= 300)
    if dataset == "visitor-information":
        return row.get("verified") is True and row.get("value") is not None
    return True


def as_records(value):
    return value if isinstance(value, list) else [value]


def prune_fields(row, allowed):
    list_keys = {"relic_ids", "artifact_ids", "article_ids", "related_relic_ids", "related_artifact_ids", "period_ids", "periods", "periodIds", "historic_period_ids", "key_relic_ids", "media_ids",
                 "featured_relic_ids", "featured_artifact_ids", "featured_article_ids", "knowledge_document_ids", "entity_ids", "banner_ids", "materialIds", "materials", "topics", "tags"}
    scalar_keys = {"cover", "coverMediaId", "audioMediaId", "ogImageMediaId", "desktop_media_id", "mobile_media_id", "hero_media_id", "typeId", "image"}
    for key in list_keys & row.keys():
        if isinstance(row[key], list):
            row[key] = [v for v in row[key] if v in allowed]
    for key in scalar_keys & row.keys():
        if isinstance(row[key], str) and row[key] not in allowed:
            row[key] = None
    if "gallery" in row:
        row["gallery"] = [v for v in row["gallery"] if v.get("mediaId") in allowed]
    if "images" in row and isinstance(row["images"], list):
        row["images"] = [v for v in row["images"] if isinstance(v, str) and v in allowed or isinstance(v, dict) and v.get("mediaId") in allowed]


def build_publication(data, sources):
    public = {}
    for name in CONTENT_DATASETS:
        value = data[name]
        filtered = [copy.deepcopy(r) for r in as_records(value) if candidate(r, name)]
        for row in filtered:
            row["seed_target_status"] = "PUBLISHED" if name in {"site-profile", "relics", "artifacts", "articles", "visitor-information"} else row.get("status", "DRAFT")
        public[name] = filtered if isinstance(value, list) else (filtered[0] if filtered else {})
    public_period_ids = {r["id"] for r in public["historical-periods"]}
    public["categories"] = [copy.deepcopy(r) for r in data["categories"] if r["type"] != "HISTORICAL_PERIOD" or r["id"] in public_period_ids]
    public["tags"] = [r for r in public["categories"] if r["type"] == "TAG"]
    public["media-assets"] = [copy.deepcopy(r) for r in data["media-assets"] if ready_media(r)]
    public["map-config"] = copy.deepcopy(data["map-config"])
    if public["map-config"].get("base_media_id") not in {r["id"] for r in public["media-assets"]}:
        public["map-config"] = {}
    public["map-markers"] = [copy.deepcopy(r) for r in data["map-markers"] if r.get("confidence") in CONFIRMED and r.get("visible") is True]
    public["spatial-content-mapping"] = [copy.deepcopy(r) for r in data["spatial-content-mapping"] if r.get("marker_id") in {m["id"] for m in public["map-markers"]}]
    public["banners"] = [copy.deepcopy(r) for r in data["banners"] if r.get("enabled") and r.get("desktop_media_id") in {m["id"] for m in public["media-assets"]}]
    public["homepage"] = copy.deepcopy(data["homepage"])
    public["website-settings"] = copy.deepcopy(data["website-settings"])
    allowed = {r["id"] for value in public.values() for r in as_records(value) if r.get("id")}
    public["qr-codes"] = [copy.deepcopy(r) for r in data["qr-codes"] if r["target_id"] in allowed]
    public["narration-scripts"] = [copy.deepcopy(r) for r in data["narration-scripts"] if r["target_id"] in allowed]
    public["audio-manifest"] = []  # Chưa có audio thực.
    public["knowledge-documents"] = [copy.deepcopy(r) for r in data["knowledge-documents"] if r["use_for_chatbot"] and rights(r)=="REUSABLE" and r.get("entity_ids") and r["entity_ids"][0] in allowed]
    allowed.update(r["id"] for r in public["knowledge-documents"])
    public["search-dictionary"] = [copy.deepcopy(r) for r in data["search-dictionary"] if r["entity_id"] in allowed]
    public["media-relations"] = [copy.deepcopy(r) for r in data["media-relations"] if r["media_id"] in allowed and r["entity_id"] in allowed]
    for name, value in public.items():
        for row in as_records(value):
            prune_fields(row, allowed)
    # Chỉ kèm catalog trích dẫn, không đóng gói toàn văn hoặc file của nguồn tham khảo.
    cited_ids = {ident for value in public.values() for row in as_records(value) for ident in source_ids(row)}
    citations = [{k: row.get(k) for k in ("id", "aliases", "title", "url", "publisher", "confidence")} for row in sources
                 if cited_ids.intersection([row["id"], *row.get("aliases", [])])]
    links = [{"relic_id": r["id"], "artifact_id": aid} for r in public["relics"] for aid in r["artifact_ids"]]
    return {"format_version": "1.0", "date": DATE, "scope": "18 Hoàng Diệu", "mode": "PUBLICATION_CANDIDATES",
            "note": "Dữ liệu đủ điều kiện nội dung/quyền theo hồ sơ nghiên cứu. Trạng thái DRAFT giữ để CMS duyệt. seed_target_status là trạng thái dự kiến sau duyệt. Nguồn là trích dẫn, không đính kèm tài nguyên ngoài quyền.",
            "datasets": public, "relic_artifacts": links, "source_references": citations}


def prepare_seed(data, public, demo):
    id_map = {row["id"]: stable_id(row["id"]) for value in [*data.values(), *demo.values()] for row in as_records(value) if row.get("id")}
    # Categories/tags share IDs by design. UUID remains stable on repeated generation.
    category_payloads = []
    for row in data["categories"]:
        payload = {"type": row["type"], "name": row["name"], "slug": row["slug"], "description": row.get("description"), "active": row["active"]}
        if row["type"] == "HISTORICAL_PERIOD":
            payload.update(startYear=row["start_year"], endYear=row["end_year"], sourceNote=row["source_note"])
        category_payloads.append({"id": id_map[row["id"]], "research_id": row["id"], "sort_order": row["sort_order"], "payload": payload})
    relic_payloads = []
    public_ids = {r["id"] for r in public["datasets"]["relics"]}
    keys = ["name", "slug", "altNames", "datingText", "summary", "locationText", "bodyHtml", "significanceHtml", "audioTranscript", "seoTitle", "seoDescription", "sortOrder", "references"]
    for row in data["relics"]:
        payload = {key: row.get(key) for key in keys}
        payload.update(typeId=id_map.get(row.get("typeId")), periodIds=[id_map[r] for r in row["periodIds"]], coverMediaId=id_map.get(row.get("coverMediaId")),
                       audioMediaId=None, ogImageMediaId=id_map.get(row.get("ogImageMediaId")), gallery=[{"mediaId": id_map[r["mediaId"]], "caption": r["caption"]} for r in row["gallery"]])
        relic_payloads.append({"id": id_map[row["id"]], "research_id": row["id"], "code": row["code"], "version": 1, "status": "DRAFT", "seed_target_status": "PUBLISHED" if row["id"] in public_ids else "DRAFT", "payload": payload})
    write("deliverables/id-map.json", id_map)
    config = data["map-config"]
    map_payload = {"baseMediaId": id_map[config["base_media_id"]], "minEastM": config["min_east_m"], "minNorthM": config["min_north_m"],
                   "maxEastM": config["max_east_m"], "maxNorthM": config["max_north_m"], "attribution": config["attribution"]}
    marker_payloads = [{"id": id_map[r["id"]], "research_id": r["id"], "payload": {"relicId": id_map[r["relic_id"]],
                        "eastM": round(r["east_m"], 2), "northM": round(r["north_m"], 2), "label": r["label"],
                        "kind": r["type"], "visible": False}} for r in data["map-markers"]]
    write("deliverables/seed-payloads.json", {"namespace": str(NAMESPACE), "categories": category_payloads, "relics": relic_payloads,
           "map_config": map_payload, "map_markers": marker_payloads,
           "note": "Payload create/PATCH khớp DTO T-014, T-015, T-018. ID/code là dữ liệu của importer DB, không gửi vào POST API create. Media UUID chỉ hợp lệ sau upload/ánh xạ ID. Marker ứng viên luôn ẩn và làm tròn 2 chữ số theo DTO; bản nghiên cứu giữ độ chính xác gốc. Các module chưa có schema hiện thực dùng dataset trung lập."})
    manifest = {"version": "1.0", "date": DATE, "uuid_namespace": str(NAMESPACE), "id_map": "deliverables/id-map.json", "seed_payloads": "deliverables/seed-payloads.json",
                "demo_dataset": "deliverables/demo-dataset.json", "publishable_dataset": "deliverables/publishable-dataset.json", "admin_password_env": ["DEMO_ADMIN_PASSWORD", "DEMO_EDITOR_PASSWORD"],
                "sequence_rules": {"relic_code_seq": max(int(r["code"].split("-")[1]) for r in data["relics"]), "artifact_max_code": max(int(r["code"].split("-")[1]) for r in data["artifacts"])},
                "groups": [{"step": i+1, "datasets": names, "mode": "UPSERT_BY_STABLE_UUID_OR_BUSINESS_CODE"} for i, names in enumerate([
                    ["categories", "historical-periods", "tags"], ["media-assets"], ["relics"], ["artifacts"], ["relic_artifacts"], ["articles", "timeline-events", "media-relations"],
                    ["map-config", "map-markers", "spatial-content-mapping"], ["qr-codes"], ["homepage", "banners", "website-settings", "visitor-information"], ["knowledge-documents", "faqs", "narration-scripts"], DEMO_DATASETS])],
                "counts": {n: len(as_records(v)) for n, v in {**data, **demo}.items()}}
    write("deliverables/seed-manifest.json", manifest)


def main():
    data = {p.stem: json.loads(p.read_text(encoding="utf-8-sig")) for p in sorted((ROOT / "datasets").glob("*.json"))}
    demo = {name: rows(name, "demo-only") for name in DEMO_DATASETS}
    sources = load("sources/sources.json")
    public = build_publication(data, sources)
    write("deliverables/publishable-dataset.json", public)
    links = [{"relic_id": r["id"], "artifact_id": aid} for r in data["relics"] for aid in r["artifact_ids"]]
    write("deliverables/demo-dataset.json", {"format_version": "1.0", "date": DATE, "mode": "DEMO", "datasets": data, "relic_artifacts": links,
           "sources": sources, "demo_only": demo, "note": "Chỉ dùng môi trường demo. Dữ liệu is_mock độc lập với nội dung di sản; tài nguyên tham chiếu không có file upload. Thực hiện xuất bản trên CMS khi đã duyệt."})
    assets = []
    for asset in data["media-assets"]:
        assets.append({**asset, "upload_eligible": bool(ready_media(asset))})
    write("deliverables/asset-manifest.json", {"assets": assets, "ready_count": sum(bool(r["upload_eligible"]) for r in assets), "data_bytes": sum(r.get("sizeBytes") or 0 for r in assets if r["upload_eligible"]),
                                         "note": "Chỉ upload tài nguyên có file cục bộ, REUSABLE và READY. Giữ sourceNote cùng điều kiện giấy phép; asset tham khảo chỉ có metadata."})
    prepare_seed(data, public, demo)
    print("Đã tạo hai bộ dữ liệu, asset manifest và seed manifest.")


if __name__ == "__main__":
    main()
