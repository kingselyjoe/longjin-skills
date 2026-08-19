#!/usr/bin/env python3
"""Install, diagnose, and uninstall the longjin-skills DSH collection."""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


COLLECTION = "longjin-skills"
MARKER = ".dsh-package.json"
IGNORED = {
    ".git",
    ".venv",
    "venv",
    "node_modules",
    "__pycache__",
    ".pytest_cache",
    "coverage",
    "dist",
    "out",
}


class PackageError(RuntimeError):
    """Raised for safe, user-facing package management failures."""


def repository_root() -> Path:
    return Path(__file__).resolve().parent.parent


def dsh_home(value: str | None = None) -> Path:
    raw = value or os.environ.get("DSH_HOME")
    return Path(raw).expanduser().resolve() if raw else (Path.home() / ".dsh").resolve()


def load_manifest(root: Path) -> dict[str, Any]:
    path = root / "dsh" / "manifest.json"
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise PackageError(f"无法读取 DSH 清单：{exc}") from exc
    if manifest.get("schema") != "dsh-skill-collection/v1":
        raise PackageError("不支持的 DSH 清单 schema")
    if manifest.get("name") != COLLECTION:
        raise PackageError("DSH 清单名称不匹配")
    skills = manifest.get("skills")
    if not isinstance(skills, list) or not skills or len(skills) != len(set(skills)):
        raise PackageError("DSH Skill 列表为空或包含重复项")
    return manifest


def _frontmatter(skill_file: Path) -> str:
    text = skill_file.read_text(encoding="utf-8")
    match = re.match(r"^---\r?\n([\s\S]*?)\r?\n---\r?\n", text)
    return match.group(1) if match else ""


