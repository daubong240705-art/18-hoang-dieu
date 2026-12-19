"""Tạo mã từ BASE_URL do người vận hành cung cấp. Không kết nối dịch vụ ngoài."""
import json
import os
from pathlib import Path
from urllib.parse import urlsplit

import qrcode

ROOT = Path(__file__).resolve().parents[2]


def main():
    base = os.environ.get("BASE_URL", "").rstrip("/")
    parsed = urlsplit(base)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc or parsed.path or parsed.query or parsed.fragment or parsed.username:
        raise SystemExit("Cần BASE_URL là origin HTTP/HTTPS do dự án xác định, không kèm đường dẫn.")
    rows = json.loads((ROOT / "datasets/qr-codes.json").read_text(encoding="utf-8"))
    target = ROOT / "processed/qr-assets"
    target.mkdir(exist_ok=True)
    manifest = []
    for row in rows:
        path = target / f"{row['code']}.png"
        url = base + row["path"]
        qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=10, border=4)
        qr.add_data(url)
        qr.make(fit=True)
        qr.make_image(fill_color="black", back_color="white").save(path)
        manifest.append({"id": row["id"], "code": row["code"], "url": url, "local_path": path.relative_to(ROOT).as_posix(), "base_url": base})
    (target / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(manifest)} mã QR đã được tạo cho origin được cung cấp.")


if __name__ == "__main__":
    main()
