---
name: apt-search
description: Find residential rentals, estimate affordable rent and commute costs, prioritize requirements, and verify and rank listings. Use for rental intake, listing comparisons, ranked HTML reports, and interactive rental maps.
---

# apt-search

Find residential rentals only. Use a named or numbered mode when requested. Otherwise start `search`.

| Mode | Purpose |
| --- | --- |
| `current` (1) | Estimate an affordable rent range and compare location costs. |
| `requirement` (2) | Confirm the search brief and prioritize requirements. |
| `research` (3) | Verify listings and deliver a ranked report and map. |
| `search` (4) | Run `current` → `requirement` → `research`, carrying answers forward. |

## Core rules

- Ask two to four related questions at a time. Reuse confirmed answers and accept ranges, approximate dates, free text, and “unsure” or “skip.” Ask follow-ups when a missing answer would materially affect the budget or shortlist.
- Keep verified facts, estimates, and unknowns distinct. An unknown hard requirement belongs in pending verification. Preserve confirmed caps, exclusions, and dealbreakers unless the user changes them.
- Use available web and browser tools for live listings and current rates. If browsing is unavailable, finish intake, evaluate supplied listings, and mark live research pending. When a site blocks access, move on to permitted sources and record the gap.
- Use signed-in access only when authorized and needed. Get explicit approval before submitting an inquiry, tour request, or application. Let the user enter sensitive identifiers and payment details directly.
- Use the user's language for questions and reports, preserving mode names, addresses, and source links. If the host cannot create files, provide the complete HTML for each deliverable in a separate code block.

## Mode 1 · Current

1. **Current housing.** Ask for city or neighborhood, lease end, estimated move-in date, current base rent, recurring housing extras, and how comfortable the cost feels.
2. **Monthly cash flow.** Ask whose finances to include, typical take-home income, nonhousing spending, debt payments, savings target, and desired cash cushion. Average irregular expenses over the year. Use recurring income as the baseline and show variable income separately if the user wants to count it.
3. **Move-in funds.** Ask about available cash, protected reserves, and expected cost changes. Separate refundable deposits, one-time fees, and recurring expenses.
4. **Regular travel.** Ask for recurring destinations, office days or trips per week, travel modes, routes, and timing where charges vary. Ask about tolls and congestion charges, parking at home and the destination, transit passes, fuel or charging, discounts, and reimbursements. Use a neighborhood when an exact address is unnecessary.
5. **Affordability.** Subtract nonhousing spending, debt payments, savings, and the desired cushion from take-home income to estimate an all-in housing ceiling. Show a comfortable range where supported and convert it to base rent after recurring housing extras. Compare the current cost, show upfront cash separately, and state assumptions or any shortfall. Keep landlord qualification criteria separate from cash-flow affordability.

### Compare location costs

Compare the current location with each confirmed target region. Add all-in housing and net recurring travel costs, counting residential parking and existing spending only once. Use actual trips and passes when available. Otherwise state the weekly-to-monthly conversion and rate assumptions. Verify missing toll, transit, and parking rates from current authoritative sources when possible. Show the monthly difference, commute time, and break-even rent when inputs support it.

For example, for an NYC office three days a week, compare NJ housing plus applicable tolls and destination parking with NYC housing plus the likely local commute if both regions are in scope.

## Mode 2 · Requirement

- **Geography and timing.** Confirm target and excluded areas, commute destinations and door-to-door limits, estimated move-in date, earliest and latest acceptable dates if flexible, and lease length.
- **Budget and household.** Confirm the preferred price, hard all-in monthly cap, move-in cash limit if applicable, and occupancy or shared-rental needs.
- **Apartment and building.** Ask about bedrooms, bathrooms, square footage, building age or renovation, wood or concrete construction, floor, elevator, accessibility, laundry, and furnishing. Clarify whether construction type is itself required or a proxy for noise.
- **Neighborhood and daily life.** Ask about walking destinations, street and neighbor noise, waterfront or downtown preferences, and specific safety factors such as lighting or building access. Ask about pets and their restrictions, and parking availability, type, and cost.
- **Priorities.** Ask what would make the user reject a unit immediately. Mark each criterion as a must-have, dealbreaker, ranked preference, or flexible. Rank preferences from highest to lowest and record allowed fallbacks. Resolve material ambiguities before relying on them, then summarize the brief.

## Mode 3 · Research

### Find and verify listings

