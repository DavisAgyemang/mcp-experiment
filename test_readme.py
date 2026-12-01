from pathlib import Path
from unittest import TestCase


class PhpInstallGuideTests(TestCase):
    def test_includes_version_check(self) -> None:
        guide = Path(__file__).with_name("README.md").read_text(encoding="utf-8")
        self.assertIn("`php -v`", guide)
