"""Dynamic parser for blader/humanizer's SKILL.md and README.md.

Reuses the repository's single source of truth (SKILL.md) at runtime so
pattern metadata, watch-lists, strength classifications, and examples stay
in sync with the upstream skill.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


ROOT_DIR = Path(__file__).resolve().parent.parent
SKILL_PATH = ROOT_DIR / "SKILL.md"
README_PATH = ROOT_DIR / "README.md"


@dataclass
class PatternSpec:
    id: int
    name: str
    category_code: str
    category_title: str
    strength: str  # "strong" | "chatbot_residue" | "weak_alone" | "standard"
    weak_alone: bool
    watch_for: list[str] = field(default_factory=list)
    problem: str = ""
    examples: list[dict[str, str]] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "category_code": self.category_code,
            "category_title": self.category_title,
            "strength": self.strength,
            "weak_alone": self.weak_alone,
            "watch_for": self.watch_for,
            "problem": self.problem,
            "examples": self.examples,
        }


def _clean_watch_item(raw: str) -> str:
    item = raw.strip().strip("`").strip()
    # Remove trailing parenthetical notes like "(figurative; keep technical uses)"
    item = re.sub(r"\s*\([^)]*\)\s*$", "", item).strip()
    item = item.strip('"').strip("'").strip()
    return item


def _parse_watch_for(line: str) -> list[str]:
    """Split a '**Watch for:** ...' line into clean trigger phrases."""
    body = re.sub(r"^\*\*Watch for:\*\*\s*", "", line.strip())
    # Split on semicolons or commas outside parentheses
    tokens = re.split(r"[;,]\s*", body)
    items: list[str] = []
    for tok in tokens:
        cleaned = _clean_watch_item(tok)
        if not cleaned or len(cleaned) < 2:
            continue
        # Skip meta descriptions like "[a list of outlets]"
        if cleaned.startswith("[") and cleaned.endswith("]"):
            continue
        # Expand slash variants like "intricate/intricacies" or "not just, not only"
        if "/" in cleaned and " " not in cleaned:
            for part in cleaned.split("/"):
                part = part.strip()
                if part and len(part) >= 2:
                    items.append(part)
        else:
            items.append(cleaned)
    # Deduplicate preserving order
    seen: set[str] = set()
    unique: list[str] = []
    for it in items:
        low = it.lower()
        if low not in seen:
            seen.add(low)
            unique.append(it)
    return unique


def _extract_examples(block: str) -> list[dict[str, str]]:
    """Extract **Before...** / **After:** blockquote pairs from a pattern section."""
    examples: list[dict[str, str]] = []
    pattern = re.compile(
        r"\*\*Before(?:\s*\(([^)]+)\))?:\*\*\s*\n((?:>.*\n?)+)\s*\n\*\*After:\*\*\s*\n((?:>.*\n?)+)",
        re.MULTILINE,
    )
    for match in pattern.finditer(block):
        label = (match.group(1) or "").strip()
        before = "\n".join(
            re.sub(r"^>\s?", "", ln) for ln in match.group(2).strip().splitlines()
        ).strip()
        after = "\n".join(
            re.sub(r"^>\s?", "", ln) for ln in match.group(3).strip().splitlines()
        ).strip()
        examples.append({"label": label, "before": before, "after": after})
    return examples


def _extract_readme_examples(readme_text: str) -> list[dict[str, str]]:
    """Extract flagship Before/After examples directly from README.md."""
    samples: list[dict[str, str]] = []

    # 1. Hero example ("Shared drafts")
    hero_match = re.search(
        r"\*\*Before:\*\*\s*\n((?:>.*\n?)+)\s*\n\*\*After:\*\*\s*\n((?:>.*\n?)+)",
        readme_text,
    )
    if hero_match:
        before = "\n".join(
            re.sub(r"^>\s?", "", ln) for ln in hero_match.group(1).strip().splitlines()
        ).strip()
        after = "\n".join(
            re.sub(r"^>\s?", "", ln) for ln in hero_match.group(2).strip().splitlines()
        ).strip()
        samples.append(
            {
                "id": "readme-shared-drafts",
                "language": "en",
                "title_en": "README Hero: Shared Drafts Announcement",
                "title_vi": "Mẫu gốc README: Thông báo Shared Drafts",
                "before": before,
                "reference_after": after,
            }
        )

    # 2. Full Lisbon example
    lisbon_match = re.search(
        r"## Full example\s*\n+\*\*Before \(AI-sounding\):\*\*\s*\n((?:>.*\n?)+)\s*\n\*\*After:\*\*\s*\n((?:>.*\n?)+)",
        readme_text,
    )
    if lisbon_match:
        before = "\n".join(
            re.sub(r"^>\s?", "", ln) for ln in lisbon_match.group(1).strip().splitlines()
        ).strip()
        after = "\n".join(
            re.sub(r"^>\s?", "", ln) for ln in lisbon_match.group(2).strip().splitlines()
        ).strip()
        samples.append(
            {
                "id": "readme-lisbon",
                "language": "en",
                "title_en": "README Full Example: Lisbon Travel Essay",
                "title_vi": "Mẫu gốc README: Bài viết du lịch Lisbon",
                "before": before,
                "reference_after": after,
            }
        )

    return samples


class SkillSpec:
    """Parsed representation of blader/humanizer SKILL.md and README.md."""

    def __init__(self, skill_path: Path = SKILL_PATH, readme_path: Path = README_PATH) -> None:
        self.skill_path = skill_path
        self.readme_path = readme_path
        self.raw_skill = ""
        self.version = "4.0.0"
        self.description = ""
        self.categories: list[dict[str, str]] = []
        self.patterns: dict[int, PatternSpec] = {}
        self.readme_examples: list[dict[str, str]] = []
        self.load()

    def load(self) -> None:
        if not self.skill_path.exists():
            raise FileNotFoundError(f"Missing SKILL.md at {self.skill_path}")
        self.raw_skill = self.skill_path.read_text(encoding="utf-8")

        # Parse YAML frontmatter
        fm_match = re.match(r"\A---\s*\n(.*?)\n---\s*\n", self.raw_skill, re.DOTALL)
        if fm_match:
            fm = fm_match.group(1)
            ver_match = re.search(r'version:\s*["\']?([0-9]+\.[0-9]+\.[0-9]+)["\']?', fm)
            if ver_match:
                self.version = ver_match.group(1)
            desc_match = re.search(r"description:\s*\|\s*\n((?:  .*\n)+)", fm + "\n")
            if desc_match:
                self.description = " ".join(desc_match.group(1).split())

        # Parse sections A..F and numbered patterns 1..26
        cat_matches = list(re.finditer(r"(?m)^## ([A-F])\. (.+)$", self.raw_skill))
        self.categories = [
            {"code": m.group(1), "title": m.group(2).strip()} for m in cat_matches
        ]

        # Bound the pattern section before "## When not to act"
        end_bound_match = re.search(r"(?m)^## When not to act\b", self.raw_skill)
        pattern_region_end = end_bound_match.start() if end_bound_match else len(self.raw_skill)

        pat_matches = list(
            re.finditer(r"(?m)^### ([0-9]+)\. (.+)$", self.raw_skill[:pattern_region_end])
        )
        self.patterns = {}
        for idx, m in enumerate(pat_matches):
            pat_id = int(m.group(1))
            pat_name = m.group(2).strip()
            block_start = m.end()
            block_end = (
                pat_matches[idx + 1].start()
                if idx + 1 < len(pat_matches)
                else pattern_region_end
            )
            block = self.raw_skill[block_start:block_end]

            # Find enclosing category
            cat_code = "A"
            cat_title = "Staging instead of stating"
            for cm in cat_matches:
                if cm.start() < m.start():
                    cat_code = cm.group(1)
                    cat_title = cm.group(2).strip()

            weak_alone = bool(re.search(r"\*weak alone\.?\*", block, re.IGNORECASE))
            if pat_id <= 5:
                strength = "strong"
            elif pat_id == 22:
                strength = "chatbot_residue"
            elif weak_alone:
                strength = "weak_alone"
            else:
                strength = "standard"

            watch_for: list[str] = []
            watch_match = re.search(r"(?m)^\*\*Watch for:\*\*.*$", block)
            if watch_match:
                watch_for = _parse_watch_for(watch_match.group(0))

            prob_lines: list[str] = []
            for label in ("Problem", "Rule"):
                pm = re.search(rf"(?m)^\*\*{label}:\*\*\s*(.+)$", block)
                if pm:
                    prob_lines.append(pm.group(1).strip())
            problem = " ".join(prob_lines)

            examples = _extract_examples(block)
            self.patterns[pat_id] = PatternSpec(
                id=pat_id,
                name=pat_name,
                category_code=cat_code,
                category_title=cat_title,
                strength=strength,
                weak_alone=weak_alone,
                watch_for=watch_for,
                problem=problem,
                examples=examples,
            )

        if self.readme_path.exists():
            readme_text = self.readme_path.read_text(encoding="utf-8")
            self.readme_examples = _extract_readme_examples(readme_text)

    def get_system_prompt(self) -> str:
        """Return the SKILL.md body (without YAML frontmatter) for optional LLM mode."""
        return re.sub(r"\A---\s*\n.*?\n---\s*\n", "", self.raw_skill, count=1, flags=re.DOTALL).strip()

    def metadata_dict(self) -> dict[str, Any]:
        return {
            "version": self.version,
            "description": self.description,
            "pattern_count": len(self.patterns),
            "categories": self.categories,
            "patterns": [self.patterns[k].to_dict() for k in sorted(self.patterns)],
            "readme_examples": self.readme_examples,
        }
