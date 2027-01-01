"""Ways to put satellites in a 500 km orbit from an airport runway, compared.

R1  subsonic carrier aircraft that releases a winged rocket orbiter
    R1b the same carrier releasing a small winged rocket stage with the orbiter on it
R2  turbojet first stage to Mach 2 to 3
R3  turbojet and ramjet first stage to Mach 4 to 5.5
R4  winged rocket first stage taking off from the runway
    R4a on its rockets alone, R4b climbing on turbojets, rockets lit at Mach 0.7
A   vertical rocket pair, benchmark only: it cannot use an airport

All use the same orbiter rules, the same atmosphere and the same margins.
Everything printed here is calculated. Sources: calc/README.md.

    python compare.py            checks, sizes, airport limits, writes costs_inputs.tsv
    python compare.py payload    payload that fits under the mass limits
    python compare.py edge       R1b alone: every payload, heavier empty masses, sizes
    python compare.py vary       one input changed at a time, and the order of the options
    python compare.py concept    family D, the SR-71 shape wanted by the project (concept.py)
    python compare.py rate       flights needed for hardware to stop dominating (costs.py)
"""
import math
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import airport  # noqa: E402
import masses as M  # noqa: E402
from atmosphere import G0, altitude_for_q  # noqa: E402
from engines import EPS_CH4, ISP_CH4, LBF, PC_CH4, SL_RATIO_CH4, sea_level_ratio  # noqa: E402
from trajectory import RE, boosted_ascent, circular, earth_speed, jet_climb, winged_ascent  # noqa: E402

# ------------------------------------------------------------ orbiter propellants

# Same-method vacuum impulse at area ratio 33 [RE44]: hydrogen 436.5, methane 349,
# kerosene 334.3 s. The flown RS-25 gives 452.3 s at ratio 69 [RE16], 3.6 % more;
# the same gain is applied to methane and kerosene (C).
GAIN = 452.3 / 436.5
PC = 20.6e6                                        # Pa, RS-25 class [RE16]
FUELS = {
    "hydrogen": dict(fuel="LH2", isp=452.3, ratio=6.0, exit=1.0 - 1859.0 / 2279.0),
    "methane": dict(fuel="LCH4", isp=349.0 * GAIN, ratio=3.5,
                    exit=1.0 - sea_level_ratio(349.0 * GAIN, 69.0, PC, 1830.0)),
    "kerosene": dict(fuel="RP1", isp=334.3 * GAIN, ratio=2.6,
                     exit=1.0 - sea_level_ratio(334.3 * GAIN, 69.0, PC, 1780.0)),
}
M.TANK_ORBITER["RP1"] = M.TANK_ORBITER["LOX"]

# Rocket first stages: same study, same area ratio 33 and 16 MPa [RE44]
FIRST = {
    "methane": dict(fuel="LCH4", isp=ISP_CH4, ratio=3.5, sea=SL_RATIO_CH4),
    "kerosene": dict(fuel="RP1", isp=334.3, ratio=2.6,
                     sea=sea_level_ratio(334.3, EPS_CH4, PC_CH4, 1780.0)),
}

ISP_OMS = 314.0             # s, manoeuvring engines [RE13]


def lower(z, z_low):
    """Speed change between a circular orbit at z and the ellipse z_low x z."""
    return circular(z) * (1.0 - math.sqrt(2.0 * (RE + z_low) / (2.0 * RE + z + z_low)))


def manoeuvres(z):
    """m/s: from the 100 km x z ellipse to the circle, return to 50 km, margin 55 (A)."""
    return lower(z, 100e3) + lower(z, 50e3) + 55.0


UNUSED = 0.01               # propellant left in a first stage; S-II stage: 1.5 % [AP2]
TURN = 50e3                 # m, distance lost to turn back, A
CRUISE_V, CRUISE_ISP = 240.0, 3000.0    # m/s and s: between 2 326 and 3 325 s [CC02], A
UNIT_JET = 78400.0 * LBF    # N, one large afterburning turbojet [BT4]


class Case(M.Inputs):
    """Nominal inputs. A variation is a subclass with other values."""
    rot = earth_speed(28.5, 90.0)       # due east from 28.5 degrees
    drag = 1.0                          # multiplies every drag
    thrust_jet = 1.0                    # multiplies jet and ramjet thrust
    isp_rocket = 1.0                    # multiplies rocket impulse
    isp_jet = 1.0                       # multiplies jet and ramjet impulse
    dip, dip_time = 0.30, 15.0          # thrust left at hand-over and duration [CC07]
    ram_fuel = "kerosene"
    stage_fuel = "methane"              # rocket first stages, key of FIRST
    q_sep = 33.5e3                      # Pa at separation [BT2]
    lift_drag = 6.0                     # cruise home, jet stage; 5.9 [BT1]
    landing_dv = 2000.0                 # m/s, vertical landing at sea [LV24]
    apogee = 500e3                      # m, orbit of the mission
    dv_oms = manoeuvres(500e3)
    reserve = 0.01                      # share of 9 000 m/s kept as flight reserve, A
    unused = 0.01                       # propellant left in the orbiter; S-II 1.5 % [AP2]
    machs = (4.0, 4.5, 5.0, 5.5)        # separation of R3, the best one is kept
    # Release from the carrier aircraft: Mach, altitude in m, path angle in rad. Cruise of an
    # airliner, A. The designers of MAKS planned slower: see MAKS_M in concept.py.
    release = (0.82, 9500.0)
    # Fastest separation found in studies of winged reusable first stages, which go
    # from 2.3 to 3.3 km/s [CC14]: beyond, the heat shield relation is not covered.
    sep_max = 3350.0


def variant(**changes):
    return type("Varied", (Case,), changes)


# -------------------------------------------------------------- orbiter sizing

def round2(x):
    """Two significant figures: lets the trajectory results be reused."""
    return float(f"{x:.1e}")


def orbiter_shape(gross, f):
    """Body section and wing area per kg, taken once for a 5 t payload so that the
    flights can be reused for every payload (drag changes little with size)."""
    _, _, _, d, _ = M.orbiter_body(0.85 * gross, 5e3 / M.Inputs.bay_density,
                                   f["ratio"], f["fuel"])
    return round2(0.25 * math.pi * d * d / gross), round2(0.2 / M.WING_LOAD_ORBITER)


