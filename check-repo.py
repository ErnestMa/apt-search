"""Validate mode files, internal documentation links, and fixture coverage."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
MODES = {
    "current": ("Current mode", "Monthly cash flow", "Compare location costs"),
    "requirement": ("Requirement mode", "Geography and timing", "Priorities"),
    "research": ("Research mode", "Relax and rank", "Deliver the HTML report"),
    "search": ("Search mode", "Current", "Requirement", "Research"),
    "watch": ("Watch mode", "Set up monitoring", "Run each check"),
    "intake": ("Intake mode", "rental intake form", "ChatGPT mobile"),
    "map": ("Map mode", "Confirm the trip", "Deliver the plan"),
    "test": ("Test mode", "NJ and NYC fixture", "Outside move-in window"),
    "compare": ("Compare mode", "Scope and verification", "Compare side by side"),
}


def check():
    errors = []
    index = (ROOT / "SKILL.md").read_text()
    for mode, (heading, *sections) in MODES.items():
        relative = f"modes/mode-{mode}.md"
        path = ROOT / relative
        text = path.read_text() if path.is_file() else ""
        if not text.startswith(f"# {heading}\n") or any(item not in text for item in sections):
            errors.append(f"{relative}: wrong heading or missing required content")
        if f"]({relative})" not in index:
            errors.append(f"SKILL.md: missing {relative}")
    for path in [*ROOT.glob("*.md"), *(ROOT / "modes").glob("*.md"), *(ROOT / "sample").glob("*.md")]:
        for target in re.findall(r"\]\(([^)]+)\)", path.read_text()):
            if not target.startswith(("https://", "http://", "#")):
                if not (path.parent / target.split("#", 1)[0]).is_file():
                    errors.append(f"{path.relative_to(ROOT)}: broken link {target}")
    for suffix in ("html", "md"):
        path = ROOT / "sample" / f"fixture-results.{suffix}"
        text = path.read_text()
        markers = ("Available qualifying units: 2", "Qualifying entries without current availability: 1",
                   "Fixture Building F", "Outside move-in window", "July 15, 2030")
        if any(marker not in text for marker in markers):
            errors.append(f"{path.relative_to(ROOT)}: missing availability fixture")
    return errors


if __name__ == "__main__":
    errors = check()
    if errors:
        sys.exit("\n".join(errors))
    print(f"Passed: {len(MODES)} mode files, internal links, and availability samples.")