def validate_source(root: Path, manifest: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    expected = set(manifest["skills"])
    actual = {path.name for path in (root / "skills").iterdir() if path.is_dir()}
    if actual != expected:
        missing = sorted(expected - actual)
        extra = sorted(actual - expected)
        if missing:
            errors.append(f"清单中的 Skill 目录缺失：{', '.join(missing)}")
        if extra:
            errors.append(f"存在未登记的 Skill 目录：{', '.join(extra)}")
    for name in manifest["skills"]:
        skill_file = root / "skills" / name / "SKILL.md"
        if not skill_file.is_file():
            errors.append(f"{name}: 缺少 SKILL.md")
            continue
        frontmatter = _frontmatter(skill_file)
        if not frontmatter:
            errors.append(f"{name}: frontmatter 无效")
            continue
        match = re.search(r"^name:\s*([^\r\n]+)$", frontmatter, re.MULTILINE)
        if not match or match.group(1).strip() != name:
            errors.append(f"{name}: frontmatter name 与目录名不一致")
        if not re.search(r"^description:\s*\S|^description:\s*>[-|]?\s*$", frontmatter, re.MULTILINE):
            errors.append(f"{name}: 缺少 description")
        if not re.search(r"^user-invocable:\s*true$", frontmatter, re.MULTILINE):
            errors.append(f"{name}: 缺少 user-invocable: true")
        if "compatibility: native" not in frontmatter or "collection: longjin-skills" not in frontmatter:
            errors.append(f"{name}: 缺少 DSH native 元数据")
    if not (root / "LICENSE").is_file():
        errors.append("仓库缺少 LICENSE")
    return errors


def _ignore(_directory: str, names: list[str]) -> set[str]:
    ignored = {name for name in names if name in IGNORED}
    ignored.update(name for name in names if name.endswith((".pyc", ".pyo", ".egg-info")))
    return ignored


def _marker_data(manifest: dict[str, Any], skill: str) -> dict[str, Any]:
    return {
        "schema": "dsh-installed-skill/v1",
        "collection": COLLECTION,
        "collectionVersion": manifest["version"],
        "skill": skill,
    }


def _managed(target: Path, skill: str) -> bool:
    marker = target / MARKER
    if not marker.is_file():
        return False
    try:
        data = json.loads(marker.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    return data.get("collection") == COLLECTION and data.get("skill") == skill


def _copy_staging(root: Path, parent: Path, skill: str, manifest: dict[str, Any]) -> Path:
    staging = parent / f".{skill}.staging-{uuid.uuid4().hex}"
    shutil.copytree(root / "skills" / skill, staging, ignore=_ignore)
    shutil.copy2(root / "LICENSE", staging / "LICENSE")
    (staging / MARKER).write_text(
        json.dumps(_marker_data(manifest, skill), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return staging


def install(root: Path, home: Path, force: bool = False) -> dict[str, Any]:
    manifest = load_manifest(root)
    errors = validate_source(root, manifest)
    if errors:
        raise PackageError("；".join(errors))
    skills_home = home / "skills"
    skills_home.mkdir(parents=True, exist_ok=True)
    installed: list[str] = []
    updated: list[str] = []
    backups: list[str] = []
    for skill in manifest["skills"]:
        target = skills_home / skill
        staging = _copy_staging(root, skills_home, skill, manifest)
        try:
            if not target.exists():
                staging.rename(target)
                installed.append(skill)
                continue
            if _managed(target, skill):
                previous = skills_home / f".{skill}.previous-{uuid.uuid4().hex}"
                target.rename(previous)
                try:
                    staging.rename(target)
                except Exception:
                    previous.rename(target)
                    raise
                shutil.rmtree(previous)
                updated.append(skill)
                continue
            if not force:
                raise PackageError(f"目标目录不是 longjin-skills 管理的安装：{target}")
            stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
            backup = skills_home / f"{skill}.backup-{stamp}-{uuid.uuid4().hex[:8]}"
            target.rename(backup)
            try:
                staging.rename(target)
            except Exception:
                backup.rename(target)
                raise
            backups.append(str(backup))
            installed.append(skill)
        finally:
            if staging.exists():
                shutil.rmtree(staging)
    return {
        "ok": True,
        "collection": COLLECTION,
        "version": manifest["version"],
        "home": str(home),
        "installed": installed,
        "updated": updated,
        "backups": backups,
    }


def doctor(root: Path, home: Path, source_only: bool = False) -> dict[str, Any]:
    manifest = load_manifest(root)
    errors = validate_source(root, manifest)
    warnings: list[str] = []
    if not shutil.which("node"):
        errors.append("未在 PATH 找到 Node.js")
    if not shutil.which("bun") and not shutil.which("npx"):
        errors.append("未在 PATH 找到 bun 或 npx")
    elif not shutil.which("bun"):
        warnings.append("未找到 bun；运行 TypeScript 脚本时将使用 npx bun")
    installed_count = 0
    if not source_only:
        for skill in manifest["skills"]:
            target = home / "skills" / skill
            if not target.is_dir():
                errors.append(f"尚未安装：{skill}")
            elif not _managed(target, skill):
                errors.append(f"安装标记无效：{skill}")
            else:
                installed_count += 1
    return {
        "ok": not errors,
        "collection": COLLECTION,
        "version": manifest["version"],
        "skillCount": len(manifest["skills"]),
        "installedCount": installed_count,
        "home": str(home),
        "errors": errors,
        "warnings": warnings,
    }


def uninstall(root: Path, home: Path) -> dict[str, Any]:
    manifest = load_manifest(root)
    removed: list[str] = []
    skipped: list[str] = []
    for skill in manifest["skills"]:
        target = home / "skills" / skill
        if not target.exists():
            skipped.append(skill)
            continue
        if not _managed(target, skill):
            raise PackageError(f"拒绝删除非本项目管理的目录：{target}")
        shutil.rmtree(target)
        removed.append(skill)
    return {"ok": True, "collection": COLLECTION, "removed": removed, "skipped": skipped}


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(description="Manage longjin-skills for DeepSeek Harness")
    result.add_argument("--dsh-home", help="Override DSH_HOME")
    result.add_argument("--json", action="store_true", help="Print JSON")
    subparsers = result.add_subparsers(dest="command", required=True)
    install_parser = subparsers.add_parser("install", help="Install or update all skills")
    install_parser.add_argument("--force", action="store_true", help="Back up unmanaged collisions")
    doctor_parser = subparsers.add_parser("doctor", help="Validate source and installation")
    doctor_parser.add_argument("--source-only", action="store_true", help="Skip installed targets")
    subparsers.add_parser("uninstall", help="Remove managed skill copies")
    return result


def main() -> int:
    args = parser().parse_args()
    root = repository_root()
    home = dsh_home(args.dsh_home)
    try:
        if args.command == "install":
            result = install(root, home, force=args.force)
            code = 0
        elif args.command == "doctor":
            result = doctor(root, home, source_only=args.source_only)
            code = 0 if result["ok"] else 1
        else:
            result = uninstall(root, home)
            code = 0
    except PackageError as exc:
        result = {"ok": False, "error": str(exc)}
        code = 2
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif "error" in result:
        print(f"ERROR: {result['error']}", file=sys.stderr)
    elif args.command == "doctor":
        print("[OK] DSH 检查通过" if result["ok"] else "[FAIL] DSH 检查失败")
        print(f"  skills: {result['skillCount']}")
        print(f"  installed: {result['installedCount']}")
        for message in result["errors"]:
            print(f"  ERROR: {message}")
        for message in result["warnings"]:
            print(f"  WARN: {message}")
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
