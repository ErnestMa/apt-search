# Watch mode

Monitor specific residential rental buildings for new or changed listings. Use this mode when the user requests recurring checks, alerts, or updates for named buildings. The default `search` workflow does not enroll buildings in monitoring.

## Set up monitoring

1. Confirm the building name and city or street address for each target. Reuse selected buildings from a recent search when their identity is clear. Find the official leasing or availability page and add relevant listing sites as secondary sources.
2. Reuse confirmed hard filters. Ask for any missing filters that affect alerts, such as bedrooms, maximum all-in rent, and earliest and latest move-in dates. Without additional filters, watch all units at the selected buildings.
3. Confirm cadence, time and time zone, and any end date. Default to alerts for changes only. Ask about scheduled digests or a rent-change threshold only if useful.
4. Check current availability to establish a baseline. Create or update the recurring check using the host's scheduler when available, and confirm the schedule, buildings, filters, and alert scope. If scheduling or durable state is unavailable, explain the limitation and provide a manual watch configuration. Never claim monitoring is active until creation is confirmed. Check for an existing watch before creating another.

## Run each check

- Check the official availability page first, then relevant secondary sources. Verify the exact unit and terms when possible. Date each observation and record access gaps.
- Store a durable snapshot with building identity, unit number or stable source ID, canonical URL, base and estimated all-in rent, known concessions and fees, move-in date, and status. Deduplicate across sources. Compare against the last successful observation per listing or source. Preserve prior observations when a source is unavailable.
- Report newly listed units, previously seen units that newly meet the filters, and material changes to rent, concessions, or availability for in-scope units. Include the building and unit, previous and current values when applicable, date checked, and a direct link. Explain uncertainty and avoid duplicate alerts for the same update.
- Mark a unit unavailable only on explicit source evidence. When it disappears from a successfully checked source, label it “no longer visible” and retain the last verified details. A failed check says nothing about availability.
- Save updated state only after checking the sources. Skip a no-change alert unless the user requested a digest. Surface repeated access or scheduling failures so the user can adjust the watch.

On request, modify or stop the existing watch and confirm the scheduler applied the change. For a full report or interactive map of the current results, use [Research mode](mode-research.md).
