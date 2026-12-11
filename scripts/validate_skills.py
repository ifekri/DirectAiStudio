#!/usr/bin/env python3
"""Validate DirectAiStudio plugin manifests, agent skills, links, and formatting.

Zero external dependencies (Python 3.9+ standard library only).
Run from repository root:
    python scripts/validate_skills.py
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN_DIR = ROOT / "plugins" / "DirectAiStudio"
SKILLS_DIR = PLUGIN_DIR / "skills"

ANTIGRAVITY_ALLOWED_FIELDS = {
    "name",
    "displayName",
    "description",
    "version",
    "author",
    "homepage",
    "repository",
    "logo",
    "suggestedPrompts",
    "disabled",
}

KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
SKILL_REF_RE = re.compile(r"`((?:sw-|chekhov-|ozu-|succession-)[a-zA-Z0-9_-]+)`")


def check_json(path: Path, errors: list[str]) -> dict | None:
    if not path.is_file():
        errors.append(f"Missing required manifest: {path.relative_to(ROOT)}")
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"Invalid JSON in {path.relative_to(ROOT)}: {exc}")
        return None


def validate_manifests(errors: list[str]) -> None:
    marketplace = check_json(ROOT / ".claude-plugin" / "marketplace.json", errors)
    claude_plugin = check_json(PLUGIN_DIR / ".claude-plugin" / "plugin.json", errors)
    agy_plugin = check_json(PLUGIN_DIR / "plugin.json", errors)

    if marketplace:
        for key in ("name", "description", "owner", "plugins"):
            if key not in marketplace:
                errors.append(f".claude-plugin/marketplace.json missing key: {key}")
        plugins = marketplace.get("plugins", [])
        if not isinstance(plugins, list) or not plugins:
            errors.append(".claude-plugin/marketplace.json 'plugins' must be a non-empty list")
        else:
            for entry in plugins:
                src = entry.get("source")
                if isinstance(src, str):
                    target = (ROOT / src).resolve()
                    if not target.is_dir():
                        errors.append(f"Marketplace source directory does not exist: {src}")

    if claude_plugin:
        for key in ("name", "version", "description", "license"):
            if key not in claude_plugin:
                errors.append(f"plugins/DirectAiStudio/.claude-plugin/plugin.json missing key: {key}")
        name = claude_plugin.get("name", "")
        if not KEBAB_RE.match(name):
            errors.append(f"Claude plugin name must be kebab-case: {name!r}")

    if agy_plugin:
        unknown = set(agy_plugin.keys()) - ANTIGRAVITY_ALLOWED_FIELDS
        if unknown:
            errors.append(
                f"plugins/DirectAiStudio/plugin.json has unsupported top-level fields: {sorted(unknown)}"
            )
        for key in ("name", "description"):
            if not agy_plugin.get(key):
                errors.append(f"plugins/DirectAiStudio/plugin.json missing required key: {key}")
        name = agy_plugin.get("name", "")
        if name and not KEBAB_RE.match(name):
            errors.append(f"Antigravity plugin name must be kebab-case: {name!r}")
        logo = agy_plugin.get("logo")
        if logo:
            logo_path = PLUGIN_DIR / logo
            if not logo_path.is_file():
                errors.append(f"Antigravity plugin logo not found: {logo}")
            if not logo.lower().endswith((".png", ".svg", ".jpg", ".jpeg", ".webp")):
                errors.append(f"Antigravity plugin logo has unsupported extension: {logo}")
        prompts = agy_plugin.get("suggestedPrompts", [])
        if prompts and (not isinstance(prompts, list) or len(prompts) > 3):
            errors.append("Antigravity plugin suggestedPrompts must be a list of at most 3 strings")

    # Cross-check versions stay in sync
    versions = {}
    if marketplace and marketplace.get("plugins"):
        v = marketplace["plugins"][0].get("version")
        if v:
            versions["marketplace.json"] = v
    if claude_plugin and claude_plugin.get("version"):
        versions[".claude-plugin/plugin.json"] = claude_plugin["version"]
    if agy_plugin and agy_plugin.get("version"):
        versions["plugin.json"] = agy_plugin["version"]
    if len(set(versions.values())) > 1:
        errors.append(f"Version mismatch across manifests: {versions}")


def validate_frontmatter(skill_dir: Path, skill_md: Path, text: str, errors: list[str]) -> None:
    rel = skill_md.relative_to(ROOT)
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not match:
        errors.append(f"{rel}: Missing or malformed YAML frontmatter (expected LF-delimited '---' block)")
        return

    fm_text, body = match.group(1), match.group(2)
    fields: dict[str, str] = {}
    for line in fm_text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            errors.append(f"{rel}: Invalid frontmatter line (missing ':'): {line[:60]}")
            continue
        key, val = line.split(":", 1)
        fields[key.strip()] = val.strip()

    name = fields.get("name", "")
    if not name:
        errors.append(f"{rel}: Missing frontmatter 'name'")
    else:
        if name != skill_dir.name:
            errors.append(f"{rel}: Frontmatter name {name!r} does not match directory {skill_dir.name!r}")
        if not KEBAB_RE.match(name):
            errors.append(f"{rel}: Frontmatter name {name!r} is not lowercase kebab-case")

    desc = fields.get("description", "")
    if not desc:
        errors.append(f"{rel}: Missing frontmatter 'description'")
    elif desc.startswith('"'):
        try:
            decoded = json.loads(desc)
            if not isinstance(decoded, str) or not decoded.strip():
                errors.append(f"{rel}: Empty quoted description")
        except json.JSONDecodeError as exc:
            errors.append(f"{rel}: Malformed quoted YAML description: {exc}")
    else:
        if ": " in desc:
            errors.append(f"{rel}: Unquoted ': ' inside YAML description (wrap value in double quotes)")
        if " #" in desc:
            errors.append(f"{rel}: Unquoted ' #' inside YAML description (wrap value in double quotes)")
        if desc[0] in ("'", "[", "{", ">", "|", "*", "&", "!"):
            errors.append(f"{rel}: Unquoted YAML special leading char in description: {desc[0]!r}")

    if not re.search(r"^#\s+\S+", body, re.M):
        errors.append(f"{rel}: Missing top-level '# ' Markdown heading")


def validate_markdown_files(known_skills: set[str], errors: list[str]) -> tuple[int, int]:
    md_files: list[Path] = []
    for root, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in (".git", "node_modules", "__pycache__")]
        for fn in sorted(files):
            if fn.endswith(".md"):
                md_files.append(Path(root) / fn)

    total_lines = 0
    for md in md_files:
        rel = md.relative_to(ROOT)
        raw = md.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            errors.append(f"{rel}: Contains UTF-8 BOM")
        if b"\r\n" in raw:
            errors.append(f"{rel}: Contains CRLF line endings (expected LF)")
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"{rel}: Invalid UTF-8 encoding: {exc}")
            continue

        total_lines += text.count("\n") + 1

        # Strip fenced code blocks before checking links and skill references
        stripped = re.sub(r"```.*?```", "", text, flags=re.S)

        for m in LINK_RE.finditer(stripped):
            target = m.group(1).strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean = target.split("#", 1)[0].split("?", 1)[0]
            if not clean:
                continue
            resolved = (md.parent / clean).resolve()
            if not resolved.exists():
                errors.append(f"{rel}: Broken relative link -> {target}")

        check_skill_refs = (md == ROOT / "README.md") or (PLUGIN_DIR in md.parents)
        if check_skill_refs:
            for m in SKILL_REF_RE.finditer(stripped):
                ref = m.group(1)
                if ref not in known_skills:
                    errors.append(f"{rel}: Unknown skill reference `{ref}`")

    return len(md_files), total_lines


def main() -> int:
    errors: list[str] = []

    validate_manifests(errors)

    if not SKILLS_DIR.is_dir():
        errors.append(f"Skills directory not found: {SKILLS_DIR.relative_to(ROOT)}")
        known_skills: set[str] = set()
    else:
        skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
        known_skills = {p.name for p in skill_dirs}
        for sdir in skill_dirs:
            skill_md = sdir / "SKILL.md"
            if not skill_md.is_file():
                errors.append(f"Skill directory missing SKILL.md: {sdir.relative_to(ROOT)}")
                continue
            text = skill_md.read_text(encoding="utf-8")
            validate_frontmatter(sdir, skill_md, text, errors)

    md_count, line_count = validate_markdown_files(known_skills, errors)

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} issue(s)):")
        for err in errors:
            print(f"  [ERROR] {err}")
        return 1

    print(
        f"VALIDATION PASSED: {len(known_skills)} skills, "
        f"{md_count} markdown files, {line_count:,} lines, 0 errors."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
