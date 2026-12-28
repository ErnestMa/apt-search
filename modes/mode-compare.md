# Compare mode

Compare only the residential rental units or apartment buildings the user supplies. Use the [shared core rules](../core-rules.md). Accept listing URLs, names and addresses, unit numbers, pasted details, or listings selected from a prior report. If nothing was provided, ask for the options. If an identity is ambiguous, ask a focused question or clearly mark it unresolved.

## Scope and verification

- Do not add neighboring buildings, substitute units, or run a new shortlist search. Use the web only to verify or enrich the supplied options. If the user specified an exact unit, keep the comparison at that unit. For a building supplied without a unit, label building-level facts and identify specific verified units only when the user asks for a unit-level comparison within that building. Never quote the building's lowest advertised rent as a specific unit price.
- Reuse confirmed budget, move-in dates, commute patterns, and priorities. If a missing criterion would change the recommendation, ask for it or make the comparison conditional. Keep options in the table when they fail a hard criterion or lack availability and explain the issue.
- Verify exact unit price, lease terms, availability, fees, concessions, floor plan, and tour details where possible. Show source links and dates checked. If the listing is inaccessible, use supplied information and identify estimates, conflicts, and gaps.

## Compare side by side

Use a table with one column per option or one row per option when that is easier to read. Clearly separate the apartment or building name, address and unit, and whether the information is unit-level or building-level. Include comparable facts that matter to the user:

- Compare billed monthly all-in housing costs on the same basis for every option: base rent plus recurring charges and explicitly labeled estimates, excluding one-time costs and concession credits. Show upfront cash separately. Report concession-adjusted effective rent as a separate figure with its lease length, eligibility, and applicable period. If mandatory costs are unknown, label the total incomplete and avoid a definitive price ranking based on it.
- Move-in date, availability status, and lease length.
- Beds, baths, square footage, floor, relevant amenities, pet and parking rules, and known noise or access considerations.
- Commute time and location-dependent monthly costs when locations differ and the user provided a commute. Avoid counting residential parking twice.
- Hard-requirement fit, ranked trade-offs, and confirmed open houses or tour options with verified public leasing contacts when available.

Summarize the best fit for the stated priorities and explain any close decision. If a hard requirement is unknown, make the recommendation conditional. Show the lowest comparable billed monthly cost across all supplied options separately from the lowest among units that are verified available in the move-in window and meet all hard requirements. State why a cheaper option is ineligible or unverified. If no eligible unit or no comparable cost can be verified, say so. With no stated ranking preferences, summarize key differences without inferring a preferred unit. Deliver the comparison in chat by default, or as HTML when the user requests a file. For HTML, use the [comparison template](../templates/apt-search-compare-template.html). Add one column per supplied option, keeping each field aligned across columns. Label missing information and preserve each option, including unavailable options and hard-requirement failures. The default comparison does not create a map, watch, outreach, or booking.
