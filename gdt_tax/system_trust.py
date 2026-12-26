"""Bật kho chứng chỉ hệ thống cho các entrypoint ứng dụng trên Windows."""
from __future__ import annotations

import sys

_enabled = False


def enable_system_trust() -> bool:
    """Dùng Windows CryptoAPI để xác minh HTTPS, một lần cho mỗi tiến trình.

    Trình duyệt và phần mềm bảo mật trên Windows dùng kho chứng chỉ hệ thống.
    Bản EXE cũng phải dùng cùng kho đó để nhận CA nội bộ hợp lệ và tự lấy
    intermediate còn thiếu. Các nền tảng khác giữ nguyên hành vi OpenSSL/certifi.
    """
    global _enabled
    if sys.platform != "win32":
        return False
    if not _enabled:
        import truststore

        truststore.inject_into_ssl()
        _enabled = True
    return True


__all__ = ["enable_system_trust"]
