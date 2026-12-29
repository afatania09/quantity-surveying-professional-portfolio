# C02 | Single bathroom renewal — basic QS case

**Status:** worked desktop example v1, 29 December 2026; not a site measurement, tender or client appointment. This is a single-room training scenario set in the context of a real public housing procurement, not an estimate for a specific Guildford/Waverley dwelling.

## Brief and evidence

[B1: Guildford/Waverley council tender, published 5 March 2026, OCID ocds-h6vhtk-06625f](https://www.sell2wales.gov.wales/search/show/search_view.aspx?ID=MAR595031) establishes an actual programme of domestic renewals, associated services, resident protection and tested handover. Its occupied-home requirement motivates the temporary sanitary provision in this example. The notice does not supply the unit-specific quantities, rates or quotations. Do not infer a per-bathroom price from a programme-wide award.

Assumed room: 2.4 x 2.0 x 2.4 m; door 0.8 x 2.0 m; window 0.6 x 0.8 m; bath, WC and basin replaced in existing positions. No layout redesign, heating upgrade or structural alteration. All dimensions, labour hours, installation details and non-retail rates are modelling assumptions.

## Take-off

| Item | Calculation | Quantity |
|---|---|---:|
| Floor, full gross area | 2.4 x 2.0 | 4.80 m² |
| Wall gross | 2(2.4+2.0) x 2.4 | 21.12 m² |
| Door deduction | 0.8 x 2.0 | 1.60 m² |
| Window deduction | 0.6 x 0.8 | 0.48 m² |
| Net wall area | 21.12 - 1.60 - 0.48 | 19.04 m² |
| Wall tile procurement | 19.04 x 1.10 rounded up to 1 m² packs | 21 packs |
| Floor tile procurement | 4.8 x 1.10, rounded up to whole m² allowance | 6 m² |
| Sanitary fittings | bath, basin, WC | 1 each |

Tiling measured geometrically as full walls and floor including areas behind fittings; confirm actual extent, tile layout, pack sizes, opening/reveal deductions and applicable NRM2 section. Procurement quantities differ from measured installation quantities. Substrate condition, service runs and wet-area tanking extent require inspection. This is a resource schedule, not a fully NRM2-compliant BOQ.

## Resource costing

[20-line resource estimate](resource-estimate.csv). The [retail reference log](retail-evidence.csv) distinguishes cached public displayed prices from assumptions. Three material lines use conditional normalization assuming displayed prices include 20% VAT. Neither VAT basis nor current stock/price was confirmed directly; re-price before reliance. All other rates/hours are hypothetical gross paid resource costs excluding VAT, not contractor quotes. Wall tiling labour: 24 h covers 19.04 m² wall + 4.8 m² floor, including laying and grouting, but not substrate preparation; productivity may vary materially with cuts, curing and access. Plumbing/electrical hours include testing; no double count of labour in materials.

| Cost build-up | GBP |
|---|---:|
| Labour | 2,624.00 |
| Materials | 1,467.50 |
| Waste | 160.00 |
| Logistics (delivery, resident protection / temporary WC allowance) | 190.00 |
| Direct works total | 4,441.50 |
| Preliminaries (small site-management allowance) | 200.00 |
| Contractor overhead/profit (12% of direct + preliminaries) | 556.98 |
| Modelled contract before contingency/VAT | 5,198.48 |
| Client reserve (15% of modelled contract) | 779.77 |
| Budget excluding VAT | 5,978.25 |
| Modelled VAT (20% of budget) | 1,195.65 |
| **Indicative owner budget including VAT** | **7,173.90** |

The reserve is client-held, not a guaranteed spend, and the model assumes all amounts become taxable at the stated rate. No claim about the actual VAT treatment of a real contract. Calculations retain decimal precision until display.

| Sensitivity | Labour variation | Risk reserve | Budget including modelled VAT |
|---|---:|---:|---:|
| Low | -15% | 10% | £6,280.10 |
| Base | 0% | 15% | £7,173.90 |
| High | +15% | 25% | £8,458.97 |

Scenarios are deterministic, not confidence percentiles. Does not cover major hidden decay, asbestos removal, new drainage stack, joist replacement, relocation/decant, professional fees, approval fees or changes to hot water system. A temporary WC allowance alone does not demonstrate sufficient actual arrangements.

## Procurement and budget control

Prefer a defined like-for-like scope, site visit, two or three comparable written quotes, fixed pricing for known work and expressly described provisional allowances for concealed defects. Owner verifies tenant continuity arrangements and certification; contractor clarifies inclusions, exclusions, VAT and duration. Price waterproofing, temporary facilities and making good explicitly; do not select on headline sum alone. Identify the contractual mechanism for concealed defects before start. Obtain approval in writing before changes and reconcile final account to agreed sums, completed work and invoices.

## Alternatives and recommendation (training judgement only)

Retain serviceable fittings rather than strip out, if moisture investigation and function allow. Compare the actual saving from retaining fixtures against repair and future disruption, not just purchase price. If inspection shows a failing substrate or concealed leaks, resolve these and revise cost plan before finishes. If vacancy/temporary WC cannot be arranged safely, defer commencement or plan suitable accommodation; avoid leaving occupiers without facilities.

## Evidence gate and competency relevance

Design economics: compare scope/retain versus replace; quantification: auditable quantities and marked-up rates; tendering: scope normalization; project finance: risk reserve and variation tracking. To establish applied experience, record personally measured survey, supplier/contractor quotations, contract instructions, inspections, agreed cost and actual completion evidence with permission. This analysis is AI-assisted learning material; no Level 2/3 claim.

Reproduce from repository root: `python -m models.portfolio_cases`; test via `python -m unittest discover -s tests -v`.
