import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("dsh_manager", ROOT / "scripts" / "dsh_manager.py")
assert SPEC and SPEC.loader
dsh_manager = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(dsh_manager)


class DshCollectionTests(unittest.TestCase):
    def test_manifest_and_all_skill_frontmatter(self):
        manifest = dsh_manager.load_manifest(ROOT)
        self.assertEqual(manifest["name"], "longjin-skills")
        self.assertEqual(len(manifest["skills"]), 21)
        self.assertEqual(dsh_manager.validate_source(ROOT, manifest), [])
        for name in manifest["skills"]:
            self.assertTrue(name.startswith("longjin-"))
            text = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn(f"name: {name}", text)
            self.assertIn("user-invocable: true", text)
            self.assertIn("compatibility: native", text)
            self.assertIn("## DeepSeek Harness 运行约定", text)

    def test_install_update_doctor_and_uninstall(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            first = dsh_manager.install(ROOT, home)
            self.assertEqual(len(first["installed"]), 21)
            report = dsh_manager.doctor(ROOT, home)
            self.assertTrue(report["ok"], report)
            self.assertEqual(report["installedCount"], 21)
            second = dsh_manager.install(ROOT, home)
            self.assertEqual(len(second["updated"]), 21)
            removed = dsh_manager.uninstall(ROOT, home)
            self.assertEqual(len(removed["removed"]), 21)

    def test_unmanaged_collision_is_preserved_and_force_creates_backup(self):
        manifest = dsh_manager.load_manifest(ROOT)
        skill = manifest["skills"][0]
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            target = home / "skills" / skill
            target.mkdir(parents=True)
            (target / "user.txt").write_text("keep", encoding="utf-8")
            with self.assertRaises(dsh_manager.PackageError):
                dsh_manager.install(ROOT, home)
            self.assertEqual((target / "user.txt").read_text(encoding="utf-8"), "keep")
            result = dsh_manager.install(ROOT, home, force=True)
            backups = [Path(item) for item in result["backups"]]
            self.assertEqual(len(backups), 1)
            self.assertEqual((backups[0] / "user.txt").read_text(encoding="utf-8"), "keep")

    def test_root_manifest_and_public_branding(self):
        package = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
        self.assertEqual(package["name"], "longjin-skills")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("longjin-skills", readme)
        self.assertIn("DeepSeek Harness", readme)


if __name__ == "__main__":
    unittest.main()
