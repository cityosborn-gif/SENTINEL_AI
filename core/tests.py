
from django.test import TestCase

from .utils import analyze_headers, analyze_log_text
from .models import SecurityActivity

class HeaderAnalyzerTests(TestCase):

    def test_detects_security_headers(self):
        headers = (
            "Content-Security-Policy: default-src 'self'\n"
            "X-Content-Type-Options: nosniff\n"
        )

        result = analyze_headers(headers)

        self.assertEqual(result["score"], 33)
        self.assertEqual(len(result["findings"]), 6)

    def test_empty_headers_have_zero_score(self):
        result = analyze_headers("")

        self.assertEqual(result["score"], 0)


class LogAnalyzerTests(TestCase):

    def test_detects_failed_login(self):
        content = "WARNING login failed for demo account"

        result = analyze_log_text(content)

        self.assertEqual(result["total_lines"], 1)
        self.assertEqual(len(result["matches"]), 1)
        self.assertEqual(
            result["matches"][0]["category"],
            "Failed authentication"
        )

    def test_clean_log_has_no_matches(self):
        content = "INFO application started"

        result = analyze_log_text(content)

        self.assertEqual(result["total_lines"], 1)
        self.assertEqual(len(result["matches"]), 0)


class SecurityActivityTests(TestCase):

    def test_activity_is_saved(self):
        activity = SecurityActivity.objects.create(
            activity_type="headers",
            summary="Header analysis completed: 67% coverage"
        )

        saved_activity = SecurityActivity.objects.get(
            id=activity.id
        )

        self.assertEqual(
            saved_activity.activity_type,
            "headers"
        )

        self.assertEqual(
            saved_activity.summary,
            "Header analysis completed: 67% coverage"
        )