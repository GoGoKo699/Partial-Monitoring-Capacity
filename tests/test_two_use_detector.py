"""Reproduce the rational two-use rate and counting comparison."""

from pathlib import Path
import subprocess
import sys
import unittest


class TwoUseDetectorChecks(unittest.TestCase):
    def test_rational_certificate(self):
        root = Path(__file__).resolve().parents[1]
        result = subprocess.run(
            [sys.executable, "checks/certify_two_use_detector.py"],
            cwd=root,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