def orbiter_payload(gross, share, tw, f, c, payload, pulled=False):
    """Payload of an orbiter of this mass when `share` of it reaches the ellipse,
    its bay and its landing mass being sized for `payload`."""
    isp = f["isp"] * c.isp_rocket
    arrive = gross * share
    prop = gross - arrive
    kept = arrive * (1.0 - math.exp(-c.reserve * 9000.0 / (G0 * isp))) + c.unused * prop
    oms = arrive * (1.0 - math.exp(-c.dv_oms / (G0 * ISP_OMS)))
    parts, area = M.orbiter(prop + kept, oms, payload, tw * G0 * gross, gross, c,
                            ratio=f["ratio"], fuel=f["fuel"], pulled=pulled)
    dry = M.total(parts)
    return arrive - kept - oms - dry, dict(
        parts=parts, area=area, prop=prop + kept, oms=oms, gross=gross, dry=dry, tw=tw,
        fuel=f["fuel"], ratio=f["ratio"], share=share)


def bisect(fun, goal, lo, hi, n=18):
    """Smallest x with fun(x) >= goal, fun growing; None when fun(hi) < goal."""
    if fun(hi) < goal:
        return None
    for _ in range(n):
        mid = math.sqrt(lo * hi)
        if fun(mid) < goal:
            lo = mid
        else:
            hi = mid
    return hi


def orbiter_for(payload, share, tw, f, c, pulled=False, top=2.0e6):
    """Smallest orbiter that carries the payload, or None. pulled: see masses.orbiter."""
    if share <= 0.0:
        return None
    g = bisect(lambda x: orbiter_payload(x, share, tw, f, c, payload, pulled)[0], payload,
               2 * payload, top)
    return None if g is None else orbiter_payload(g, share, tw, f, c, payload, pulled)[1]


def released_orbiter(payload, mach, z, f, c):
    """Lightest orbiter over three thrust levels, released level at Mach and z."""
    top = None
    cda, wing = orbiter_shape(175e3, f)
    for tw in (1.2, 1.4, 1.7):
        share = winged_ascent(mach, round(z, -2), 0.0, tw, f["isp"] * c.isp_rocket, f["exit"],
                              cda, wing, c.rot, c.drag, z_apogee=c.apogee, load=c.pull_load)[0]
        o = orbiter_for(payload, share, tw, f, c, pulled=True)
        if o and (top is None or o["gross"] < top["gross"]):
            top = o
    return top


def fly_home(dry, distance, c, lift_drag):
    """Fuel to cruise back subsonic, Breguet, with 15 % reserve (A)."""
    return 1.15 * dry * (math.exp(distance / (CRUISE_V * CRUISE_ISP * c.isp_jet * lift_drag)) - 1.0)


# ------------------------------------------------------------- the five options

def option(name, payload, orb, stage, gross, burnt, area, span, tw, notes, jets=0, rockets=0,
           sep=0.0, home=0.0):
    """Common record. burnt = first stage propellants in kg by kind."""
    return dict(name=name, payload=payload, orbiter=orb, stage=stage, dry1=M.total(stage),
                gross=gross, burnt=burnt, notes=notes, jets=jets, rockets=rockets, sep=sep,
                home=home, field=airport.check(gross, area, span, tw) if area else None)


CARRIER_LOAD = 575e3 / 845.0            # kg/m2 at take-off [A380]; An-225 707 [AN225]
CARRIER_ASPECT = 79.75 ** 2 / 845.0     # span2 / area [A380]; An-225 8.6 [AN225]


def size_r1(payload, fuel="hydrogen", c=Case):
    """Subsonic carrier: release in airliner cruise, Mach 0.82 at 9.5 km (A). The designers
    of MAKS planned Mach 0.64 to 0.71 near 8 km, climbing [OD040 to OD045]: see concept.py."""
    orb = released_orbiter(payload, c.release[0], c.release[1], FUELS[fuel], c)
    if orb is None:
        return None
    parts, gross, jet_a = M.carrier(orb["gross"], c)
    area = gross / CARRIER_LOAD
    return option("R1", payload, orb, parts, gross, {"Jet A": jet_a}, area * 2.2,
                  math.sqrt(CARRIER_ASPECT * area), 0.24, "area x 2.2 stands for the flaps", jets=6,
                  sep=c.release[0])


def size_r1b(payload, fuel="hydrogen", c=Case):
    """Carrier that releases a winged rocket stage with the orbiter on it. The stage
    glides to the airport: the carrier releases it up range."""
    f, b, top = FUELS[fuel], FIRST[c.stage_fuel], None
    for tw1 in (1.2, 1.5):
        for cut in (0.28, 0.31, 0.35, 0.40, 0.45):
            got = rocket_split(payload, c.release, tw1, cut, 1.0e-4, M.CARRIED_WING, f, c)
            if got is None:
                continue
            orb, sep = got

            def build(w0):
                prop = w0 * (1.0 - cut) * (1.0 + UNUSED)
                dry = 0.12 * w0
                for _ in range(4):
                    parts = M.winged_rocket_stage(
                        w0, prop, b["ratio"], b["fuel"], tw1 * G0 * w0, EPS_CH4, PC_CH4, 9,
                        0.0, 0.0, c, carried=True, landing=dry)
                    dry = M.total(parts)
                return w0 - prop - dry, parts, prop

            w = bisect(lambda x: build(x)[0], orb["gross"], orb["gross"], 20.0 * orb["gross"])
            if w is None or (top and w >= top[0]):
                continue
            top = (w, orb, sep, tw1) + build(w)[1:]
    if top is None:
        return None
    w, orb, sep, tw1, parts, prop = top
    plane, gross, jet_a = M.carrier(w, c)
    area = gross / CARRIER_LOAD
    r = option("R1b", payload, orb, parts, gross,
               dict({"Jet A": jet_a}, **split_first(prop, c)), area * 2.2,
               math.sqrt(CARRIER_ASPECT * area), 0.24,
               f"carrier {M.total(plane)/1000:.0f} t empty carries {w/1000:.0f} t; separation at "
               f"{sep[0]/1000:.0f} km, {sep[1]:.0f} m/s, {(sep[5]+coast_range(sep))/1000+100:.0f} km away",
               jets=6, rockets=9, sep=sep[3], home=sep[5])
    r["carrier"], r["load"], r["sep_state"] = plane, w, sep
    r["dry0"] = M.total(plane)
    return r


