# V4.9.1 Public Edition validation

## Fresh executable validation

- `python -m unittest discover -s tests -v`: 179 tests passed, including all 176 inherited tests and 3 new public-release screen tests.
- Native A0 scaffold regenerated and audited by the supplied sheet module.
- Native T-junction regenerated and audited by the supplied road geometry module.
- Native drafting specimen regenerated: one native 8,000 mm dimension, no detected standalone text overlaps, no detected paper-space text-to-line collisions, no DXF database errors. Full-sheet visual/plot-driver review remains HOLD.
- All three supplied DXFs were reopened in the public-release screen; no reported database errors/fixes, custom header variables or populated project/hyperlink header fields.
- The embedded OISD rule-library content excluding source metadata was compared against the base release and is unchanged. This does not establish correctness, currency, licensing permission or comprehensive coverage.

See `VALIDATION_TEST_LOG.txt` for actual unit-test output. Run the limited publication screen with `python scripts/public_release_check.py . --denylist <external-private-list>` (omit the optional denylist for generic checks). Keep any project-specific denylist outside the distribution directory.

## Scope and remaining limitations

This release is a sanitization and documentation update. No new current-project study or three-option plot plan was generated. The three drawing components are synthetic and are not facility layouts. No private models or private site adapter were executed or included. The general placement solver, arbitrary-project exporter, independent engineering review, employer clearance and intellectual property permissions remain outstanding. No engineering approval or formal confidentiality certification is asserted.
