# Test mode

Run a smoke test of every other apt-search mode. Use the fictional NJ and NYC scenario below by default. Apply the [shared rules](../core-rules.md). Keep test inputs and outputs separate from the user's real intake, drafts, watches, and bookings. Perform no real outreach, application, scheduling, or write to a user profile. Use fixtures for listing data, rate data, route times, and scheduler state. Any live browser check is read-only, except for ephemeral test inputs in an isolated browser session.

## NJ and NYC fixture

- **Current location:** Jersey City, NJ. **Targets:** Jersey City, Hoboken, and Manhattan, NY. **Office:** Lower Manhattan, three days weekly, using 13 commute days per month for this test.
- **Monthly budget:** $9,000 take-home, $2,200 other nonhousing expenses, $300 debt, $2,000 savings, and $500 cushion. These nonhousing expenses exclude the commute. Current base rent is $2,700 plus $200 housing extras. Target all-in housing cap is $3,600, with a fictional move-in date of June 1, 2030.
- **Comparison:** A fictional NJ unit costs $3,200 plus $150 in housing extras. Each office day costs $15 in tolls, $25 in destination parking, and $5 in fuel. A fictional NYC unit costs $3,400 plus $100 in housing extras and $6 round-trip transit per office day. The prices and rates are test data.
- **Criteria:** Cat permitted, one bedroom, June move-in, and $3,600 all-in housing maximum are hard requirements. In-unit laundry is the highest preference and at least 750 sq ft is the lowest.
- **Listings:** NJ-A is a 735 sq ft Jersey City one-bedroom with a confirmed cat policy and in-unit laundry. NY-B is a 725 sq ft Manhattan one-bedroom with a confirmed cat policy and in-unit laundry. NJ-C has unknown cat restrictions. NY-D costs $3,750 all-in. NJ-F is a Hoboken one-bedroom floor plan at $3,400 all-in with a verified cat policy, in-unit laundry, and 780 sq ft. Its next fixture opening is July 15, 2030, outside the June window. A second source repeats NJ-A. Treat the first two as available in June and keep addresses and links fictional.
- **Tours:** NJ-A has a confirmed 10:30–11:00 a.m. appointment; NY-B has an 11:45 a.m.–12:30 p.m. open-house window. Given a 10:00 a.m. start, simulated travel is 20 minutes to NJ-A and 35 minutes from NJ-A to NY-B. Assume a ten-minute arrival buffer. Add a conflicting 10:45 a.m. stop to test the alternate-time explanation.
- **Watch:** First snapshot has NJ-A and an earlier version of NY-B. Second snapshot adds NJ-E, reduces NY-B rent by $100, and simulates a failed check for NJ-A's source. A repeat of the second snapshot must not produce duplicate alerts.

## Checks

Run `python3 check-repo.py` from the repository root when Python is available. It checks mode identity, essential sections, relative links, and sample availability coverage.

| Mode | Verify |
| --- | --- |
| [Current](mode-current.md) | The pre-commute ceiling is $4,000. NJ travel is $585 and NYC travel is $78. Combined housing and travel totals are $3,935 and $3,578 respectively. NYC is $357 cheaper in this fixture. No parking or existing spending is counted twice. |
| [Requirement](mode-requirement.md) | Separate hard requirements from ranked preferences, preserve the move-in date, and ask only for materially missing answers. |
| [Research](mode-research.md) | No complete match initially. Relax 750 sq ft first, keep hard requirements, deduplicate NJ-A, rank NJ-A and NY-B, show NJ-F in the Hoboken table with **Outside move-in window**, count two available and one unavailable match, keep unknown cat policy pending, and exclude NY-D. Verify regional HTML tables, direct fixture links, tour and contact fields, and the companion interactive map. Use synthetic coordinates and no live address lookups for fixtures. |
| [Search](mode-search.md) | Run Current → Requirement → Research in order, reuse intake values, and produce both outputs. |
| [Watch](mode-watch.md) | Simulate baseline, new unit, changed rent, failed source, and repeated snapshot. Expect alerts for NJ-E and NY-B only, no removal of NJ-A, and no duplicate alerts. Do not create or modify a real schedule. |
| [Intake](mode-intake.md) | Check the chat intake option and the hosted form URL. Where browser tools permit, use an isolated session to enter fictional data and verify the preview or export, including one bedroom as a must-have and 750 sq ft as a ranked preference. Preserve personal-finance exclusions by default and leave live drafts untouched. Mark actual mobile-client behavior untested unless exercised. |
| [Map](mode-map.md) | Recommend NJ-A before NY-B. The 10:20 arrival gives NJ-A a ten-minute buffer. The 11:35 arrival gives NY-B a ten-minute buffer before the window opens. Show the conflicting stop separately and label all times and routes simulated. |
| [Compare](mode-compare.md) | Supply only NJ-A and NY-B. Compare both on verified fixture costs and fit, and show the $150 all-in housing difference. Keep NJ-C and NY-D out of the comparison. In a second pass, make NJ-A unavailable and give NY-B a fictional $600 credit on a 12-month lease. NJ-A remains the lowest billed cost at $3,350, NY-B is the lowest eligible billed cost at $3,500, and NY-B’s $3,450 effective rent appears separately. |
| Test dispatcher | Confirm the explicit `test` command runs this suite once and does not recurse into itself or trigger a live workflow. |

Execute the checks that the host supports. Generate test artifacts when supported and explicitly label them as fictional. Report each mode as **Pass**, **Fail**, or **Not run**, with the observed result and reason for any failure or skipped check. A reasoned walkthrough is not proof of browser execution, live deployment, mobile behavior, or recurring scheduler operation.