def jet_booster(load, mach, tw, ram, c):
    """First stage with turbojets, and ramjets when ram > 0. load = orbiter mass."""
    climb = jet_climb(mach, tw, ram, c.ram_fuel, c.q_sep, c.drag, c.dip,
                      c.dip_time if ram else 0.0, c.thrust_jet, c.isp_jet)
    if climb is None:
        return None
    jp, rf, _, way, worst, where = climb[:6]
    jp /= c.isp_jet

    def build(w0):
        jet, lh2 = jp * w0, 0.0
        if c.ram_fuel == "hydrogen":
            lh2 = rf * w0
        else:
            jet += rf * w0
        home = 0.0
        for _ in range(3):
            ram_thrust = ram * w0 * 70e3        # N per m2, largest value of engines.py near Mach 3
            parts = M.jet_stage(w0, jet + home, lh2, tw * G0 * w0, ram_thrust, c)
            home = fly_home(M.total(parts), way + TURN, c, c.lift_drag)
        return w0 * (1.0 - jp - rf) - M.total(parts) - home, parts, jet + home, lh2, home

    w = bisect(lambda x: build(x)[0], load, load, 20.0 * load)
    if w is None:
        return None
    _, parts, jet, lh2, home = build(w)
    return w, parts, jet, lh2, home, worst, where, way


def size_jet(name, payload, machs, tws, rams, fuel, c):
    """Smallest take-off mass over separation Mach, jet thrust and ramjet area."""
    top = None
    for mach in machs:
        z = altitude_for_q(mach, c.q_sep)
        orb = released_orbiter(payload, mach, z, FUELS[fuel], c)
        if orb is None:
            continue
        for tw in tws:
            for ram in rams:
                b = jet_booster(orb["gross"], mach, tw, ram, c)
                if b is None or (top and b[0] >= top["gross"]):
                    continue
                gross, parts, jet, lh2, home, worst, where, way = b
                area = gross / M.JET_WING_LOAD
                burnt = {"Jet A": jet}
                if lh2:
                    burnt["LH2"] = lh2
                top = option(name, payload, orb, parts, gross, burnt, area,
                             math.sqrt(M.JET_WING["aspect"] * area), tw,
                             f"jets {tw:.2f} of weight, ramjet intake {ram*gross:.0f} m2, "
                             f"least thrust/drag {worst:.2f} at Mach {where:.1f}",
                             jets=math.ceil(tw * G0 * gross / UNIT_JET), sep=mach, home=way)
    return top


def size_r2(payload, fuel="hydrogen", c=Case):
    return size_jet("R2", payload, (2.0, 2.5, 2.9), (0.75, 0.9), (0.0,), fuel, c)


def size_r3(payload, fuel="hydrogen", c=Case):
    return size_jet("R3", payload, c.machs, (0.6, 0.7), (1e-4, 2e-4, 3e-4), fuel, c)




def split_first(prop, c):
    """Oxygen and fuel of a rocket first stage, kg."""
    b = FIRST[c.stage_fuel]
    fuel = prop / (1.0 + b["ratio"])
    return {"LOX": prop - fuel, b["fuel"]: fuel}


def rocket_split(payload, start, tw1, cut, cda, wing, f, c):
    """Lightest orbiter after a rocket first stage that burns down to `cut`."""
    top = None
    cda2, _ = orbiter_shape(100e3, f)
    b = FIRST[c.stage_fuel]
    for tw2 in (0.9, 1.2):
        share, _, sep = boosted_ascent(start, tw1, b["isp"] * c.isp_rocket, 1.0 - b["sea"],
                                       cda, wing, cut, tw2, f["isp"] * c.isp_rocket, f["exit"],
                                       cda2, c.rot, c.drag, z_apogee=c.apogee, load=c.pull_load)
        if sep is None or sep[1] > c.sep_max:
            continue
        o = orbiter_for(payload, share, tw2, f, c)
        if o and (top is None or o["gross"] < top[0]["gross"]):
            top = (o, sep)
    return top


def coast_range(sep):
    """Distance covered after separation before the air slows the stage, flat Earth."""
    return sep[1] ** 2 * math.sin(2.0 * sep[2]) / G0 if sep[2] > 0 else 0.0


def size_r4(payload, fuel="hydrogen", c=Case, jets=False):
    """Winged rocket stage. Without jets it lands at another airport down range."""
    f, top = FUELS[fuel], None
    if jets:
        tj = 0.45
        sub = jet_climb(0.7, tj, 0.0, "kerosene", None, c.drag, 1.0, 0.0, c.thrust_jet, c.isp_jet)
        if sub is None:
            return None
        start, before, jet_share = (0.7, round(sub[6], -2)), 1.0 - sub[0], sub[0] / c.isp_jet
    else:
        tj, jet_share = 0.0, 0.0
        b = FIRST[c.stage_fuel]
        before = math.exp(-115.0 / (G0 * b["isp"] * b["sea"]))     # run to 100 m/s, 15 % lost
        start = (0.3, 0.0)
    for tw1 in (1.2, 1.5):
        for cut in (0.35, 0.40, 0.45, 0.50):
            got = rocket_split(payload, start, tw1, cut, 1.0e-4, round2(1 / M.JET_WING_LOAD), f, c)
            if got is None:
                continue
            orb, sep = got
            b = solve_r4(orb["gross"], before, cut, jet_share, tj, tw1, sep, c, jets)
            if b is None or (top and b[0] >= top["gross"]):
                continue
            gross, parts, prop, jet, way = b
            area = gross / M.JET_WING_LOAD
            burnt = split_first(prop, c)
            if jets:
                burnt["Jet A"] = jet
            top = option("R4b" if jets else "R4a", payload, orb, parts, gross, burnt, area,
                         math.sqrt(M.JET_WING["aspect"] * area), tj if jets else tw1 * before,
                         f"rockets {tw1:.1f} of weight, separation at {sep[0]/1000:.0f} km, "
                         f"{sep[1]:.0f} m/s, lands {way/1000:.0f} km away"
                         + (" and flies back" if jets else ""),
                         jets=math.ceil(tj * G0 * gross / UNIT_JET), rockets=9, sep=sep[3], home=way)
    return top


