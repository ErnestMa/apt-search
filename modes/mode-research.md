# Research mode

## Find and verify listings

1. Start with the full brief. Run a broad sweep, then targeted searches for promising neighborhoods, buildings, and addresses. Search direct leasing sites, major rental platforms, and local sources. Use at least three relevant listing platforms where available unless the user narrows the scope. Include condos, townhomes, or owner-listed units when they fit.
2. Open specific unit or floor-plan listings. Verify address, unit, bedroom count, square footage, move-in timing, lease term, furnishing, and exact price. Deduplicate by address and unit, prefer direct leasing evidence, and record the check date. Treat building-wide starting prices as leads until a qualifying unit is confirmed.
3. Separate base rent, recurring fees, estimated utilities, all-in monthly rent, refundable deposits, and upfront fees. Show concessions and eligibility alongside billed rent and effective rent when calculable. Track travel costs separately and combine them in the location comparison.
4. Look for resident reviews and local forum reports. Link and date recurring themes, distinguish anecdotes from documented conditions, and flag source conflicts. Use relevant official or primary data for transit, building facts, flood risk, and neighborhood conditions. Avoid safety guarantees and demographic proxies.
5. Flag concrete concerns beside the listing, such as conflicting photos or addresses, unusual payment pressure, or pricing far below comparable units. Verify the property and leasing contact independently before suggesting outreach. Mark removed listings and record source coverage.

## Verify tours and leasing contacts

Check the listing and official leasing page for an upcoming open house, posted tour times, or walkthroughs by appointment. Include the date, local time and time zone, tour format if stated, and booking or RSVP link. Use “by appointment” when scheduling is offered without posted times and “not listed” when no tour information is published. A posted slot is subject to availability.

Provide the verified public leasing office or agent and its published phone number, email, or official contact form. Link to the source and note the date checked. When details cannot be verified, say so and provide the listing link. Report a booking only after explicit approval and confirmed submission.

## Relax and rank

If the full search yields no credible match, relax one eligible preference at a time from lowest priority upward. Keep prior relaxations in effect, log each pass, and stop when credible matches appear or eligible preferences run out. Keep leads with unknown non-availability hard criteria outside the verified tables.

Include every verified qualifying unit found within the stated search scope, even when highlighting only a few top picks. Also include buildings or floor plans in the same regional table when the evidence supports all hard requirements other than availability for the requested window. Rank available units first, then list these entries with a visible status such as **No current availability**, **Waitlist**, or **Outside move-in window**. Record the checked date, the direct availability or waitlist link where available, and the next known opening if published. Use a building or floor-plan row when no specific unit is available. Keep unverified availability distinct from confirmed unavailability, and avoid counting either as an available match. If no available unit fits the full brief, continue the authorized relaxation sequence even when qualifying unavailable properties exist.

Rank by earliest qualifying pass, then fit against the original preference order. Break ties using evidence confidence and estimated all-in cost. State why each unit ranks where it does and summarize the cheapest verified option and up to three strongest matches when available.

## Deliver the HTML report

Use the [HTML report template](../templates/ap-search-results-template.html) when available. Otherwise generate equivalent standalone HTML. Save the report to the user's files when supported.

1. **Contents.** Link to each section and region, with return links.
2. **Affordability intake and search requirements.** Show all captured fields, estimated move-in date and flexibility, priorities, approved fallbacks, and unknown or skipped answers. If the user plans to share the report, omit financial inputs they ask to keep private while preserving resulting limits.
3. **Location cost comparison.** Show housing, commute expenses, reimbursements, combined totals, and differences from the current location.
4. **Ranked listings.** Group by region and order the regions by their strongest result. Show separate counts of available qualifying units and qualifying entries without current availability. Sort each table best-first and show global rank, apartment or building name (use “Not listed” if unpublished), unit and address, availability and check date, costs, fit, trade-offs, reviews, tour availability, public leasing contact or booking link, and direct listing and evidence links.
5. **Search adjustments and pending verification.** Record each relaxation, unresolved leads, and source gaps. Distinguish “no verified matches found” from a claim that no listings exist.

Use accessible tables, mobile-readable styling, escaped listing text, and safe web URLs. Verify table order, link targets, and match statuses before delivery.

## Deliver the interactive map

Generate a separate HTML map with every completed research report. Cross-link the two files. Include all listings retained in the report, with unmapped listings and reasons in the sidebar. Show an empty state when there are no results.

- Use labeled tiers and matching markers. Green is **Best Value**, blue is **Strong Mid-Range**, orange is **Top of Budget**, and red is **Flagged**. Red takes precedence. Determine value tiers using verified all-in rent and fit.
- Include address, rent, beds and baths, size, notable features, and a direct listing link in each popup. Use a keyboard-accessible sidebar that pans and zooms to the selected listing and opens its popup. Group units sharing a point and fit the initial view to the available markers.
- Reuse verified listing coordinates or geocode unique public property addresses before building the map. Embed coordinates in the HTML, mark approximate matches, and leave ambiguous addresses unmapped. Keep private intake addresses out of geocoding requests.
- Use public [Nominatim](https://operations.osmfoundation.org/policies/nominatim/) only for a small, policy-permitted one-off batch after explaining the limits and confirming an informed choice by the application developer. Use one machine and one worker, at most one request per second, an identifying User-Agent or Referer, caching, and attribution. The lookup endpoint is `https://nominatim.openstreetmap.org/search?q={url_encoded_address}&format=json&limit=1`. Use verified coordinates or another authorized geocoder for unsupported workloads. Keep geocoding out of the generated app.
- Credit map data and tiles. Test marker selection, links, unmapped listings, and the empty state. Keep the sidebar usable if tiles fail.

## Optional follow-up

When asked, draft outreach with the property, unit, rent, expected move-in, and preferred tour times. Show the recipient and draft, then record the result only after confirmed submission. For lease review, cite the actual clause and verify jurisdiction-specific claims using official sources. Use current comparable rentals for negotiation and offer a move-in checklist when requested.
