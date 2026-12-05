"""Tests for hooks/guard.py. Run: python3 -m unittest discover -s tests"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

GUARD = Path(__file__).resolve().parent.parent / "hooks" / "guard.py"


class GuardTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()
        bundle = self.root / "evidence" / "bundle-2026-01-02"
        bundle.mkdir(parents=True)
        (bundle / "MANIFEST.sha256").write_text("x\n")
        (bundle / "report.md").write_text("r\n")
        (self.root / "evidence" / "SEAL-2026-01-02.txt").write_text("s\n")
        (self.root / "evidence" / "bundle-2026-02-03").mkdir()  # not sealed yet
        (self.root / ".claude").mkdir()
        (self.root / ".claude" / "eval-first.json").write_text(
            json.dumps({"sensitive_paths": ["data/customer", ".evals"]})
        )

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def run_guard(self, tool: str, tool_input: dict) -> int:
        event = {"tool_name": tool, "tool_input": tool_input, "cwd": str(self.root)}
        env = {**os.environ, "CLAUDE_PROJECT_DIR": str(self.root)}
        proc = subprocess.run(
            [sys.executable, str(GUARD)],
            input=json.dumps(event),
            capture_output=True,
            text=True,
            env=env,
        )
        return proc.returncode

    def test_edit_in_sealed_bundle_is_blocked(self) -> None:
        path = self.root / "evidence" / "bundle-2026-01-02" / "report.md"
        self.assertEqual(self.run_guard("Edit", {"file_path": str(path)}), 2)

    def test_write_to_existing_seal_is_blocked(self) -> None:
        self.assertEqual(self.run_guard("Write", {"file_path": "evidence/SEAL-2026-01-02.txt"}), 2)

    def test_write_in_unsealed_bundle_is_allowed(self) -> None:
        path = "evidence/bundle-2026-02-03/report.md"
        self.assertEqual(self.run_guard("Write", {"file_path": path}), 0)

    def test_rm_in_sealed_bundle_is_blocked(self) -> None:
        cmd = "rm evidence/bundle-2026-01-02/report.md"
        self.assertEqual(self.run_guard("Bash", {"command": cmd}), 2)

    def test_redirect_into_sealed_bundle_is_blocked(self) -> None:
        cmd = "echo hi > evidence/bundle-2026-01-02/report.md"
        self.assertEqual(self.run_guard("Bash", {"command": cmd}), 2)

    def test_reading_sealed_bundle_is_allowed(self) -> None:
        cmd = "cat evidence/bundle-2026-01-02/report.md"
        self.assertEqual(self.run_guard("Bash", {"command": cmd}), 0)

    def test_git_add_sensitive_is_blocked(self) -> None:
        cmd = "git add -f data/customer/app.zip"
        self.assertEqual(self.run_guard("Bash", {"command": cmd}), 2)

    def test_git_add_after_other_command_is_checked(self) -> None:
        cmd = "make check && git add .evals/run1.json"
        self.assertEqual(self.run_guard("Bash", {"command": cmd}), 2)

    def test_git_add_normal_file_is_allowed(self) -> None:
        self.assertEqual(self.run_guard("Bash", {"command": "git add src/app.py"}), 0)

    def test_forced_add_of_parent_folder_is_blocked(self) -> None:
        for cmd in (
            "git add -f data",
            "git add -f .",
            "git add -A -f",
            "git add -Af",
            "git add --force -- data",
            "git -C . add -f data/customer",
            "git -c core.quotepath=off add -f data/customer/app.zip",
        ):
            with self.subTest(cmd=cmd):
                self.assertEqual(self.run_guard("Bash", {"command": cmd}), 2)

    def test_unforced_add_of_parent_folder_is_allowed(self) -> None:
        # Without -f, .gitignore keeps the ignored sensitive folders out.
        for cmd in ("git add .", "git add -A", "git add data"):
            with self.subTest(cmd=cmd):
                self.assertEqual(self.run_guard("Bash", {"command": cmd}), 0)

    def test_forced_add_elsewhere_is_allowed(self) -> None:
        self.assertEqual(self.run_guard("Bash", {"command": "git add -f src/app.py"}), 0)

    def test_other_tools_are_allowed(self) -> None:
        self.assertEqual(self.run_guard("Read", {"file_path": "evidence/SEAL-2026-01-02.txt"}), 0)


if __name__ == "__main__":
    unittest.main()