def solve_r4(load, before, cut, jet_share, tj, tw1, sep, c, jets):
    """Take-off mass of the winged rocket stage for an orbiter of mass load."""
    way = sep[5] + coast_range(sep) + 100e3            # 100 km of glide, A
    b = FIRST[c.stage_fuel]

    def build(w0):
        lit = w0 * before
        prop = lit * (1.0 - cut) * (1.0 + UNUSED) + (0.0 if jets else w0 - lit)
        home = 0.0
        for _ in range(3):
            jet = jet_share * w0 + home
            parts = M.winged_rocket_stage(w0, prop, b["ratio"], b["fuel"], tw1 * G0 * lit,
                                          EPS_CH4, PC_CH4, 9, jet, tj * G0 * w0, c)
            home = fly_home(M.total(parts), way, c, 5.0) if jets else 0.0
        return w0 - prop - jet - M.total(parts), parts, prop, jet

    w = bisect(lambda x: build(x)[0], load, load, 30.0 * load)
    return None if w is None else (w,) + build(w)[1:] + (way,)


def size_a(payload, fuel="hydrogen", c=Case):
    """Benchmark: vertical take-off, first stage landing on its engines at sea."""
    f, b, top = FUELS[fuel], FIRST[c.stage_fuel], None
    for cut in (0.22, 0.25, 0.28, 0.32, 0.36):
        got = rocket_split(payload, None, 1.45, cut, 1.1e-4, 0.0, f, c)
        if got is None:
            continue
        orb, sep = got
        load = orb["gross"]

        def build(w0):
            prop, dry = w0 * (1.0 - cut) * (1.0 + UNUSED), 0.0
            for _ in range(5):
                back = dry * (math.exp(c.landing_dv / (G0 * 0.93 * b["isp"] * c.isp_rocket)) - 1.0)
                d = math.sqrt(w0 / c.stage_load / (0.25 * math.pi))
                parts = M.rocket_stage(prop + back, b["ratio"], b["fuel"], 1.45 * G0 * w0,
                                       EPS_CH4, PC_CH4, 9, d, load, c)
                dry = M.total(parts)
            return w0 - prop - back - dry, parts, prop + back

        w = bisect(lambda x: build(x)[0], load, load, 30.0 * load)
        if w is None:
            continue
        _, parts, prop = build(w)
        if top is None or w < top["gross"]:
            top = option("A", payload, orb, parts, w,
                         split_first(prop, c), 0.0, 0.0, 0.0,
                         f"separation at {sep[0]/1000:.0f} km, {sep[1]:.0f} m/s, lands at sea",
                         rockets=9, sep=sep[3], home=sep[5])
    return top


SIZERS = {"A": size_a, "R1": size_r1, "R1b": size_r1b, "R2": size_r2, "R3": size_r3,
          "R4a": size_r4, "R4b": lambda p, f="hydrogen", c=Case: size_r4(p, f, c, True)}


def dry_sum(r):
    """Dry mass of everything that flies, kg."""
    return r["dry1"] + r["orbiter"]["dry"] + r.get("dry0", 0.0)


def describe(r):
    o = r["orbiter"]
    txt = (f"{r['name']:4s}{r['payload']/1000:6.1f}{r['gross']/1000:8.0f}{r['dry1']/1000:9.0f}"
           f"{o['gross']/1000:9.0f}{o['dry']/1000:8.1f}{dry_sum(r)/1000:8.0f}"
           f"{100*r['payload']/r['gross']:7.2f}{r['sep']:6.1f}")
    if r["field"]:
        a = r["field"]
        txt += f"{a['runway']:8.0f}{a['speed']:5.0f}{a['span']:6.0f}{a['wheels']:5d}  " + \
               ("; ".join(a["limits"]) or "fits")
    return txt


HEAD = ("opt  pay t  gross t  dry 1 t  orb. t  dry 2  dry sum  pay %  Mach"
        "  runway  m/s  span wheels  airport")
NAMES = ("R1", "R1b", "R2", "R3", "R4a", "R4b")
H2 = "hydrogen"


# ----------------------------------------- check on a published air-launched design

def check_air_launch():
    """NASA Point Design 2 [PD2]: 138.3 t released by a 747 at Mach 0.7 and 7.69 km,
    oxygen/kerosene then oxygen/hydrogen, expendable. Payload published: 5.70 t
    (first study) and 6.67 t (second study), 185 km, due east, 28.5 degrees."""
    gross, rot = 305000 * M.LB, earth_speed(28.5, 90.0)
    top = 0.0
    for cut in (0.28, 0.32, 0.36, 0.40):
        for upper in (0.20, 0.23, 0.26, 0.29):          # upper stage with payload / gross
            load = upper * gross
            share = boosted_ascent((0.7, 7690.0), 1.3, 304.0, 0.13, 7.6e-5, 87.0 / gross, cut,
                                   round(3 * 92.5e3 / (G0 * load), 2), 449.0, 0.0, 2e-4, rot,
                                   1.0, 185e3, 185e3)[0]
            one = M.total(M.rocket_stage(gross * (1 - cut), 2.3, "RP1", 1.3 * G0 * gross, 16, 6.8e6,
                                         3, 3.8, load, recovery=False, margin=0.0))
            kit = 0.5 * M.wing(0.4 * gross, 87.0, 3.0, 0.3, 0.1, 30.0, 3.75)   # dropped early
            if gross * cut - one - kit < load or share == 0.0:
                continue
            prop = load * (1.0 - share)
            two = M.total(M.rocket_stage(prop, 5.5, "LH2", 3 * 92.5e3, 84, 4e6, 3, 3.8, 6000.0,
                                         recovery=False, margin=0.0))
            top = max(top, load * share - two - UNUSED * prop - 500.0)   # 500 kg shroud, A
    return top


