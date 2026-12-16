# Multi-parcel marketing-terminal benchmark (v0.1.2)

## Scope
Generalized multi-parcel drafting patterns for approved project inputs. No actual site or document identity is included. The current one-sheet-per-option policy takes precedence.

## Illustrative sheet organization
- Main operating parcel: boundary, storage and utilities, circulation, future land and engineering registers.
- Separate transport parcel if required: approved interfaces, facilities and registers.
- Combined overall plan showing parcels and connecting corridors with clear cross-references. NTS; never measure clearances from this overview. Both detail sheets and overall sheet must derive from one geometry model, not separate manually re-created objects.
- Each sheet: border zones, north arrow, wind rose, legend, notes, hold area, reference documents, key plan, revision history, drawing identity and sheet numbering. Use the actual authorized meteorological dataset for wind rose; do not infer direction or wind speed from reference imagery or a generic location.
- Visible layer hierarchy: boundary, roads, barbed-wire fencing, gates, tanks, dyke boundary, pipe rack, underground pipe and green belt; rail sheet adds rail spurs. Provide color and monochrome plot styles with distinguishable line types; do not treat reference colors as universal standards.
- Verify applicable OISD requirements, road widths, setbacks and licensing zones for each project.

## Required target model extensions (not current executable schema)
1. Project coordinate frame: units, origin/CRS, plant north, true north, transformations, survey source/revision; all parcel and corridor features must share this frame.
2. Multiple polygon parcels, each with stable ID, ordered vertices, verified ownership and licensing status, area source, boundary segments and role. Explicit corridor polygons/centerlines and ownership; do not assume corridor is included in parcel areas. Separate land ownership, licensed/de-licensed zones, operational fencing, green belt, future area and containment polygons.
3. Facility objects: stable ID, parcel ID, parent assembly, phase, service, orientation, real geometry, data source, and nullable design parameters. Tank schedule must distinguish aboveground tanks from underground vessels, service, tag, flash point/class, capacity basis, dimensions, roof/type, count and total capacity. Use approved data, not copied reference values.
4. Networks: rail, road, aboveground/underground piping, drainage and emergency routes with independent geometry and interfaces. Define gates/entry/exit/emergency access, corridor connections, track gauge/radii/turnouts, external interface and swept paths from approved inputs.
5. Sheet manifest: sheet ID, sheet number/count, role (overall/detail), model view extent, rotation, scale or NTS, title, revision, callouts, applicable schedules, legend, notes, holds, key plan. Resolve all sheet references and preserve object IDs across sheets. Generate overview and detail views from model space. Fit at intended plot scale; increase the single-sheet format rather than shrink illegibly.
6. Land schedule: gross parcel area, union of parcels/corridor polygons, overlap/double-counting check, licensed/de-licensed area, future reservation and applicable green belt. Report m2 and acres; bigha only using a verified local conversion factor. Reconcile claimed and computed areas, label missing corridor land HOLD.
7. Clearance evidence: store pair IDs, specific measurement geometry, controlled standard edition and clause/table/cell/note, applicable minimum, measured actual, margin, status, uncertainty, source/revision and drawing annotation ID. Generate focused tables per tank group, fire station and railway interface as well as a consolidated register; deduplicate symmetric checks without removing useful sheet views. N/A means documented non-applicability, not missing data. Missing source or basis -> HOLD. Zero or small positive margin -> review sensitivity to survey, rounding and construction tolerance; do not invent universal extra margin. Keep source-stated historical distances separate from model-computed distances and verified criteria.

## QA gates
- Independent geometry verification for each parcel, overlap/gaps, boundary/corridor interfaces and cross-area clearance as applicable.
- Overall/detail view consistency, unique object identity, stable references, no missing/circular detail callouts, correct sheet count and revision; NTS views explicitly prohibited for measurement.
- Land and tank schedules reconcile without double counting; distinguish local-unit conversion from SI area calculation.
- Licensed status and meteorology require approved source; no automatic inference from layout.
- Confirm applicable OISD requirements against controlled editions and multidisciplinary review. Reference clearance tables are historical examples only. Software test success is not compliance or approval.
- Verify CAD editability, paper-space scale, line hierarchy, text readability, legend match and no clipped/overlapping annotation in color and monochrome prints.

## Implementation status
These are agent context and target acceptance requirements only. The original rectangular-site SVG engine is unchanged. It cannot generate a professional linked multi-sheet CAD package, land-union calculations, wind roses, rail facilities or verified OISD compliance. Report such requests as development scope and never claim unsupported features passed.
