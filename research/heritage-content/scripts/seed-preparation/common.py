from pathlib import Path
import hashlib
import html
import json
import re
import unicodedata
import uuid

ROOT = Path(__file__).resolve().parents[2]
DATE = "2026-12-19"
CONFIRMED = {"VERIFIED", "CORROBORATED"}
RIGHTS = {"REUSABLE", "REFERENCE_ONLY", "PERMISSION_REQUIRED", "UNKNOWN"}
NAMESPACE = uuid.UUID("76c25574-1c86-58a0-a041-c122ed6acd54")


def load(path, default=None):
    file = ROOT / path
    return json.loads(file.read_text(encoding="utf-8-sig")) if file.is_file() else default


def write(path, data):
    file = ROOT / path
    file.parent.mkdir(parents=True, exist_ok=True)
    temporary = file.with_suffix(file.suffix + ".tmp")
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(file)


def write_text(path, content):
    file = ROOT / path
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(content.rstrip() + "\n", encoding="utf-8")


def rows(name, prefix="datasets"):
    value = load(f"{prefix}/{name}.json", [])
    if isinstance(value, list):
        return value
    return value.get("items", value.get("records", []))


def plain(value):
    if not isinstance(value, str):
        return ""
    value = re.sub(r"</(?:p|h[1-6]|li|blockquote|div)>", "\n", value, flags=re.I)
    return html.unescape(re.sub(r"<[^>]+>", "", value)).strip()


def folded(value):
    return "".join(c for c in unicodedata.normalize("NFD", value.lower().replace("đ", "d")) if not unicodedata.combining(c))


def slug(value):
    return re.sub(r"[^a-z0-9]+", "-", folded(value)).strip("-")


def stable_id(value):
    return str(uuid.uuid5(NAMESPACE, value))


def checksum(path):
    return hashlib.file_digest((ROOT / path).open("rb"), "sha256").hexdigest()


def label(row):
    return row.get("name") or row.get("title") or row.get("question") or row.get("id")


def get_ids(row, *keys):
    for key in keys:
        if key in row and row[key] is not None:
            values = row[key] if isinstance(row[key], list) else [row[key]]
            return [v.get("id") or v.get("mediaId") or v.get("media_id") if isinstance(v, dict) else v for v in values]
    return []


def source_ids(row):
    return get_ids(row, "source_ids", "sourceIds")


def rights(row):
    for key in ("rights", "usage_rights", "rights_status", "usage_status", "reuse_status", "licensing_status", "usage_classification"):
        value = row.get(key)
        if isinstance(value, str) and value in RIGHTS:
            return value
    nested = row.get("metadata", {}).get("rights")
    if nested in RIGHTS:
        return nested
    if row.get("publishable") is True and row.get("data_type") in {"DERIVED", "FACTUAL"}:
        return "REUSABLE"
    return "UNKNOWN"


def eligible(row):
    return (row.get("confidence") in CONFIRMED and bool(source_ids(row)) and rights(row) == "REUSABLE"
            and row.get("publishable") is not False and row.get("publication_eligible") is not False)


def checkpoint(group, collected, verified, publishable, target, next_step, missing_image=0, missing_source=0):
    path = "collection-progress.json"
    progress = load(path, {"date": DATE, "groups": {}})
    progress["groups"][group] = {"target": target, "discovered": collected, "collected": collected, "verified": verified,
                                  "publishable": publishable, "missing_image": missing_image, "missing_source": missing_source,
                                  "status": "DONE" if not next_step else "PARTIAL", "next": next_step}
    write(path, progress)
    record = f"\n- {group}: {collected} bản ghi; {verified} có căn cứ; {publishable} đủ điều kiện. {next_step or 'Đã chuẩn bị.'}\n"
    log = ROOT / "research-log.md"
    current = log.read_text(encoding="utf-8-sig") if log.exists() else "# Nhật ký nghiên cứu\n"
    if record not in current:
        with log.open("a", encoding="utf-8") as stream:
            stream.write(record)