def check_beta(reserves=False):
    """NASA Beta II [BT1]: 474 t at take-off, 4.54 t to a low polar orbit, Mach 5.5.
    Its dry masses are copied, so this checks flight, engines and fuel only. Its mass
    statement keeps 1.4 t for crew and residuals: no flight reserve as in our rules."""
    kept = {} if reserves else {"reserve": 0.0, "unused": 0.0}
    c = variant(dry_jet=0.80, dry_orbiter=0.89, margin_booster=0.20, margin_orbiter=0.10,
                rot=0.0, machs=(5.5,), dv_oms=150.0, **kept)
    return size_r3(4536.0, "hydrogen", c)


# ----------------------------------------------------------- what must be true

def fits(r, limit):
    return r is not None and r["gross"] <= limit


def needed_structure(name, payload, limit, fuel, changes):
    """Largest structure factor with which the option stays under the mass limit.
    1.0 = the published relations as they are. Below 1: lighter than they say."""
    def ok(k):
        return fits(SIZERS[name](payload, fuel, variant(**dict(changes, structure=k))), limit)
    lo, hi = 0.30, 3.0
    if not ok(lo):
        return None
    if ok(hi):
        return hi
    for _ in range(8):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if ok(mid) else (lo, mid)
    return lo


def largest_payload(name, limit, fuel, changes):
    """Payload in kg, 0 to 20 t, that brings the option to the mass limit."""
    c = variant(**changes)
    lo, hi = 250.0, 20000.0
    if not fits(SIZERS[name](lo, fuel, c), limit):
        return 0.0
    for _ in range(8):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if fits(SIZERS[name](mid, fuel, c), limit) else (lo, mid)
    return lo


def sized(name, payload, fuel, changes):
    if name[0] == "D":
        import concept
        return concept.sized(name, payload, changes["structure"])
    return SIZERS[name](payload, fuel, variant(**changes))


# Orbit of requirements/mission.md, reached from 28.5 degrees of latitude
LOW_ORBIT = {"apogee": 300e3, "dv_oms": manoeuvres(300e3),
             "rot": earth_speed(28.5, math.degrees(math.asin(
                 math.cos(math.radians(53.0)) / math.cos(math.radians(28.5)))))}
VARIATIONS = (
    ("nominal", {}), ("drag +20 %", {"drag": 1.2}), ("drag -20 %", {"drag": 0.8}),
    ("rocket impulse -2 %", {"isp_rocket": 0.98}), ("rocket impulse +2 %", {"isp_rocket": 1.02}),
    ("jet thrust -10 %", {"thrust_jet": 0.9}), ("jet thrust +10 %", {"thrust_jet": 1.1}),
    ("jet impulse -10 %", {"isp_jet": 0.9}), ("jet impulse +10 %", {"isp_jet": 1.1}),
    ("jet thrust/weight 4", {"jet_tw": 4.0}), ("jet thrust/weight 8", {"jet_tw": 8.0}),
    ("hand-over 20 % for 30 s", {"dip": 0.2, "dip_time": 30.0}),
    ("hand-over 80 %", {"dip": 0.8}), ("hydrogen ramjets", {"ram_fuel": "hydrogen"}),
    ("heat shield +40 %", {"tps_orbiter": 20.5, "tps_jet": 10.3, "tps_glider": 14.7}),
    ("heat shield -40 %", {"tps_orbiter": 8.8, "tps_jet": 4.4, "tps_glider": 6.3}),
    ("growth margin 25 %", {"margin_booster": 0.25, "margin_orbiter": 0.25}),
    ("carrier 20 % heavier", {"structure_carrier": 1.2}),
    ("half the flight reserve", {"reserve": 0.005, "unused": 0.005}),
    # +500 m/s: gap with the 9 000 m/s rule of mission-and-architecture.md (README)
    ("orbiter needs 500 m/s more", {"reserve": 0.01 + 500.0 / 9000.0}),
    ("take-off cart", {"trolley": True}), ("polar orbit", {"rot": 0.0}),
    ("300 km, 53 degrees", dict(LOW_ORBIT)),
    ("separation under 2.5 km/s", {"sep_max": 2500.0}),
)

# Dry mass of the published designs divided by the relation (run masses.py):
#   light: NASA Beta II jet stage 0.80 [BT1], Interim HOTOL orbiter 0.64 [IH]
#   heavy: XB-70, which flew, 1.44 [XB], Baikal stage 1.60 [BAI], General Dynamics
#          orbiter 1.47 [HASA]. No light winged rocket stage was found.
COPIES = (
    ("relations as published", {}),
    ("light paper designs", {"dry_jet": 0.80, "dry_orbiter": 0.64}),
    ("heavy orbiter only", {"dry_orbiter": 1.47}),
    ("heavy first stages only", {"dry_jet": 1.44, "dry_stage": 1.60}),
    ("all heavy", {"dry_jet": 1.44, "dry_stage": 1.60, "dry_orbiter": 1.47}),
)


# --------------------------------------------------- file for the cost study

# Names used by costs.py for the propellants it can price
PRICED = {"Jet A": "JP", "LOX": "LOX", "LCH4": "LCH4", "LH2": "LH2", "RP1": "RP1"}
FILE_HEAD = """\
# Written by calc/compare.py, read by calc/costs.py. Masses in kg, all calculated (C).
# vehicle = option, payload, structure factor (1.00 = published mass relations as they are,
# 0.70 = structures 30 % lighter than they say). The orbiter burns hydrogen and the rocket first
# stages methane, unless a fuel ends the name: then both burn that fuel.
# D1, D2, D3 = family D, aircraft with the line of the SR-71 (concept.py). Their last field is
# the level of technology: N0 = published relations, N1 = best parts flown or tested by 2027.
# Their jet engines follow the relations; calc/nacelle.py draws them about twice as heavy.
# The margin is a part of its own. The note tells the carrier aircraft from the rocket stage.
# To set lives, add rows of kind "life" (flights), items: booster, orbiter, rocket engines,
# jet engines. Without them costs.py uses its own three cases. Published design lives: MAKS
# orbiter 100 flights, its RD-701 engine 15 [MAKS].
"""


