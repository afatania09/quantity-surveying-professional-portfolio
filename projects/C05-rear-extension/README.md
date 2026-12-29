# C05 | Single-storey rear extension — intermediate QS case

**Status:** desktop feasibility and cost plan, 29 December 2026. Not an actual appointment, tender, design or completed work.

## Sourced brief and planning constraint

Coventry City Council [committee report PA/2021/2400, agenda 25 November 2021](https://edemocracy.coventry.gov.uk/mgConvert2PDF.aspx?ID=51812) records a proposed full-width rear extension to a semi-detached dwelling, depth 4 m, eaves 2.4 m, highest point 3.6 m, mono-pitched roof, one bifold door, two rooflights and two side windows. Officers recommended refusal on neighbour amenity grounds; this is a recommendation, not proof of final decision or any later permission. Obtain the decision notice and approved plans before relying on development rights. The report provides no measured width or detailed construction drawings. For training use a 5 m outside width, with a 3 m alternative depth; neither the proposed alternative nor its planning feasibility is confirmed.

## Take-off and estimate

| Item | Geometric method | 4m depth |
|---|---|---:|
| Gross footprint | 5 x 4 | 20.00 m² |
| Approximate new internal floor | (5 - 2 x 0.30) x (4 - 0.30) | 16.28 m² |
| Three-sided effective trench centreline | (5 - .30) + 2(4 - .15) | 12.40 m |
| Trench excavation | 12.4 x .60 x 1.00 | 7.44 m³ |
| Concrete | 12.4 x .60 x .30 | 2.232 m³ |
| Gross external wall profile | 5 x 2.4 + 2 x 4 x ((2.4+3.6)/2) | 36.00 m² |
| Net wall | gross less (3 x 2.1 door + two 1 x .9 windows) | 27.90 m² |
| Sloping roof (gross) | 5 x sqrt(4²+1.2²) | 20.88 m² |
| Lining proxy | net wall + roof - two .78 x 1.18 rooflights | 46.94 m² |

All wall thickness, foundation dimensions and opening sizes are assumptions. Foundation centreline is a simplified corner-corrected allowance; no design or excavation depth recommendation. Verify the real effective length from drawings. Wall-area proxy is applied to composite work, not exact quantities per leaf; reveal detail, wall junctions, roof overhang and abutment geometry remain unmeasured. Sloping ceiling assumed. Rooflights are extra over gross roof; confirm that no duplicated covering or labour is priced in contractor quotations. Ground-floor composite includes floor formation excavation/disposal distinct from perimeter trenches. No separate disposal swell uplift applied; the rate is stated per in situ m³. Structural support and underground drainage are provisional allowances, subject to design. This is an NRM-informed feasibility schedule, not a fully NRM2-compliant bill. [RICS NRM overview](https://www.rics.org/profession-standards/rics-standards-and-guidance/sector-standards/construction-standards/nrm).

[19 measurement/rate items](measurement-rates.csv) | [priced schedule](priced-schedule.csv). Every composite installed rate is an assumed GBP ex VAT scenario input, not a market tender. The companion [material price checks](material-price-checks.csv) are cached retail material observations, not used as installed rates. Confirm specification, current net price, local labour productivity, delivery, wastage and plant before using any rate professionally.

| Base budget | GBP |
|---|---:|
| Direct work | 33,600.09 |
| Preliminaries (12% direct) | 4,032.01 |
| OH&P (10% direct + preliminaries) | 3,763.21 |
| Modelled works contract | 41,395.31 |
| Client risk allowance (15% works) | 6,209.30 |
| Professional fees (10% works) | 4,139.53 |
| Budget before modelled VAT | 51,744.14 |
| Illustrative VAT (20%) | 10,348.83 |
| Total | **62,092.97** |

Round extended items and each allowance to nearest penny. Risk allowance is held by the client and not guaranteed expenditure; VAT applied to the entire simplified budget for sensitivity only. Excludes new kitchen appliances/furniture, major utility upgrades, abnormal ground conditions, major asbestos removal, separate statutory fees, financing, decant and landscaping beyond local making good. Confirm specific fee scope and tax before pricing.

## Design economics and procurement

| Scenario | Gross footprint | Estimated incl. modelled VAT |
|---|---:|---:|
| 4 m reference, rate/risk baseline | 20 m² | £62,092.97 |
| 3 m sensitivity, same width/height/openings and rates | 15 m² | £54,090.76 |
| 4 m lower rates -10%; risk 10% | 20 m² | £53,648.32 |
| 4 m higher rates +10%; risk 25% | 20 m² | £73,766.44 |

Reducing depth by 25% saves £8,002.21 or 12.9% in this model, since opening, fixed structural, services and logistics assumptions persist. A smaller extension is not necessarily planning-compliant or more valuable; test the actual daylight/outlook, usable layout and permissions. All sensitivity scenarios retain the same eaves and high point, so slope changes; confirm roofing system suitability and redesign, if required. Rates and reserve scenarios are deterministic, not probability percentiles. Before tender obtain measured survey, structural & drainage investigations, planning decision and approved details. Seek comparable contractor returns against one set of drawings, quantities and exclusions; separate identified fixed price, provisional sums and alternatives. Maintain an authorized change log and forecast, verify work before interim valuation. Advise no commitment to the 4 m scheme before statutory route and acceptability reviewed.

## Practical evidence gap

Relevant to design economics, quantification, construction technology, procurement and project finance; record actual measured drawings, rate sources, tender returns and authorized advice with competent supervision to support applied competence. This AI-assisted case is not claimed as client work. Run `python -m models.extension_housing` to replicate results.
