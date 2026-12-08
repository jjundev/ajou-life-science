"""스킬 테스트 공통 경로."""

from __future__ import annotations

from pathlib import Path
import sys

TESTS = Path(__file__).resolve().parent
SKILL = TESTS.parent
SCRIPTS = SKILL / "scripts"
FIXTURES = TESTS / "fixtures"
MINI = FIXTURES / "mini"
TEMPLATE = SKILL / "assets" / "note-template.html"
REVIEW_TEMPLATE = SKILL.parent / "bio-review-pack" / "assets" / "note-template.html"
sys.path.insert(0, str(SCRIPTS))
