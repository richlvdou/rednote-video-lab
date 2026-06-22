import os
import subprocess
import sys
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).parents[1]


class CliTests(unittest.TestCase):
    def test_demo_uses_utf8_when_parent_requests_cp1252(self):
        env = os.environ.copy()
        env["PYTHONPATH"] = str(PROJECT_ROOT / "src")
        env["PYTHONIOENCODING"] = "cp1252"
        result = subprocess.run(
            [sys.executable, "-m", "rednote_lab", "demo"],
            cwd=PROJECT_ROOT,
            env=env,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr.decode("utf-8", errors="replace"))
        self.assertIn("短视频种草脚本", result.stdout.decode("utf-8"))


if __name__ == "__main__":
    unittest.main()
