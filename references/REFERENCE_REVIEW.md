# Reference review and delta log
Scope: generalized drafting review; no project drawing, identifier, quantity or approval is distributed.

| Observation | Previous gap | V1.2 action | Verification |
|---|---|---|---|
| A0 with alphanumeric zones, right-side notes/legend/key plan/title, bottom schedules | Generic layout | Native paper scaffold and panel config | Synthetic structural tests; plot review still needed |
| 1:1500; notes dimensions, levels, coordinates in metres | Scale absent; mm display default | Candidate scale, independent display unit profile and dimension style | Known-length synthetic dimension test |
| Plant north, true north, prevailing wind | Single north | Require sourced orientation metadata | Hold/review if unknown; no inferred bearing |
| Irregular land polygon; node table with lengths, reflex angle at I | No executable land schedule | Polygon validation, length/angle/area computation | Synthetic convex/reflex/invalid tests |
| Area chart showing green belt and total plot | No area chart | Area computation and green belt union | Synthetic tests only; no source geometry extraction |
| Main/truck entry and emergency exit | Overly rigid two gates | Approved access arrangement supersedes defaults | Review actual access plan |
| Rounded roads; centreline coordinates; separate berm-width basis | Local road engine only | Preserve local engine; interface graph checker | Synthetic match/mismatch/disconnection tests; no stitching |
| Separate rail tracks, gantry, rack/track, fence, future symbols | Basic layer set | Expanded layers and explicit symbol specification | DXF layer scaffold and ten schematic legend blocks; actual symbol rendering in completed drawing untested |
| Tank schedule with service, class, capacity, size, roof, status count | Generic schedule | Product tank register and count validation | Synthetic unique/status/hold tests |
| Building list, land limits, area chart, key plan | Not mandatory | Sheet panel and QA requirements | Scaffold only; data not populated from source |
| Revision discrepancy between title block and notes | Could transfer approval | Explicit revision/approval rules | Verify revision against controlled transmittal |

Reference values are examples, not general design requirements. No surveyed coordinates or tank data were reconstructed from the PDF. No OISD, swept path, rail turnout design, or construction approval is provided.
