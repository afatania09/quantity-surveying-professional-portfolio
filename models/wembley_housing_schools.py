"""Public-source historic contract arithmetic and illustrative housing feasibility.
All monetary amounts GBP; historical sums not inflation-adjusted or VAT-normalised.
No tender/inspection/client instruction is represented.
"""
from decimal import Decimal as D, ROUND_HALF_UP

AREA = D("777.46")  # C18 CIL floorspace, not independently measured NRM GIA
HOMES = D(9)
CIL_2019 = D("276731.58")  # historic indicative sum, not actual liability
# Hypothetical direct GBP per m2 of planning area, not market quotations.
RATES = {
    "substructure": D(260), "frame_upper_floors": D(350),
    "roof": D(140), "envelope_windows_doors": D(360),
    "partitions_finishes": D(300), "fittings": D(145),
    "services": D(420), "external_works": D(125),
}


def cash(value):
    return value.quantize(D(".01"), rounding=ROUND_HALF_UP)


def nonnegative(value):
    x = D(str(value))
    if not x.is_finite() or x < 0:
        raise ValueError("Expected finite nonnegative input")
    return x


def housing(rate_factor="1", remediation="80000", risk=".15"):
    factor, abnormal, risk = map(nonnegative, (rate_factor, remediation, risk))
    if not factor or risk > 1:
        raise ValueError("Invalid factor or risk fraction")
    elements = {k: cash(AREA * r * factor) for k, r in RATES.items()}
    demolition = cash(D(60000) * factor)
    direct = sum(elements.values()) + demolition + abnormal
    prelim = cash(direct * D(".12"))
    ohp = cash((direct + prelim) * D(".10"))
    works = direct + prelim + ohp
    fees = cash(works * D(".10"))
    reserve = cash((works + fees) * risk)
    ex_vat = works + fees + reserve
    return dict(elements=elements, demolition=demolition, remediation=abnormal,
                direct=direct, prelim=prelim, ohp=ohp, works=works,
                fees=fees, reserve=reserve, ex_vat=ex_vat,
                per_home=cash(ex_vat / HOMES),
                per_planning_m2=cash(ex_vat / AREA),
                historic_cil_sensitivity=ex_vat + CIL_2019)


def elsley(completion_cost="150000", available_security="100000"):
    # Two assumed values for a recovery exercise; never actual retention/bond.
    completion, available = map(nonnegative, (completion_cost, available_security))
    pcsa, enabling, stage2, execution = map(D, (
        "260977.50", "413988.74", "6724444.60", "7204089.00"))
    tender_total = pcsa + enabling + stage2
    existing, lost, new = map(D, ("2297.3", "112.6", "2021.9"))
    return dict(pcsa=pcsa, enabling=enabling, tender_stage2=stage2,
                tender_total=tender_total, executed_contract=execution,
                arithmetic_difference=execution-tender_total,
                net_area_gain=new-lost, resulting_area=existing-lost+new,
                tender_per_new_m2=cash(tender_total/new),
                assumed_completion_cost=completion,
                assumed_available_security=available,
                hypothetical_uncovered=max(D(0), completion-available))


def send_school():
    estimate, pcsa, approved_stage2, reported_baseline, final, variation = map(D, (
        "14603569.87", "1655413.08", "22011669.85",
        "21927496.23", "22204085.34", "276589.11"))
    award = estimate + pcsa
    places = D(150)
    return dict(initial_main_estimate=estimate, initial_pcsa=pcsa, initial_award=award,
                approved_2024_stage2=approved_stage2,
                stage2_less_initial_main=approved_stage2-estimate,
                stage2_less_initial_combined=approved_stage2-award,
                reported_2026_combined_baseline=reported_baseline,
                approved_2026_variation=variation,
                approved_2026_combined=final,
                variation_bridge=reported_baseline+variation,
                unlike_scope_gap=reported_baseline-approved_stage2,
                initial_per_place=cash(award/places),
                final_per_place=cash(final/places),
                combined_increase=final-award,
                combined_increase_pct=cash((final-award)/award*100),
                variation_pct=cash(variation/reported_baseline*100))


if __name__ == "__main__":
    for label, case in (("C18 base", housing()), ("C18 low", housing(".9","0",".10")),
                        ("C18 high", housing("1.15","200000",".20")),
                        ("C19", elsley()), ("C20", send_school())):
        print(label, case)
