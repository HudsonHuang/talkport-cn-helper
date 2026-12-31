#!/usr/bin/env python3
"""Automated validation and PII-leak prevention checks for talkport-cn-helper."""

from __future__ import annotations

import pathlib
import re
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL_DIR = REPO_ROOT / "skills" / "talkport-cn-helper"
SKILL_MD = SKILL_DIR / "SKILL.md"

ALLOWED_BINARY_RELPATHS = {"assets/booking-success.png"}
BINARY_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".heic", ".pdf"}

ALLOWED_PLACEHOLDER_EMAILS = {"user@example.com", "example@example.com"}
ALLOWED_PLACEHOLDER_LYF = {"LYF0000000", "LYF1234567"}

PATTERNS = {
    "Chinese 18-digit ID number": re.compile(
        r"\b[1-9]\d{5}(?:19|20)\d{2}(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])\d{3}[\dXx]\b"
    ),
    "Chinese mainland mobile number": re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)"),
    "Email address": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    "Leyifan member ID": re.compile(r"\bLYF\d{5,}\b", re.IGNORECASE),
    "Hong Kong 8-digit phone": re.compile(r"(?:\+?852[\s-]?)([5689]\d{7})\b"),
    "Japanese landline phone": re.compile(r"(?<!\d)0[1-9]-?\d{4}-?\d{4}(?!\d)"),
}


def iter_repo_files() -> list[pathlib.Path]:
    files: list[pathlib.Path] = []
    for path in REPO_ROOT.rglob("*"):
        if ".git" in path.parts or "__pycache__" in path.parts:
            continue
        if path.is_file():
            files.append(path)
    return sorted(files)


def check_frontmatter(errors: list[str]) -> None:
    if not SKILL_MD.is_file():
        errors.append(f"Missing required skill file: {SKILL_MD}")
        return
    text = SKILL_MD.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, flags=re.DOTALL)
    if not m:
        errors.append("SKILL.md is missing valid YAML frontmatter delimited by ---")
        return
    fm = m.group(1)
    name_m = re.search(r"^name:\s*([a-z0-9-]+)\s*$", fm, flags=re.MULTILINE)
    if not name_m:
        errors.append("SKILL.md frontmatter missing valid lowercase-hyphenated `name`")
    elif name_m.group(1) != SKILL_DIR.name:
        errors.append(
            f"SKILL.md `name` ({name_m.group(1)}) does not match directory ({SKILL_DIR.name})"
        )
    if not re.search(r"^description:\s*\S+", fm, flags=re.MULTILINE):
        errors.append("SKILL.md frontmatter missing non-empty `description`")


def check_links(errors: list[str]) -> None:
    md_link_re = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    img_src_re = re.compile(r'<img[^>]+src="([^"]+)"')

    for md_file in REPO_ROOT.rglob("*.md"):
        if ".git" in md_file.parts:
            continue
        text = md_file.read_text(encoding="utf-8")
        # Strip fenced code blocks before checking links
        text_no_code = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        targets = md_link_re.findall(text_no_code) + img_src_re.findall(text_no_code)
        for raw_target in targets:
            target = raw_target.strip().split("#")[0]
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (md_file.parent / target).resolve()
            if not resolved.exists():
                rel = md_file.relative_to(REPO_ROOT)
                errors.append(f"Broken relative link in {rel}: {raw_target}")


def check_binaries(errors: list[str]) -> None:
    for path in iter_repo_files():
        rel = path.relative_to(REPO_ROOT).as_posix()
        if path.suffix.lower() in BINARY_EXTENSIONS:
            if rel not in ALLOWED_BINARY_RELPATHS:
                errors.append(f"Unexpected binary/image file in repo (potential PII): {rel}")
            elif path.suffix.lower() == ".png":
                try:
                    from PIL import Image

                    with Image.open(path) as im:
                        if im.info:
                            errors.append(
                                f"PNG metadata must be stripped from {rel}; found keys: {list(im.info.keys())}"
                            )
                except ImportError:
                    pass


def check_pii(errors: list[str]) -> None:
    for path in iter_repo_files():
        if path.suffix.lower() in BINARY_EXTENSIONS:
            continue
        rel = path.relative_to(REPO_ROOT).as_posix()
        text = path.read_text(encoding="utf-8")
        for label, regex in PATTERNS.items():
            for match in regex.finditer(text):
                val = match.group(0)
                if label == "Email address" and val.lower() in ALLOWED_PLACEHOLDER_EMAILS:
                    continue
                if label == "Leyifan member ID" and val.upper() in ALLOWED_PLACEHOLDER_LYF:
                    continue
                if label == "Hong Kong 8-digit phone" and match.group(1) in {
                    "90000000",
                    "80000000",
                }:
                    continue
                errors.append(f"Potential PII ({label}) found in {rel}: {val}")


def main() -> int:
    errors: list[str] = []
    check_frontmatter(errors)
    check_links(errors)
    check_binaries(errors)
    check_pii(errors)

    if errors:
        print("VALIDATION FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("ALL SKILL & PII CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