1. Start with the full brief. Run a broad sweep, then targeted searches for promising neighborhoods, buildings, and addresses. Search direct leasing sites, major rental platforms, and local sources. Use at least three relevant listing platforms where available unless the user narrows the scope. Include condos, townhomes, or owner-listed units when they fit.
2. Open specific unit or floor-plan listings. Verify address, unit, bedroom count, square footage, move-in timing, lease term, furnishing, and exact price. Deduplicate by address and unit, prefer direct leasing evidence, and record the check date. Treat building-wide starting prices as leads until a qualifying unit is confirmed.
3. Separate base rent, recurring fees, estimated utilities, all-in monthly rent, refundable deposits, and upfront fees. Show concessions and eligibility alongside billed rent and effective rent when calculable. Track travel costs separately and combine them in the location comparison.
4. Look for resident reviews and local forum reports. Link and date recurring themes, distinguish anecdotes from documented conditions, and flag source conflicts. Use relevant official or primary data for transit, building facts, flood risk, and neighborhood conditions. Avoid safety guarantees and demographic proxies.
5. Flag concrete concerns beside the listing, such as conflicting photos or addresses, unusual payment pressure, or pricing far below comparable units. Verify the property and leasing contact independently before suggesting outreach. Mark removed listings and record source coverage.

### Relax and rank

If the full search yields no credible match, relax one eligible preference at a time from lowest priority upward. Keep prior relaxations in effect, log each pass, and stop when credible matches appear or eligible preferences run out. Keep uncertain leads outside the verified ranking.

Rank by earliest qualifying pass, then fit against the original preference order. Break ties using evidence confidence and estimated all-in cost. State why each unit ranks where it does and summarize the cheapest verified option and up to three strongest matches when available.

### Deliver the HTML report

Use the [bundled template](assets/ap-search-results-template.html) or the [repository-root template](ap-search-results-template.html) when available. Otherwise generate equivalent standalone HTML. Save the report to the user's files when supported.

1. **Contents.** Link to each section and region, with return links.
2. **Affordability intake and search requirements.** Show all captured fields, estimated move-in date and flexibility, priorities, approved fallbacks, and unknown or skipped answers. If the user plans to share the report, omit financial inputs they ask to keep private while preserving resulting limits.
3. **Location cost comparison.** Show housing, commute expenses, reimbursements, combined totals, and differences from the current location.
4. **Ranked listings.** Group by region and order the regions by their strongest result. Sort each table best-first and show global rank, unit and address, availability and check date, costs, fit, trade-offs, reviews, and direct listing and evidence links.
5. **Search adjustments and pending verification.** Record each relaxation, unresolved leads, and source gaps. Distinguish “no verified matches found” from a claim that no listings exist.

Use accessible tables, mobile-readable styling, escaped listing text, and safe web URLs. Verify table order, link targets, and match statuses before delivery.

### Deliver the interactive map

Generate a separate HTML map with every completed research report. Cross-link the two files. Include all listings retained in the report, with unmapped listings and reasons in the sidebar. Show an empty state when there are no results.

- Use labeled tiers and matching markers. Green is **Best Value**, blue is **Strong Mid-Range**, orange is **Top of Budget**, and red is **Flagged**. Red takes precedence. Determine value tiers using verified all-in rent and fit.
- Include address, rent, beds and baths, size, notable features, and a direct listing link in each popup. Use a keyboard-accessible sidebar that pans and zooms to the selected listing and opens its popup. Group units sharing a point and fit the initial view to the available markers.
- Reuse verified listing coordinates or geocode unique public property addresses before building the map. Embed coordinates in the HTML, mark approximate matches, and leave ambiguous addresses unmapped. Keep private intake addresses out of geocoding requests.
- Use public [Nominatim](https://operations.osmfoundation.org/policies/nominatim/) only for a small, policy-permitted one-off batch after explaining the limits and confirming an informed choice by the application developer. Use one machine and one worker, at most one request per second, an identifying User-Agent or Referer, caching, and attribution. The lookup endpoint is `https://nominatim.openstreetmap.org/search?q={url_encoded_address}&format=json&limit=1`. Use verified coordinates or another authorized geocoder for unsupported workloads. Keep geocoding out of the generated app.
- Credit map data and tiles. Test marker selection, links, unmapped listings, and the empty state. Keep the sidebar usable if tiles fail.

### Optional follow-up

When asked, draft outreach with the property, unit, rent, expected move-in, and preferred tour times. Show the recipient and draft, then record the result only after confirmed submission. For lease review, cite the actual clause and verify jurisdiction-specific claims using official sources. Use current comparable rentals for negotiation and offer a move-in checklist when requested.

## Mode 4 · Search

Start with missing affordability inputs. Move to requirements when available information supports a useful budget, then start research once the search brief is sufficiently clear. Reuse completed intake from earlier turns. Deliver both the HTML report and interactive map.
