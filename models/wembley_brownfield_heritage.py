"""C25 2024 planning-based scenario and C26 historic account reconciliation.
Nominal GBP. No market quotes or personal professional experience are represented.
"""
from decimal import Decimal as D, ROUND_HALF_UP

# Planning report 23/1426 para 46, order is cluster, studio.
BLOCKS = {"A": (5,49), "B": (24,76), "C": (0,55),
          "D": (0,45), "E": (163,24), "F": (0,150), "G": (0,168)}


def money(x):
    return x.quantize(D(".01"), rounding=ROUND_HALF_UP)


def nonnegative(x):
    x = D(str(x))
    if not x.is_finite() or x < 0:
        raise ValueError("Expected finite nonnegative value")
    return x


def share(x):
    x = nonnegative(x)
    if x > 1:
        raise ValueError("Expected fraction between 0 and 1")
    return x


def soil_premium(affected_share=".20", depth=".75", density="1.8", rate="180"):
    """Scenario only: excess handling/disposal vs normal earthworks, not
    measured contamination, hazardous waste classification or remediation design.
    """
    affected, depth, density, rate = (share(affected_share), nonnegative(depth),
                                      nonnegative(density), nonnegative(rate))
    if not density:
        raise ValueError("Density must be positive")
    area = D(6000)*affected  # approx 0.6 ha planning site
    volume = area*depth
    tonnes = volume*density
    return dict(area=area, volume=volume, tonnes=tonnes, premium=money(tonnes*rate))


def fifth_way(efficiency=".72", factor="1", risk=".15", affected_share=".20",
              depth=".75", density="1.8", rate="180"):
    e, factor, risk = share(efficiency), nonnegative(factor), share(risk)
    if not e or not factor:
        raise ValueError("Efficiency and rate factor must be positive")
    # Source average room 20.2 m2; assume cluster 13, infer studio from
    # rounded mean (not measured room sizes); source amenity 2.29 m2 per room.
    cluster_area = D(13)
    studio_area = (D(759)*D("20.2")-D(192)*cluster_area)/D(567)
    lines, areas = {}, {}
    for block,(cluster,studio) in BLOCKS.items():
        beds = cluster+studio
        usable = (D(cluster)*cluster_area+D(studio)*studio_area
                  + D(cluster)*D("4.5")+D(beds)*D("2.29"))
        gross = usable/e
        areas[block]=money(gross)
        # full standard PBSA direct rate incl conventional fitout
        lines[block] = money(gross*D(2700)*factor)
    soil = soil_premium(affected_share,depth,density,rate)
    extra = {
        "accessible_increment": D(76)*D(6000), # min ceil(759*.10), no double count
        "industrial": D(1232)*D(1700),
        "cafe": D(100)*D(2200),
        "demolition_allowance": D(400000),
        "specialist_investigation_verification": D(125000),
        "soil_premium": soil["premium"],
        "public_realm_utilities": D(1500000),
        "lower_ground_premium": D(1000)*D(750),
    }
    for key,value in extra.items():
        # independent soil sensitivity parametrised separately
        lines[key] = money(value if key=="soil_premium" else value*factor)
    direct=sum(lines.values(),D(0))
    prelim=money(direct*D(".12"))
    ohp=money((direct+prelim)*D(".08"))
    works=direct+prelim+ohp
    fees=money(works*D(".10"))
    reserve=money((works+fees)*risk)
    total=works+fees+reserve
    return dict(lines=lines,areas=areas,direct=direct,prelim=prelim,ohp=ohp,
                works=works,fees=fees,reserve=reserve,total_ex_vat=total,
                room_area_proxy=money(studio_area),pbsa_area_proxy=sum(areas.values()),
                north_beds=318,south_beds=441,north_pbsa_direct=lines["F"]+lines["G"],
                south_pbsa_direct=sum(lines[k] for k in "ABCDE"),
                per_bed_blended=money(total/D(759)),soil=soil,
                affordable_report_count=379,minimum_50pct=380,nominations_supplement=380,
                identified_contributions=D(107250+208000+50000),
                conditional_initial_carbon=D(299820))


def town_hall_accounts():
    """Actual rounded accounting records, not contractor final account."""
    old, retained, demolish, new = map(D,("10063","8095","1968","4485"))
    transfer, add_2014, committed_2014, add_2015, investment_add = map(D,(
        "828000","26488000","7477000","13396000","3347000"))
    asset_2014=transfer+add_2014
    reclassification=asset_2014+add_2015
    investment=reclassification+investment_add
    final_area=retained+new
    return dict(existing=old,retained=retained,demolish=demolish,new=new,
                final_area=final_area,net_gain=new-demolish,
                planned_places=1070,asset_2014=asset_2014,
                contracted_commitments_2014=committed_2014,
                additions_2015=add_2015,reclassification_2015=reclassification,
                investment_additions_2015=investment_add,investment_2015=investment,
                project_value_report_2014=D(40000000),
                reclassification_per_planned_m2=money(reclassification/final_area),
                investment_per_planned_m2=money(investment/final_area),
                reclassification_per_place=money(reclassification/D(1070)))


def window_package(count="40", repair_rate="1800", replacement_rate="3600", risk=".20"):
    """Illustrative specialist package, not actual window counts or tenders."""
    n, repair, replace, risk = (nonnegative(count),nonnegative(repair_rate),
                                nonnegative(replacement_rate),share(risk))
    if n != n.to_integral_value():
        raise ValueError("Window count must be integral")
    shared=D(30000)  # assumed shared survey/mock-up/protection/access
    def option(rate):
        direct=n*rate+shared
        return money(direct+direct*risk)
    return dict(repair_with_reserve=option(repair),replace_with_reserve=option(replace),
                shared_cost=shared,arithmetic_difference=option(replace)-option(repair))


if __name__ == "__main__":
    for label,x in (
        ("C25 base", fifth_way()),
        ("C25 low", fifth_way(factor=".9",risk=".10",affected_share=".1",depth=".5",rate="100")),
        ("C25 high", fifth_way(factor="1.15",risk=".20",affected_share=".40",depth="1.5",rate="300")),
        ("C26 accounts", town_hall_accounts()),
        ("C26 window package", window_package()),
    ):
        print(label,x)
