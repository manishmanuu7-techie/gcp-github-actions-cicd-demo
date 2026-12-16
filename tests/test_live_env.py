import os
import json
import unittest
import urllib.error
import urllib.request


def get_url(path: str) -> str:
    base = (os.environ.get("ACTIVE_URL") or os.environ.get("TARGET_URL") or "").rstrip("/")
    if not base:
        raise RuntimeError("ACTIVE_URL or TARGET_URL environment variable is not set")
    return f"{base}{path}"


def fetch(path: str):
    req = urllib.request.Request(
        get_url(path),
        headers={"User-Agent": "gh-actions-env-tester/1.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.status, resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read().decode("utf-8", errors="replace")


class SmokeSuiteTests(unittest.TestCase):
    """Suite: smoke"""

    def setUp(self):
        self.env_name = os.environ.get("ENV_NAME", "unknown")

    def test_home_returns_200(self):
        status, body = fetch("/")
        self.assertEqual(status, 200, f"[{self.env_name}] / returned {status}")
        self.assertIn("Welcome to the", body)

    def test_home_contains_cloud_demo_title(self):
        status, body = fetch("/")
        self.assertEqual(status, 200, f"[{self.env_name}] / returned {status}")
        self.assertIn("GCP CI/CD Demo", body)


class HealthSuiteTests(unittest.TestCase):
    """Suite: health"""

    def setUp(self):
        self.env_name = os.environ.get("ENV_NAME", "unknown")

    def test_health_status_up(self):
        status, body = fetch("/health")
        self.assertEqual(status, 200, f"[{self.env_name}] /health returned {status}")
        data = json.loads(body)
        self.assertEqual(data.get("status"), "UP")

    def test_health_app_name(self):
        status, body = fetch("/health")
        self.assertEqual(status, 200, f"[{self.env_name}] /health returned {status}")
        self.assertIn("gcp-github-actions-cicd-demo", body)


class VersionSuiteTests(unittest.TestCase):
    """Suite: version"""

    def setUp(self):
        self.env_name = os.environ.get("ENV_NAME", "unknown")

    def test_version_endpoint_200(self):
        status, body = fetch("/version")
        self.assertEqual(status, 200, f"[{self.env_name}] /version returned {status}")
        self.assertIn('"version"', body)
