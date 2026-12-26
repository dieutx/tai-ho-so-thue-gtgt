"""TLS diagnostics preserve verification and never expose wrapped request secrets."""
from __future__ import annotations

import json
import ssl
import unittest
from unittest.mock import Mock

import requests
from urllib3.exceptions import MaxRetryError
from urllib3.exceptions import SSLError as UrllibSSLError

from desktop.errors import issue_hint
from gdt_tax.health import public_probe
from gdt_tax.http import HttpClient
from gdt_tax.tls_errors import TLSNetworkError, tls_failure


def wrapped_certificate_error(code):
    error = ssl.SSLCertVerificationError(1, 'synthetic-private-detail')
    error.verify_code = code
    return requests.exceptions.SSLError(MaxRetryError(
        None, '/login?token=synthetic-private-token', reason=UrllibSSLError(error)))


class TLSErrorTests(unittest.TestCase):
    def test_nested_openssl_verification_codes(self):
        for codes, expected in (
            ((10,), 'TLS_CERT_EXPIRED'),
            ((9,), 'TLS_CERT_NOT_YET_VALID'),
            ((62, 64), 'TLS_HOSTNAME_MISMATCH'),
            ((18, 19, 20, 21), 'TLS_CA_UNTRUSTED'),
            ((23,), 'TLS_CERT_VERIFY_FAILED'),
        ):
            for code in codes:
                with self.subTest(code=code):
                    result, hint = tls_failure(wrapped_certificate_error(code))
                    self.assertEqual(result, expected)
                    self.assertNotIn('synthetic-private', hint)

    def test_string_only_errors_and_unknown_handshake(self):
        for reason, expected in (
            ('certificate has expired', 'TLS_CERT_EXPIRED'),
            ('certificate is not yet valid', 'TLS_CERT_NOT_YET_VALID'),
            ('Hostname mismatch', 'TLS_HOSTNAME_MISMATCH'),
            ('unable to get local issuer certificate', 'TLS_CA_UNTRUSTED'),
            ('CERTIFICATE_VERIFY_FAILED', 'TLS_CERT_VERIFY_FAILED'),
            ('UNEXPECTED_EOF_WHILE_READING', 'TLS_HANDSHAKE_FAILED'),
            ('SSLV3_ALERT_HANDSHAKE_FAILURE', 'TLS_HANDSHAKE_FAILED'),
        ):
            with self.subTest(reason=reason):
                self.assertEqual(tls_failure(requests.exceptions.SSLError(reason))[0], expected)

    def test_exception_cause_and_cycle_are_bounded(self):
        error = requests.exceptions.SSLError('outer')
        cause = ssl.SSLError('certificate has expired')
        error.__cause__ = cause
        cause.__context__ = error
        self.assertEqual(tls_failure(error)[0], 'TLS_CERT_EXPIRED')

    def test_http_does_not_retry_unverified_or_leak_exception_payload(self):
        session = requests.Session()
        session.request = Mock(side_effect=wrapped_certificate_error(20))
        client = HttpClient(session=session)
        self.addCleanup(client.close)
        with self.assertRaises(TLSNetworkError) as captured:
            client.get('/login?token=synthetic-private-token')
        self.assertEqual(captured.exception.code, 'TLS_CA_UNTRUSTED')
        self.assertNotIn('synthetic-private', str(captured.exception))
        self.assertIn('TLS_CA_UNTRUSTED', str(captured.exception))
        session.request.assert_called_once()
        self.assertTrue(session.verify)
        self.assertNotIn('verify', session.request.call_args.kwargs)

    def test_health_preserves_tls_code_without_authentication(self):
        session = requests.Session()
        session.request = Mock(side_effect=wrapped_certificate_error(9))
        report = public_probe('DVC', client_factory=lambda **kw: HttpClient(session=session, **kw))
        self.assertEqual(report['outcome'], 'TLS_CERT_NOT_YET_VALID')
        self.assertFalse(report['http_reachable'])
        self.assertEqual(report['authenticated_capability'], 'UNTESTED')
        self.assertNotIn('synthetic-private', json.dumps(report))
        session.request.assert_called_once()

    def test_desktop_hint_recognizes_old_and_new_ssl_messages(self):
        for message in ('SSLError', 'TLS_CA_UNTRUSTED', 'Chứng chỉ HTTPS không hợp lệ'):
            with self.subTest(message=message):
                self.assertIn('ngày giờ Windows', issue_hint(message))
