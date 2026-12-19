# Báo cáo chất lượng và kiểm định

Kết quả **PASS**, 32 JSON Schema Draft 2020-12 và 18,395 lượt kiểm tra. Không phát hiện lỗi trong phạm vi validator.

| Loại kiểm tra | Lượt kiểm tra |
|---|---|
| duplicate | 111 |
| schema | 5210 |
| file | 779 |
| foreign | 11125 |
| map | 44 |
| qr | 192 |
| relation | 34 |
| rights | 894 |
| package | 4 |
| privacy | 2 |

Kiểm tra chạy bằng `.venv/Scripts/python.exe -X utf8 scripts/dataset-validation/validate.py`. Kết quả máy đọc được tại `reports/validation-results.json`. Tính hợp lệ cấu trúc và tham chiếu đã kiểm cục bộ; chưa import vào database, chưa thực hiện kiểm thử API hoặc chatbot. Ảnh được kiểm tra file và quyền; độ tin cậy lịch sử dựa trên hồ sơ nguồn.
