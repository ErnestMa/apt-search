---
name: apt-search
description: Find residential rentals, estimate affordable rent and commute costs, prioritize requirements, and verify and rank listings. Use for rental intake, listing comparisons, ranked HTML reports, and interactive rental maps.
---

# apt-search

Find residential rentals only. For repository-link handoffs, use the multilingual [start guide](START-HERE.md) before defaulting to a mode. Use a named or numbered mode when requested. Otherwise start `search`. Open the selected mode file before running it and apply the [shared core rules](core-rules.md). Keep the mode files alongside this file when installing the skill.

| Mode | Purpose |
| --- | --- |
| [`current`](modes/mode-current.md) (1) | Estimate an affordable rent range and compare location costs. |
| [`requirement`](modes/mode-requirement.md) (2) | Confirm the search brief and prioritize requirements. |
| [`research`](modes/mode-research.md) (3) | Verify listings and deliver a ranked report and map. |
| [`search`](modes/mode-search.md) (4) | Run `current` → `requirement` → `research`, carrying answers forward. |
| [`watch`](modes/mode-watch.md) (5) | Monitor selected rental buildings and report listing changes on a schedule. |
| [`intake`](modes/mode-intake.md) (6) | Open the browser form for affordability, commute, and rental requirements. |
| [`map`](modes/mode-map.md) (7) | Plan an efficient tour route from a starting point around selected apartments and tour windows. |
| [`test`](modes/mode-test.md) (8) | Check all workflows using a fictional NJ and NYC rental scenario. |
| [`compare`](modes/mode-compare.md) (9) | Compare only user-provided rental units or buildings side by side. |