def stages(r):
    """(stage for costs.py, plain name, parts) of everything that flies."""
    if r["name"] == "D3":
        return [("booster", "jet stage", r["mother"]["parts"]), ("booster", "rocket stage", r["stage"]),
                ("orbiter", "orbiter", r["orbiter"]["parts"])]
    first = "carrier aircraft" if r["name"] == "R1" else \
        "rocket stage" if r["rockets"] else "jet stage"
    out = [("booster", first, r["stage"]), ("orbiter", "orbiter", r["orbiter"]["parts"])]
    return [("booster", "carrier aircraft", r["carrier"])] + out if "carrier" in r else out


def propellants(r):
    """(stage, kind, kg per flight)."""
    o = r["orbiter"]
    fuel = o["prop"] / (1.0 + o["ratio"])
    return [("booster", k, m) for k, m in r["burnt"].items()] \
        + [("orbiter", "LOX", o["prop"] - fuel), ("orbiter", o["fuel"], fuel)]


def label(case):
    name, payload, k, fuel, _ = case
    level = k if isinstance(k, str) else f"{k:.2f}"
    return f"{name}_{payload/1000:g}t_{level}" + ("" if fuel == "hydrogen" else "_" + fuel)


def cost_rows(name, r):
    """Lines of costs_inputs.tsv for one sized option."""
    rows = []

    def add(stage, kind, item, value, unit="kg", note=""):
        rows.append((name, stage, kind, item, f"{value:.0f}", unit, "C", note))

    add("all", "payload", "payload", r["payload"])
    add("all", "count", "take-off mass", r["gross"])
    for stage, plain, parts in stages(r):
        for part, mass in parts.items():
            if mass >= 0.5:
                add(stage, "mass", part, mass, note=plain)
    for stage, kind, mass in propellants(r):
        add(stage, "propellant", PRICED[kind], mass, note=f"{kind} per flight")
    add("orbiter", "unpriced", "storable propellant", r["orbiter"]["oms"], note="orbit change, return")
    if r["jets"]:
        add("booster", "count", "jet engines", r["jets"], "engines", "turbofans of the carrier"
            if r["name"][:2] == "R1" else "349 kN afterburning turbojets [BT4]")
    if r["rockets"]:
        add("booster", "count", "rocket engines", r["rockets"], "engines", "oxygen and methane")
    add("orbiter", "count", "rocket engines", 3, "engines", "oxygen and " + r["orbiter"]["fuel"])
    return rows


# Option, payload, structure factor, orbiter fuel, rocket stage fuel. costs.py prints
# the first in detail.
COST_CASES = (tuple(("R1b", 1000.0 * p, 1.0, H2, "methane") for p in (5, 2, 3, 4, 6, 8, 10))
              + tuple(("R1b", 5e3, 1.0, f, f) for f in ("methane", "kerosene"))
              + tuple(("A", p, 1.0, H2, "methane") for p in (5e3, 10e3))
              + tuple((n, 5e3, 1.0, H2, "methane") for n in ("R1", "R2", "R3", "R4a", "R4b"))
              + tuple((n, 5e3, 0.7, H2, "methane") for n in ("A",) + NAMES)
              + tuple((n, 5e3, lv, H2, "methane") for n in ("D1", "D2", "D3") for lv in ("N0", "N1")))


