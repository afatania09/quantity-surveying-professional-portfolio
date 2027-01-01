"""Desktop cost scenarios for C21/C23/C24. Not quotations or actual costs.
Planning-reported inputs are kept separate from illustrative estimating assumptions.
All monetary values GBP, nominal planning scenario at January 2027, ex VAT.
"""
from decimal import Decimal as D, ROUND_HALF_UP


def money(x):
    return x.quantize(D("0.01"), rounding=ROUND_HALF_UP)


def positive(x):
    x = D(str(x))
    if not x.is_finite() or x <= 0:
        raise ValueError("Expected a positive finite value")
    return x


def fraction(x):
    x = positive(x)
    if x > 1:
        raise ValueError("Fraction must be at most 1")
    return x


def budget(lines, factor="1", risk=".15"):
    factor, risk = positive(factor), fraction(risk)
    lines = {key: money(value * factor) for key, value in lines.items()}
    direct = sum(lines.values(), D(0))
    prelim = money(direct * D(".12"))
    ohp = money((direct + prelim) * D(".08"))
    works = direct + prelim + ohp
    fees = money(works * D(".10"))
    reserve = money((works + fees) * risk)
    return dict(lines=lines, direct=direct, prelim=prelim, ohp=ohp, works=works,
                fees=fees, reserve=reserve, total_ex_vat=works + fees + reserve)


def aparthotel(efficiency=".62", factor="1", risk=".15"):
    # 318 keys, 32 accessible: report paras 12, 15 and 46-55.
    # Midpoints of reported sizes, NOT measured room mix.
    standard, accessible = D(286), D(32)
    area = standard * D("16.1") + accessible * D("28.45")
    hotel = area / fraction(efficiency)
    community = D(220)
    # Normal envelope/core/services; excludes room-specific finish/fittings.
    # 15% of hotel area and 40% community assumed below-ground; premium only.
    basement = hotel * D(".15") + community * D(".40")
    x = budget({
        "hotel_shell_services": hotel * D(2200),
        "standard_room_fitout": standard * D(12000),
        "accessible_room_fitout": accessible * D(18000),
        "community_complete": community * D(2100),
        "basement_increment": basement * D(750),
        "demolition_allowance": D(250000),
        "external_works_allowance": D(300000),
    }, factor, risk)
    return dict(x, hotel_area_proxy=money(hotel), room_area_proxy=area,
                basement_area_proxy=money(basement), rooms=318,
                blended_project_per_key=money(x["total_ex_vat"]/D(318)),
                room_gain=318-226, community_gain_sqm=220-145,
                fixed_proposed_contributions=D(16000+117000),
                conditional_highways_alternative=D(50000),
                conditional_carbon_estimates_arithmetic_only=D("59921.25")*2)


def student(efficiency=".75", factor="1", risk=".15"):
    # Report para 55, para 208: cluster 12.5 m2; kitchen 4.5 m2 per bedroom
    # Applied to cluster bedrooms only; 966 m2 internal communal amenity.
    cluster, studio, accessible = map(D, (414,161,64))
    kitchen = cluster*D("4.5")
    amenity = D(966)
    # Studio sizes chosen within report para 197 ranges: 17-21 and 24-29 m2.
    # No verified overall GIA; exact mix of actual sizes is unknown.
    usable = cluster*D("12.5")+kitchen+studio*D(20)+accessible*D(27)+amenity
    gross = usable/fraction(efficiency)
    x = budget({
        "shell_core_services": gross*D(2250),
        "cluster_room_fitout": cluster*D(8000),
        "studio_fitout": studio*D(13000),
        "accessible_studio_fitout": accessible*D(17000),
        "cluster_kitchen_fitout": cluster*D(2000),
        "communal_amenity_fitout": amenity*D(400),
        "railway_interface_allowance": D(500000),
        "basement_increment": D(1200)*D(800),
        "external_works_allowance": D(600000),
        "fairgate_interface_allowance": D(100000),
    }, factor, risk)
    return dict(x, usable_area_proxy=usable, gia_proxy=money(gross), beds=639,
                kitchen_area=kitchen, accessible_share_pct=money(accessible/D(639)*100),
                project_per_bed=money(x["total_ex_vat"]/D(639)),
                proposed_fixed_contributions=D(3958000+7000+91000+71000))


def olympic(factor="1", risk=".15"):
    # Proposed additional GIA from report Floorspace table. No extra
    # basement area added; measure allocation by use from actual drawings.
    areas = {"residential": D(16474), "new_hotel":D(8951),
             "hotel_extension":D(3406),"retail":D(1062)}
    rates = {"residential": D(2800), "new_hotel":D(2900),
             "hotel_extension":D(3400),"retail":D(1700)}
    lines = {k: areas[k]*rates[k] for k in areas}
    lines.update(office_demolition=D(3560)*D(90),
                 hotel_interface_and_temporary_works=D(1000000),
                 distinct_public_realm_allowance=D(1200000))
    x = budget(lines,factor,risk)
    added=sum(areas.values(),D(0))
    # Illustrative milestones, not actual programme/payment or time periods.
    curve=[money(x["works"]*p) for p in map(D,(".10",".25",".40"))]
    curve.append(x["works"]-sum(curve))
    return dict(x, added_gia=added, retained_gia=D(12529),
                total_gia=added+D(12529), net_gia_gain=added-D(3560),
                works_cost_per_added_m2=money(x["works"]/added),
                new_hotel_direct_per_key=money(x["lines"]["new_hotel"]/D(260)),
                extension_direct_per_key=money(x["lines"]["hotel_extension"]/D(95)),
                proposed_fixed_contributions=D(500000+120000+387500+76230),
                illustrative_works_cashflow=curve)


if __name__ == "__main__":
    for name, f in (("C21",aparthotel),("C23",student),("C24",olympic)):
        print(name, f())
        print("low total",f(factor=".9",risk=".10")["total_ex_vat"])
        print("high total",f(factor="1.15",risk=".20")["total_ex_vat"])
