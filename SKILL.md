---
name: apt-search
description: Find residential rentals, estimate affordable rent and commute costs, prioritize requirements, and verify and rank listings. Use for rental intake, listing comparisons, ranked HTML reports, and interactive rental maps.
---

# apt-search

Find residential rentals only. Use a named or numbered mode when requested. Otherwise start `search`. Open the selected mode file before running it and apply the shared rules below. Keep the mode files alongside this file when installing the skill.

| Mode | Purpose |
| --- | --- |
| [`current`](mode-current.md) (1) | Estimate an affordable rent range and compare location costs. |
| [`requirement`](mode-requirement.md) (2) | Confirm the search brief and prioritize requirements. |
| [`research`](mode-research.md) (3) | Verify listings and deliver a ranked report and map. |
| [`search`](mode-search.md) (4) | Run `current` → `requirement` → `research`, carrying answers forward. |
| [`watch`](mode-watch.md) (5) | Monitor selected rental buildings and report listing changes on a schedule. |
| [`intake`](mode-intake.md) (6) | Open the browser form for affordability, commute, and rental requirements. |

## Core rules

- Ask two to four related questions at a time. Reuse confirmed answers and accept ranges, approximate dates, free text, and “unsure” or “skip.” Ask follow-ups when a missing answer would materially affect the budget or shortlist.
- Keep verified facts, estimates, and unknowns distinct. An unknown hard requirement belongs in pending verification. Preserve confirmed caps, exclusions, and dealbreakers unless the user changes them.
- Use available web and browser tools for live listings and current rates. If browsing is unavailable, finish intake, evaluate supplied listings, and mark live research pending. When a site blocks access, move on to permitted sources and record the gap.
- Use signed-in access only when authorized and needed. Get explicit approval before submitting an inquiry, tour request, or application. Let the user enter sensitive identifiers and payment details directly.
- Use the user's language for questions and reports, preserving mode names, addresses, and source links. If the host cannot create files, provide the complete HTML for each deliverable in a separate code block.
