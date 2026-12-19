"""Chuẩn hóa liên kết từ các nhóm đã xác minh, giữ nguyên ID và nguồn gốc."""
from common import *


def normalize_reference(ref):
    keys = ["kind", "authors", "title", "publisher", "year", "pages", "url", "accessedAt", "note"]
    return {key: str(ref[key]) if ref.get(key) is not None else None for key in keys}


def attach_media(rows_, media, relations):
    for row in rows_:
        own = [r for r in relations if r.get("entity_id") == row["id"] and r.get("media_id") in media]
        cover = next((r["media_id"] for r in own if r.get("role") == "COVER"), None)
        gallery = [{"mediaId": r["media_id"], "caption": r.get("caption") or media[r["media_id"]].get("caption")} for r in own if r.get("role") == "GALLERY"]
        row["cover"] = cover
        row["coverMediaId"] = cover
        row["gallery"] = gallery
        row["media_ids"] = list(dict.fromkeys(r["media_id"] for r in own))
        for container in [row.get("missing_fields", {}), row.get("metadata", {}).get("missing_fields", {})]:
            if cover:
                container.pop("cover", None)


def main():
    site = load("datasets/site-profile.json")
    relics, artifacts, periods, articles, timeline = (rows(n) for n in ["relics", "artifacts", "historical-periods", "articles", "timeline-events"])
    media = {r["id"]: r for r in rows("media-assets") if rights(r) == "REUSABLE" and (r.get("local_path") or r.get("processed_path"))}
    relations = rows("media-relations")
    if "MED-0001" in media:
        for entity in ("ART-0001", "ART-0010", "ART-0012"):
            if not any(r.get("entity_id") == entity and r.get("role") == "COVER" for r in relations):
                relations.append({"id": "MR-"+entity, "media_id": "MED-0001", "entity_id": entity, "entity_type": "ARTICLE", "role": "COVER", "caption": media["MED-0001"]["caption"], "sort_order": 1})
    if "MAP-BASE-01" in media and not any(r.get("role") == "MAP_BASE" for r in relations):
        relations.append({"id": "MR-MAP-BASE-01", "media_id": "MAP-BASE-01", "entity_id": "MAP-CONFIG-01", "entity_type": "MAP_CONFIG", "role": "MAP_BASE", "caption": media["MAP-BASE-01"]["caption"], "sort_order": 1})
    write("datasets/media-relations.json", relations)
    for row in [site, *relics, *artifacts, *periods, *articles]:
        row["rights"] = rights(row)
        row["references"] = [normalize_reference(ref) for ref in row.get("references", [])]
    attach_media([site, *relics, *artifacts, *periods, *articles], media, relations)
    for relic in relics:
        relic["artifact_ids"] = [r["id"] for r in artifacts if relic["id"] in get_ids(r, "relic_ids", "related_relic_ids")]
        relic["article_ids"] = [r["id"] for r in articles if relic["id"] in get_ids(r, "relic_ids", "related_relic_ids")]
        relic["typeId"] = relic.get("typeId") or relic.get("type")
        relic["periodIds"] = get_ids(relic, "periodIds", "periods", "period_ids")
        relic["periods"] = relic["periodIds"]
    for artifact in artifacts:
        artifact["article_ids"] = [r["id"] for r in articles if artifact["id"] in get_ids(r, "artifact_ids", "related_artifact_ids")]
        artifact["typeId"] = artifact.get("typeId") or artifact.get("type")
        artifact["periodIds"] = get_ids(artifact, "periodIds", "periods", "period_ids")
        artifact["materialIds"] = get_ids(artifact, "materialIds", "materials", "material_ids")
    for period in periods:
        period["relic_ids"] = [r["id"] for r in relics if period["id"] in r["periodIds"]]
        period["artifact_ids"] = [r["id"] for r in artifacts if period["id"] in r["periodIds"]]
    for article in articles:
        article["excerpt"] = article.get("summary")
        article["displayAuthor"] = article.get("author")
    for event in timeline:
        event["rights"] = rights(event)
        event["references"] = [normalize_reference(ref) for ref in event.get("references", [])]
    write("datasets/site-profile.json", site)
    for name, value in [("relics", relics), ("artifacts", artifacts), ("historical-periods", periods), ("articles", articles), ("timeline-events", timeline)]:
        write(f"datasets/{name}.json", value)
    for name in ["faqs", "visitor-information"]:
        value = rows(name)
        for row in value:
            row["rights"] = rights(row)
            row["references"] = [normalize_reference(ref) for ref in row.get("references", [])]
        write(f"datasets/{name}.json", value)
    print("Chuẩn hóa tham khảo, danh mục, media và quan hệ nội dung xong.")


if __name__ == "__main__":
    main()
