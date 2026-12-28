# NJ–NYC fixture map and tour route

**Fictional test data.** This is the static version of the [interactive map](fixture-map.html). The route is schematic. It does not provide live directions or real appointments.

## Listing locations

| Listing | Apartment / building name | Region | Tier or status | Base rent | All-in rent | Unit details | Link |
| --- | --- | --- | --- | --- | --- | --- | --- |
| NJ-A | Fixture Building A | Jersey City, NJ | Green · Best Value | $3,200 | $3,350 | 1 bed, baths unspecified, 735 sq ft, cat permitted, in-unit laundry | [Fixture listing](https://example.invalid/listing/nj-a) |
| NY-B | Fixture Building B | Manhattan, NY | Orange · Top of Budget | $3,400 | $3,500 | 1 bed, baths unspecified, 725 sq ft, cat permitted, in-unit laundry | [Fixture listing](https://example.invalid/listing/ny-b) |
| NJ-C | Fixture Building C | Hoboken, NJ | Pending verification | Unspecified | $3,300 | 1 bed, baths unspecified, 765 sq ft, cat policy unknown | [Fixture listing](https://example.invalid/listing/nj-c) |
| NJ-F | Fixture Building F | Hoboken, NJ | Outside move-in window · July 15, 2030 | Unspecified | $3,400 | 1 bed, baths unspecified, 780 sq ft, cat permitted, in-unit laundry | [Fixture availability](https://example.invalid/listing/nj-f) |

The map legend also uses blue for Strong Mid-Range and red for Flagged. Neither tier is assigned to a listing in this fixture.

## Tour route

**Fictional NJ start → NJ-A in Jersey City → NY-B in Manhattan.** NJ-C is pending verification and NJ-F opens outside the move-in window. Neither has a scheduled stop.

| Order | Arrive (ET) | Visit (ET) | Tour status | Travel to next stop |
| --- | --- | --- | --- | --- |
| Start | Depart at 10:00 a.m. | — | Simulated driving | 20 min |
| 1 · NJ-A | 10:20 a.m. | 10:30–11:00 a.m. | Confirmed in fixture | 35 min |
| 2 · NY-B | 11:35 a.m. | 11:45 a.m.–12:30 p.m. | Open house in fixture | End |

The route includes 55 minutes of simulated driving and a 10-minute arrival buffer at each stop. The alternative 10:45 a.m. tour conflicts with NJ-A and would need another time. No public leasing contacts or booking links are available for these fictional listings.

[Markdown results](fixture-results.md) · [HTML results](fixture-results.html)
