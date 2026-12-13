# Data record for {{title}}

Use one record per input. Keep credentials and restricted files outside the tracked project.

| Field | Details |
| --- | --- |
| Source and version | [Provider, product, series identifier, stable link and vintage] |
| Access | [Public, subscription or other restrictions. State which derived outputs can be shared.] |
| Sample | [Start and end, universe, timezone, calendar and frequency] |
| Availability | [When each field becomes observable, publication lag and later revisions] |
| Local path | [Project-relative path under data/] |
| Integrity | [File checksum or query fingerprint, expected row count, unique key] |
| Transformations | [Adjustments, currency, returns, missing observations, exclusions and joins] |

## Rebuild the input

[Give the exact query or retrieval steps, expected columns with units, and transformation command. Remove credentials and account-specific paths.]

## Checks before analysis

- [ ] Verify sorted timestamps, unique keys and consistent units.
- [ ] Inspect missing, stale and extreme observations before and after cleaning.
- [ ] Confirm the universe includes instruments that later disappeared, where relevant.
- [ ] Verify each feature was available by its decision time.
- [ ] Record sample counts before and after each exclusion.
