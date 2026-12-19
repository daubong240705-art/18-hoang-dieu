"""Helper dành cho trình seed cục bộ; không kết nối DB và không ghi mật khẩu ra file."""
import os
from common import rows, stable_id


def prepare_demo_admins(hash_password):
    """Trả các bản ghi ở bộ nhớ cho importer, dùng hàm băm mật khẩu của backend.

    Importer chỉ dùng passwordHash khi tạo tài khoản mới. Khi cập nhật bản ghi
    đã tồn tại, giữ mật khẩu hiện tại theo quy tắc upsert của ứng dụng.
    """
    env = {'ADMIN': 'DEMO_ADMIN_PASSWORD', 'EDITOR': 'DEMO_EDITOR_PASSWORD'}
    passwords = {role: os.environ.get(key) for role, key in env.items()}
    for role, password in passwords.items():
        if not password or len(password) < 12:
            raise ValueError(f'Cần {env[role]} có ít nhất 12 ký tự từ môi trường đích.')
    result = []
    for account in rows('demo-admins', 'demo-only'):
        result.append({'id': stable_id(account['id']), 'email': account['email'], 'fullName': account['fullName'],
                       'role': account['role'], 'status': account['status'],
                       'passwordHash': hash_password(passwords[account['role']])})
    return result
