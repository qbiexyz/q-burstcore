"""Exercise both source consumers against a synthetic Skill tree."""
import json
import stat
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import check


NAME = "q-test-work"


class Inventory(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name).resolve()
        self.root = self.folder / "skills" / NAME
        self.manifest = {
            "schema": 1,
            "skills": [NAME],
            "directories": {NAME: ["agents", "playbooks", "references"]},
            "files": {NAME: ["SKILL.md", "agents/openai.yaml", "playbooks/test.md", "references/info.md"]},
        }
        self.write_manifest()
        self.write("plugin.json", '{"version":"1.2.3"}')
        self.write("rules/shared.md", "test")
        self.write(f"skills/{NAME}/SKILL.md", "---\nname: q-test-work\ndescription: Test\n---\n"
                   "[test](playbooks/test.md)")
        self.write(f"skills/{NAME}/agents/openai.yaml", "display_name: Test\nallow_implicit_invocation: true")
        self.write(f"skills/{NAME}/playbooks/test.md", "[info](../references/info.md)")
        self.write(f"skills/{NAME}/references/info.md", "example")

    def write(self, relative, text):
        path = self.folder / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def write_manifest(self):
        self.write("manifest.json", json.dumps(self.manifest))

    def reject(self, message):
        with self.assertRaisesRegex(ValueError, message):
            check.skills(self.folder)
        with patch.object(check.doctor, "SOURCE", self.folder), self.assertRaisesRegex(ValueError, message):
            check.doctor.source()

    def test_valid_source_uses_exact_bytes(self):
        self.assertEqual(check.skills(self.folder), (1, 1))
        with patch.object(check.doctor, "SOURCE", self.folder):
            _, skills, _ = check.doctor.source()
        self.assertEqual(skills[NAME]["references"]["info.md"], b"example")

    def test_blank_or_invalid_source_is_rejected_by_both_consumers(self):
        for relative in self.manifest["files"][NAME]:
            path = self.root / relative
            original = path.read_bytes()
            for data in (b"", b"\t \n", b"\xef\xbb\xbf", b"\xff"):
                with self.subTest(path=relative, data=data):
                    path.write_bytes(data)
                    self.reject("invalid Skill encoding" if data == b"\xff" else "empty Skill file")
            path.write_bytes(original)

    def test_unlisted_files_even_with_allowed_extensions(self):
        for path in (self.root.parent / "extra.txt", self.root / "private.txt",
                     self.root / "references/unlisted.md", self.root / "openai.yaml"):
            with self.subTest(name=path.name):
                path.write_bytes(b"unlisted")
                self.reject("unexpected Skill entry")
                path.unlink()

    def test_missing_and_wrong_kinds(self):
        path = self.root / "references/info.md"
        path.unlink()
        self.reject("missing Skill entry.*info.md")
        path.mkdir()
        self.reject("expected Skill file")
        path.rmdir()
        path.parent.rmdir()
        self.reject("missing Skill entry.*references")
        path.parent.write_bytes(b"file")
        self.reject("expected Skill directory")

    def test_manifest_cannot_authorize_an_unsafe_or_duplicate_entry(self):
        files = self.manifest["files"][NAME]
        for path in ("../private.md", "/absolute.md", r"references\other.md", "references/../secret.md",
                     "playbooks/other.txt", "references/info.md", "agents/extra.yaml", None):
            with self.subTest(path=path):
                files.append(path)
                self.write_manifest()
                self.reject("invalid or duplicate")
                files.pop()

    def test_missing_manifest_entries(self):
        self.manifest["files"][NAME].remove("agents/openai.yaml")
        (self.root / "agents/openai.yaml").unlink()
        self.write_manifest()
        self.reject("missing required")
        del self.manifest["files"]
        self.write_manifest()
        self.reject("incomplete Skill manifest")

    def test_links_and_reparse_points_blocked_before_open(self):
        original = Path.lstat
        for path, info in (
            (self.root / "SKILL.md", SimpleNamespace(st_mode=stat.S_IFREG, st_nlink=2)),
            (self.root / "agents", SimpleNamespace(st_mode=stat.S_IFLNK)),
            (self.root, SimpleNamespace(st_mode=stat.S_IFDIR, st_file_attributes=stat.FILE_ATTRIBUTE_REPARSE_POINT)),
        ):
            def changed(item):
                return info if item == path else original(item)

            with self.subTest(path=path.name), patch.object(Path, "lstat", changed):
                self.reject("unsafe")

    def test_discovery_and_links_still_checked(self):
        (self.root / "playbooks/test.md").write_bytes(b"[outside](../../outside.md)")
        with self.assertRaisesRegex(ValueError, "invalid Skill link"):
            check.skills(self.folder)
        (self.root / "playbooks/test.md").write_bytes(b"test")
        (self.root / "agents/openai.yaml").write_bytes(b"display_name: Test")
        with self.assertRaisesRegex(ValueError, "discovery"):
            check.skills(self.folder)
