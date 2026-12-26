"""Phân loại lỗi TLS mà không đưa URL/token trong ngoại lệ gốc ra thông báo."""
from __future__ import annotations

import ssl

from .errors import NetworkError


class TLSNetworkError(NetworkError):
    def __init__(self, code: str, message: str):
        self.code = code
        super().__init__(message)


def tls_failure(error: BaseException) -> tuple[str, str]:
    """Requests/urllib3 bọc lỗi OpenSSL qua args, reason hoặc exception chain.

    Chỉ xuất mã và lời giải thích cố định; không xuất chuỗi lỗi gốc, kể cả khi
    OpenSSL chưa cung cấp verify_code. Giới hạn duyệt để tránh chain có vòng lặp.
    """
    pending = [error]
    seen: set[int] = set()
    messages = []
    verify_codes = set()
    while pending and len(seen) < 32:
        current = pending.pop()
        if id(current) in seen:
            continue
        seen.add(id(current))
        messages.append(str(current).upper())
        if isinstance(current, ssl.SSLCertVerificationError):
            verify_codes.add(getattr(current, 'verify_code', None))
        pending.extend(value for value in (
            current.__cause__, current.__context__, getattr(current, 'reason', None),
            *current.args,
        ) if isinstance(value, BaseException))
    detail = ' '.join(messages)
    if 10 in verify_codes or 'CERTIFICATE HAS EXPIRED' in detail:
        return ('TLS_CERT_EXPIRED', 'Chứng chỉ HTTPS đã hết hạn hoặc ngày giờ máy đang sai. '
                'Kiểm tra ngày giờ Windows; nếu đúng, cần kiểm tra chứng chỉ của cổng/proxy.')
    if 9 in verify_codes or 'CERTIFICATE IS NOT YET VALID' in detail:
        return ('TLS_CERT_NOT_YET_VALID', 'Chứng chỉ HTTPS chưa có hiệu lực hoặc ngày giờ máy đang sai. '
                'Kiểm tra ngày giờ Windows rồi thử lại.')
    if verify_codes.intersection({62, 64}) or any(marker in detail for marker in (
            'HOSTNAME MISMATCH', 'IP ADDRESS MISMATCH', "DOESN'T MATCH")):
        return ('TLS_HOSTNAME_MISMATCH', 'Chứng chỉ HTTPS không khớp tên miền. '
                'Kiểm tra DNS, proxy hoặc phần mềm kiểm tra HTTPS trên máy.')
    if verify_codes.intersection({18, 19, 20, 21}) or any(marker in detail for marker in (
            'UNABLE TO GET LOCAL ISSUER', 'UNABLE TO VERIFY THE FIRST CERTIFICATE',
            'SELF-SIGNED CERTIFICATE', 'SELF SIGNED CERTIFICATE')):
        return ('TLS_CA_UNTRUSTED', 'Không xác minh được chuỗi chứng chỉ HTTPS. '
                'Cập nhật ứng dụng; kiểm tra chứng chỉ của cổng, proxy hoặc phần mềm kiểm tra HTTPS.')
    if verify_codes or 'CERTIFICATE_VERIFY_FAILED' in detail:
        return ('TLS_CERT_VERIFY_FAILED', 'Không xác minh được chứng chỉ HTTPS. '
                'Kiểm tra ngày giờ Windows, cập nhật ứng dụng và kiểm tra proxy/phần mềm kiểm tra HTTPS.')
    return ('TLS_HANDSHAKE_FAILED', 'Không thiết lập được kết nối bảo mật SSL/TLS. '
            'Thử lại; nếu vẫn lỗi, kiểm tra mạng, proxy và phần mềm kiểm tra HTTPS.')