def write_costs(found):
    """calc/costs_inputs.tsv. found = [(case, result)]."""
    lines = [FILE_HEAD + "\t".join(("vehicle", "stage", "kind", "item", "value", "unit",
                                    "status", "note"))]
    for case, r in found:
        if r is None:
            lines.append(f"# {label(case)}: does not close, no size carries the payload")
        else:
            lines += ["\t".join(row) for row in cost_rows(label(case), r)]
    with open(os.path.join(HERE, "costs_inputs.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")


# ------------------------------------------------------- many cases, many cores

def work(group):
    return [fun(*args) for fun, args in group]


def run(jobs):
    """Same results as a plain loop over (function, arguments), on several cores.
    Jobs that share their flights go to the same core. CALC_WORKERS limits the cores."""
    cores = int(os.environ.get("CALC_WORKERS", min(11, (os.cpu_count() or 2) - 1)))
    groups = {}
    for i, (fun, a) in enumerate(jobs):
        ch = a[3] if len(a) > 3 else {}
        key = (a[0], a[2], ch.get("drag"), ch.get("isp_rocket"), ch.get("rot"), ch.get("sep_max"),
               ch.get("stage_fuel"), ch.get("release")) \
            if ch or len(a) > 3 else (fun.__name__, a)
        groups.setdefault(key, []).append(i)
    order = sorted(groups.values(), key=lambda g: -len(g))
    out = [None] * len(jobs)
    with ProcessPoolExecutor(max_workers=max(1, cores)) as ex:
        for g, res in zip(order, ex.map(work, [[jobs[i] for i in g] for g in order])):
            for i, r in zip(g, res):
                out[i] = r
    return out


def compute(rows):
    """Run lists of jobs, give the results back in the same lists."""
    flat = iter(run([job for row in rows for job in row]))
    return [[next(flat) for _ in row] for row in rows]


def need_job(name, payload, fuel, changes):
    """needed_structure with the mass limit read in the changes."""
    rest = {k: v for k, v in changes.items() if k != "limit"}
    return needed_structure(name, payload, changes["limit"], fuel, rest)


def load_job(name, _, fuel, changes):
    rest = {k: v for k, v in changes.items() if k != "limit"}
    return largest_payload(name, changes["limit"], fuel, rest)


def line(job, payload, fuel, limit, changes):
    """The same question to the six runway options."""
    return [(job, (n, payload, fuel, dict(changes, limit=limit))) for n in NAMES]


# --------------------------------------------------------------------- printing

DAY, REC = airport.MASS_DAILY, airport.MASS_RECORD
FACTORS = (1.0, 0.85, 0.7)
NEED_NOTE = ("\nLargest structure factor that fits under the take-off mass: 1.00 = published"
             " relations as\nthey are; 1.20 = still fits if structures are 20 % heavier;"
             " no = not even at 0.30")


def cell(x):
    return f"{'no':>7}" if x is None else f"{x:7.2f}"


def tons(x):
    return f"{x/1000:7.1f}"


def ranking(row):
    return [NAMES[j] for j in sorted((j for j in range(6) if row[j]), key=lambda j: -row[j])]


def table(title, labels, rows, form=cell):
    print("\n" + title + "\n" + " " * 27 + "".join(f"{n:>7s}" for n in NAMES) + "   order")
    for label, row in zip(labels, rows):
        print(f"{label:27s}" + "".join(form(x) for x in row) + "   " + " > ".join(ranking(row)))


def table_sizes(results, title):
    print("\n" + title + "\n" + HEAD)
    for name, r in zip(("A",) + NAMES, results):
        print(describe(r) + "\n       " + r["notes"] if r else f"{name:4s} does not close")


def table_checks(got, free, kept):
    print("Check on a published air-launched design [PD2], expendable, 138.3 t at release")
    print(f"  payload calculated {got/1000:.1f} t, published 5.70 t and 6.67 t: "
          f"{100*(got/5700-1):+.0f} % and {100*(got/6670-1):+.0f} %")
    print("Check on NASA Beta II [BT1]: runway, separation at Mach 5.5, dry masses copied")
    for label, r in (("its reserves", free), ("our reserves", kept)):
        t, o = r["gross"] / 1000, r["orbiter"]["gross"] / 1000
        print(f"  {label}: take-off {t:.0f} t for 474 published ({100*(t/474-1):+.0f} %), "
              f"orbiter {o:.0f} t for 182 ({100*(o/182.5-1):+.0f} %)")


def main_sizes():
    cases = [(k, p) for k in FACTORS for p in (5e3, 10e3)]
    rows = [[(sized, (n, p, H2, {"structure": k})) for n in ("A",) + NAMES] for k, p in cases]
    steps = [(k, mach) for k in (0.85, 0.7) for mach in Case.machs]
    rows.append([(sized, ("R3", 5e3, H2, {"structure": k, "machs": (mach,)})) for k, mach in steps])
    rows.append([(sized, (n, p, f, {"structure": k, "stage_fuel": g}))
                 for n, p, k, f, g in COST_CASES])
    rows.append([(check_air_launch, ()), (check_beta, (False,)), (check_beta, (True,))])
    got = compute(rows)
    table_checks(*got[-1])
    for (k, p), row in zip(cases, got):
        table_sizes(row, f"Payload {p/1000:.0f} t, hydrogen orbiter, structure factor {k}")
    print("\nR3, 5 t, by separation Mach number: take-off mass, total dry mass in t")
    for (k, mach), r in zip(steps, got[len(cases)]):
        print(f"  structure {k:.2f}, Mach {mach:.1f}"
              + (f"{r['gross']/1000:7.0f}{dry_sum(r)/1000:7.0f}" if r else "     no"))
    write_costs(list(zip(COST_CASES, got[-2])))
    print("\ncosts_inputs.tsv written")


# Orbiter fuel, then fuel of the rocket first stage (the jet stages burn Jet A)
PAIRS = (("hydrogen", "methane"), ("hydrogen", "kerosene"), ("methane", "methane"),
         ("kerosene", "kerosene"))


def main_payload():
    ways = [(k, f, g, lim) for k in FACTORS for f, g in PAIRS for lim in (DAY, REC)]
    rows = [line(load_job, 0.0, f, lim, {"structure": k, "stage_fuel": g}) for k, f, g, lim in ways]
    rows += [line(load_job, 0.0, H2, REC, ch) for _, ch in COPIES]
    sizes = [(lim, p) for lim in (DAY, REC) for p in (2e3, 5e3, 8e3, 10e3, 15e3)]
    rows += [line(need_job, p, H2, lim, {}) for lim, p in sizes]
    got = compute(rows)
    table("Payload in t at the mass limit (0.0 = closes for no payload above 0.25 t)."
          "\nStructure factor, orbiter fuel / rocket stage fuel, take-off mass",
          [f"{k:.2f} {f[:4]}. / {g[:4]}. {lim/1000:.0f} t" for k, f, g, lim in ways], got, tons)
    table("Payload in t at 640 t when the dry masses copy published designs",
          [c[0] for c in COPIES], got[len(ways):], tons)
    print(NEED_NOTE)
    table("By take-off mass and payload, hydrogen orbiter",
          [f"{lim/1000:.0f} t, {p/1000:.0f} t" for lim, p in sizes], got[len(ways) + len(COPIES):])


# Empty mass growth of R1b, one vehicle at a time then together
GROWTH = (("as calculated", {}),) + tuple(
    (f"{name} +{pc} %", {key: 1.0 + pc / 100.0 for key in keys})
    for name, keys in (("carrier", ("structure_carrier",)), ("rocket stage", ("dry_stage",)),
                       ("orbiter", ("dry_orbiter",)),
                       ("all three", ("structure_carrier", "dry_stage", "dry_orbiter")))
    for pc in (10, 20))
TOUCH_CL = 0.7              # lift coefficient of a delta wing at touchdown, A
CRUISE_LD, CRUISE_JET_ISP = 12.0, 6000.0   # loaded carrier and its turbofans, A


def touchdown(mass, area):
    """Speed in m/s, and stopping distance in m at 0.25 g (A)."""
    v = math.sqrt(2.0 * mass * G0 / (airport.RHO_SL * area * TOUCH_CL))
    return v, v * v / (2.0 * airport.BRAKE * G0)


def print_shapes(r):
    """Sizes, landings and carrier fuel of one R1b."""
    o, w = r["orbiter"], r["load"]
    prop = r["burnt"]["LOX"] + r["burnt"]["LCH4"]
    volume = M.ULLAGE * (r["burnt"]["LOX"] / M.RHO["LOX"] + r["burnt"]["LCH4"] / M.RHO["LCH4"])
    d1 = (1.15 * volume / (0.85 * 0.25 * math.pi * 7.0)) ** (1.0 / 3.0)
    _, _, len2, d2, _ = M.orbiter_body(o["prop"], r["payload"] / Case.bay_density)
    area1 = max(r["dry1"] / M.WING_LOAD_ORBITER, M.CARRIED_WING * w)
    print(f"  rocket stage: {7*d1:.0f} m long, {d1:.1f} m wide, wing {area1:.0f} m2, {prop/1000:.0f} t "
          f"of propellant, lands at {r['dry1']/1000:.0f} t and {touchdown(r['dry1'], area1)[0]:.0f} m/s")
    v, stop = touchdown(o["dry"] + r["payload"], o["area"])
    print(f"  orbiter: {len2:.0f} m long, {d2:.1f} m wide, wing {o['area']:.0f} m2, lands with its payload "
          f"at {(o['dry']+r['payload'])/1000:.0f} t and {v:.0f} m/s, stops in {stop:.0f} m")
    way = (r["home"] + coast_range(r["sep_state"])) + 100e3
    leg = lambda m: m * (1.0 - math.exp(-way / (CRUISE_V * CRUISE_JET_ISP * CRUISE_LD)))
    print(f"  carrier: {leg(r['gross'])/1000 + leg(r['gross']-w)/1000:.0f} t of fuel to release "
          f"{way/1000:.0f} km away and come back, {r['burnt']['Jet A']/1000:.0f} t on board")


def main_edge():
    loads = [1000.0 * p for p in (2, 3, 4, 5, 6, 7, 8, 10, 12, 15)]
    rows = [[(sized, ("R1b", p, H2, {"structure": 1.0})) for p in loads]]
    rows += [[(sized, ("R1b", 5e3, H2, ch)), (load_job, ("R1b", 0, H2, dict(ch, limit=DAY))),
              (load_job, ("R1b", 0, H2, dict(ch, limit=REC)))] for _, ch in GROWTH]
    got = compute(rows)
    print("R1b, hydrogen orbiter, published mass relations\n" + HEAD + "; load released, t")
    for p, r in zip(loads, got[0]):
        print(describe(r) + f"; {r['load']/1000:.0f} t" if r else f"{p/1000:.0f} t does not close")
    print("\nSizes for 5 t")
    print_shapes(got[0][loads.index(5e3)])
    print("\nHeavier empty masses: take-off mass with 5 t; payload in t at 575 and 640 t")
    for (name, _), (r, day, rec) in zip(GROWTH, got[1:]):
        print(f"  {name:22s}" + (f"{r['gross']/1000:6.0f}" if r else "    no") + tons(day) + tons(rec))


# Towards the rules of docs/propulsion/mission-and-architecture.md, one by one
LADDER = (("rules of this study", {}), ("300 km, 53 degrees", LOW_ORBIT),
          ("and no flight reserve", {"reserve": 0.0, "unused": 0.0}),
          ("and hydrogen ramjets", {"ram_fuel": "hydrogen"}))


def main_vary():
    rows = [line(need_job, 5e3, f, REC, {"stage_fuel": g}) for f, g in PAIRS]
    rows += [line(need_job, 5e3, H2, REC, ch) for _, ch in VARIATIONS]
    ch, ladder = {}, []
    for _, more in LADDER:
        ch = dict(ch, **more)
        ladder.append(ch)
    rows += [[(sized, ("R3", 10e3, H2, dict(ch, structure=k))) for k in FACTORS] for ch in ladder]
    got = compute(rows)
    print(NEED_NOTE)
    table("5 t and 640 t, by orbiter fuel / rocket stage fuel", [" / ".join(x) for x in PAIRS], got)
    table("5 t and 640 t, hydrogen orbiter, one input changed at a time",
          [v[0] for v in VARIATIONS], got[len(PAIRS):])
    print("\nR3 with 10 t: take-off mass / dry mass in t at structure 1.00, 0.85 and 0.70")
    for (label, _), row in zip(LADDER, got[len(PAIRS) + len(VARIATIONS):]):
        print(f"{label:27s}" + "".join(f"{r['gross']/1000:8.0f} /{dry_sum(r)/1000:4.0f}" if r
                                       else f"{'no':>14}" for r in row))


def flights_until(fun):
    """First number of flights, from 1 to 5 000, where fun turns true."""
    return next((n for n in list(range(1, 200)) + list(range(200, 5001, 20)) if fun(n)), None)


def main_rate():
    """Uses the cost rules of costs.py on costs_inputs.tsv: prices there, masses here."""
    import costs
    fleet = costs.load()[0]
    print("Flights after which hardware costs less per flight than the running costs (upkeep,"
          "\npropellant, staff, insurance, losses): vehicles alone, then vehicles and development."
          "\nThen dollars per kg of payload, without and with development. Prices: costs.py.")
    print(f"{'vehicle':22s}{'case':8s}{'vehicles':>9s}{'with dev.':>10s}"
          + "".join(f"{f'run {n}':>10s}" for n in (200, 1000))
          + "".join(f"{f'all {n}':>10s}" for n in (200, 1000)))
    for v in fleet:
        for c in (costs.LOW, costs.MID, costs.HIGH):
            pick = costs.same(c)

            def run_cost(n):
                item, _ = costs.cost(v, pick, n)
                every = sum(item.values())
                return item["vehicles"], item["development"], every
            n1 = flights_until(lambda k: 2.0 * run_cost(k)[0] < run_cost(k)[2] - run_cost(k)[1])
            n2 = flights_until(lambda k: 2.0 * sum(run_cost(k)[:2]) < run_cost(k)[2])
            a, b = run_cost(200), run_cost(1000)
            print(f"{v.name:22s}{costs.CASE[c]:8s}{n1 or 'never':>9}{n2 or 'never':>10}"
                  + "".join(f"{(x[2]-x[1])/v.payload:10,.0f}" for x in (a, b))
                  + "".join(f"{x[2]/v.payload:10,.0f}" for x in (a, b)))


def main_concept():
    """Family D: see concept.py."""
    import concept
    concept.main()


MODES = {"sizes": main_sizes, "concept": main_concept, "payload": main_payload,
         "edge": main_edge, "vary": main_vary, "rate": main_rate}


if __name__ == "__main__":
    start = time.time()
    MODES[sys.argv[1] if len(sys.argv) > 1 else "sizes"]()
    print(f"\n{time.time()-start:.0f} s")
