from pathlib import Path
from unittest import TestCase


class ReadmeTests(TestCase):
    def test_introduces_mcp(self) -> None:
        readme = Path(__file__).with_name("README.md").read_text(encoding="utf-8")
        self.assertIn("Model Context Protocol (MCP)", readme)
