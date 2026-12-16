# Plot Plan Generator

**Version 4.9.1 Public Edition | Industrial engineering layout and native CAD drafting**

A Python-based engineering toolkit and AI-agent skill for preliminary industrial plot plan development, including petroleum terminals, tank farms, refineries, process plants and utilities. It combines project-specific engineering models, selected safety-rule screening, road geometry, land utilization, native CAD and study validation.

## Capabilities

| Capability | Implementation |
| --- | --- |
| Three-option studies | Common-scope comparison and duplicate-arrangement screening |
| Engineering review | Selected OISD rules, dyke capacity, independent access and documented HOLDs |
| Road geometry | Native tangent junctions, shared corridors and supported link optimization |
| Land utilization | Rear residual land calculated from final geometry, without a default reserve percentage |
| Native CAD | Editable DXF geometry, dimensions, lettering, lineweights, dotted grid and controlled title block |
| Drawing sheets | A-series format recommendations; one complete physical sheet per alternative |
| Study audit | Frozen scope, boundary and exclusions; selected CAD checks and fresh engineering reviews |

The workflow is agent-assisted: a project-specific placement model and native CAD adapter are required for new studies. This is not an autonomous general-purpose layout solver or a statutory approval tool.

## Installation

Extract the release or clone the authorized distribution repository, then run from its root:

```bash
python -m venv .venv
# Activate the virtual environment for your operating system.
python -m pip install -r scripts/requirements.txt
python -m unittest discover -s tests -v
```

Read [AGENTS.md](AGENTS.md), [SKILL.md](SKILL.md) and the [release gate](references/RELEASE_GATE_STANDARD.md) before running a project. A repository URL alone does not execute Python modules.

## Engineering workflow

```mermaid
flowchart TD
  A[Project-specific inputs] --> B[Frozen design basis]
  B --> C[Three alternative engineering models]
  C --> D[Engineering checks and layout refinement]
  D --> E[Native CAD and single-sheet PDF export]
  E --> F[Study audit]
  F --> G[Comparison and independent review]
```

Use approved facility quantities, dimensions, services, tank data, surveyed boundary, exclusions, legal access, and applicable standards. Unknown inputs remain HOLD or explicitly provisional. Safety and mandatory access take precedence over optimization. Do not reuse historical geometry or invent a survey. Railway facilities are included only when specified. The future development percentage is a result of the final layout.

## Try the synthetic examples

The bundled inputs are illustrative engineering/software test fixtures, not actual project records or approved layouts. For an editable paper-space scaffold and a local native road junction:

```bash
python scripts/sheet_template.py examples/a0_reference_scaffold.dxf
python scripts/road_junction.py examples/t_junction_input.json examples/t_junction_demo.dxf
python scripts/drafting_specimen.py examples/drafting_specimen.dxf --scale 1500
```

These are drafting components, not complete terminal designs. Historical terminal demo scripts are diagnostic fixtures and can fail later engineering gates. The legacy schematic renderer is explicitly opt-in and is not a professional CAD deliverable.

## Audit a current-project study

Develop A/B/C with identical user-defined scope and land/exclusion constraints. Execute the engineering modules and a project-specific native CAD exporter, then supply the following files:

```text
frozen_basis.json
deliverables/
  A/engineering_model.json
  A/Option_A.dxf
  A/Option_A.pdf
  B/engineering_model.json
  B/Option_B.dxf
  B/Option_B.pdf
  C/engineering_model.json
  C/Option_C.dxf
  C/Option_C.pdf
```

```bash
python scripts/study.py audit --basis frozen_basis.json --out deliverables
```

The audit produces `study_gate.json`, `comparison.csv` and fresh engineering reviews. It checks selected aspects of completed model/CAD packages; it does not generate placements or approve engineering. See the release gate for scope schema and required checks. An optional external benchmark runner supports separately authorized models and `benchmark_adapter.py`; no private benchmark or survey is included.

## Deliverables

Each study should include three editable DXFs and corresponding single-sheet PDFs; engineering models; facility, tank, containment and selected safety-distance schedules; land and road measurements; an engineering and economic comparison; actual execution logs; and outstanding HOLDs. Report failures independently of drafting quality. Routed quantities, traffic performance and cost estimates require project-specific evidence.

## Repository structure

| Path | Function |
| --- | --- |
| `scripts/study.py` | Study audit and optional external benchmark runner |
| `scripts/oisd_review.py`, `resource_review.py` | Engineering screening |
| `scripts/future_land.py` | Residual land analysis |
| `scripts/block_access.py`, `shared_corridor.py`, `road_economy.py` | Block access and road topology checks |
| `scripts/road_junction.py`, `road_network_integrated.py` | Native road geometry |
| `scripts/sheet_template.py`, `drafting_profile.py` | CAD sheet and drafting controls |
| `scripts/schedule_layout.py`, `controlled_title_block.py`, `grid_profile.py` | Schedules, document control and coordinate grid |
| `scripts/select_sheet.py`, `adaptive_sheet.py` | Sheet recommendations and supported single-sheet workflows |
| `references/` | Engineering and drafting requirements, technical references |
| `examples/`, `tests/` | Synthetic fixtures and regression tests |

## Engineering assurance

Selected OISD checks are not comprehensive rule coverage. Verify current editions, applicability, measurement bases, statutory permissions and owner criteria. General placement optimization, nonorthogonal routing, arbitrary-project CAD export, generic smaller-format sheet assembly, firewater hydraulics, swept paths, grading/drainage, dimension-block interference and cost optimization remain incomplete or require independent evidence. A CAD screen pass does not establish engineering feasibility or approval. All drawings require qualified review before engineering release.

See [public release validation](TEST_RESULTS_V4.9.1.md) and [CHANGELOG.md](CHANGELOG.md).

## References and distribution

Technical citations remain in [SOURCES.md](references/SOURCES.md) and the [resource register](references/PROJECT_RESOURCE_REGISTER.json). Obtain authorized copies of the applicable standards and texts. No proprietary project documents, actual site datasets, or private benchmark geometry are included in this edition.

Public distribution is subject to intellectual property ownership, employer approval where applicable, third-party rights and the terms established by the rights holder. No open-source license is granted by this package. See [PUBLIC_RELEASE.md](PUBLIC_RELEASE.md).
