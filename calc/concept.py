"""Family D, the vehicle wanted by the project: as heavy as an Airbus A380, with the line of
the SR-71 and of later fictional hypersonic aircraft.

D1   one vehicle from the runway to orbit and back
D2   an aircraft of this shape releases the orbiter at Mach 4 to 5.5
D2s  the same with a separate scramjet duct, release at Mach 6 to 8
D3   the same aircraft, slower (Mach 2.5 to 4), with a winged rocket stage under the orbiter

Same flight, mass and margin rules as compare.py, where R1b and R3 come from. The take-off
mass is given here and the payload is the result. It may be negative: this is the mass that
is missing. Levels of technology:
  N0  published relations, as in the rest of the study
  N1  for each part, the best figure that flew or passed a test before 2027
  N2  what is still missing after N1, part by part: a distance, not a forecast
The engines are weighed by relation, then with the nacelle drawn in nacelle.py, which is
much heavier. Everything printed here is calculated. Sources: calc/README.md.

    python compare.py concept    sizes, steps, missing mass, returns, equator (this file)
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import airport  # noqa: E402
import compare as C  # noqa: E402
import masses as M  # noqa: E402
from atmosphere import G0, air, altitude_for_q  # noqa: E402
from engines import EPS_CH4, PC_CH4  # noqa: E402
from trajectory import boosted_ascent, earth_speed, jet_climb, winged_ascent  # noqa: E402

N0 = {"aspect": 1.7}                # span2/area of the SR-71 [SR71], S
# Flown or tested before 2027, one step after the other. No gain was found for the heat
# shield (the relation already equals the Shuttle as flown), the turbojets (thrust/weight 5.3
# with the intake here; 5.2 for the J58 of the SR-71 without it), the gear and the on-board
# systems.
STEPS = (
    # composite hydrogen tank of 5.5 m, tested in 2014, 25 to 33 % lighter calculated [N1A]
    ("composite tanks", {"tanks": 0.75}),
    # 787 structure, announced [N1B]; the carrier aircraft is the all-composite Roc [ROC]
    ("composite airframe", {"frame": 0.80, "structure_carrier": 226.8 / 250.0 / M.CARRIER_EMPTY}),
    # mass over thrust: RS-25 flown [N1C], Raptor 3 flown, mass announced [N1D], Merlin 1D [N1E]
    ("rocket engines", {"engine_mass": {"LH2": 3177.0 / 2279e3, "LCH4": 1525.0 / 2452e3,
                                        "RP1": 470.0 / 845e3}}),
    # lift and drag measured on the XB-70 in flight [XBF]
    ("measured drag", {"polar": "flown", "lift_drag": 9.5}),
)
N1 = dict(N0)
for _, more in STEPS:
    N1.update(more)
LEVELS = {"N0": N0, "N1": N1}
OPTIONS = ("D1", "D2", "D2s", "D3", "R1b", "R3")
DAY, REC = airport.MASS_DAILY, airport.MASS_RECORD

JETS = (0.35, 0.45, 0.6, 0.75, 0.9) # turbojet thrust / take-off weight
RAMS = (1e-4, 2e-4, 3e-4)           # ramjet intake, m2 per kg at take-off
SCRAMS = (1e-4, 2e-4, 3e-4)         # scramjet intake, same unit
CUTS = (0.35, 0.40, 0.45, 0.50, 0.55, 0.60)     # mass left when the rocket stage stops
LEAVE = (2.5, 3.0, 3.5, 4.0)        # Mach number at the release of D3

# Engine with three propellants, RD-701, never flown [RD701]. First way: 388.4 kg/s of
# oxygen, 73.7 of kerosene, 29.5 of hydrogen, 415 s (330 at sea level). Second way: 148.5
# and 24.7 kg/s of hydrogen, 460 s, 785 kN for 1 960. Two chambers, 4 003 kN, 3 990 kg.
THREE = dict(one=(388.4, 73.7, 29.5), two=(148.5, 0.0, 24.7), isp=(415.0, 460.0),
             exit=1.0 - 330.0 / 415.0, drop=785.0 / 1960.0, mass=3990.0 / 4003e3)
SWITCH = (0.40, 0.50, 0.60, 0.70)   # mass left when it changes its way of running


# ------------------------------------------------------------- orbiter alone

def loaded(gross, share, tw, f, c, pulled):
    """Payload carried by an orbiter of this mass, the bay being sized for it, and the
    orbiter. Negative when the vehicle alone is too heavy; the bay is then empty."""
    if share <= 0.0:
        return -1e9, None
    p = 0.0
    for _ in range(25):
        new, o = C.orbiter_payload(gross, share, tw, f, c, max(p, 0.0), pulled)
        new = 0.5 * (new + p) if p else new
        if abs(new - p) < 1.0:
            break
        p = new
    return new, o


def mixture(left, share):
    """Fuel data of the three-propellant engine changing at `left`, for a flight that ends
    at `share` of the initial mass. Kerosene and hydrogen are one fuel of mean density."""
    flows = [[x / sum(THREE[w]) for x in THREE[w]] for w in ("one", "two")]
    ox, rp, h2 = (flows[0][i] * (1.0 - left) + flows[1][i] * (left - share) for i in range(3))
    v_rp, v_h2 = rp / M.RHO["RP1"], h2 / M.RHO["LH2"]
    M.RHO["MIX"] = (rp + h2) / (v_rp + v_h2)
    M.TANK_ORBITER["MIX"] = (M.TANK_ORBITER["LOX"] * v_rp + M.TANK_ORBITER["LH2"] * v_h2) \
        / (v_rp + v_h2)
    return dict(fuel="MIX", isp=THREE["isp"][1], ratio=ox / (rp + h2))


def released(load, mach, z, c, gamma=0.0):
    """Best payload of an orbiter of this mass released in flight, and the orbiter."""
    f, top = C.FUELS["hydrogen"], (-1e9, None)
    cda, wing = C.orbiter_shape(175e3, f)
    flight = dict(z_apogee=c.apogee, load=c.pull_load)
    if getattr(c, "three", False):
        c = type("Three", (c,), {"engine_mass": dict(c.engine_mass, MIX=THREE["mass"])})
        for tw in (1.2, 1.5):
            for left in SWITCH:
                share = winged_ascent(mach, z, gamma, tw, THREE["isp"][0] * c.isp_rocket,
                                      THREE["exit"], cda, wing, c.rot, c.drag,
                                      second=(left, tw * THREE["drop"],
                                              THREE["isp"][1] * c.isp_rocket), **flight)[0]
                if share > 0.0:
                    top = max(top, loaded(load, share, tw, mixture(left, share), c, True),
                              key=lambda x: x[0])
        return top
    for tw in (1.2, 1.4, 1.7):
        share = winged_ascent(mach, z, gamma, tw, f["isp"] * c.isp_rocket, f["exit"], cda, wing,
                              c.rot, c.drag, **flight)[0]
        top = max(top, loaded(load, share, tw, f, c, True), key=lambda x: x[0])
    return top


# ---------------------------------------------------- aircraft of the SR-71 shape

def warm(c):
    """The same inputs, with the airframe factor of the hot aircraft when it has its own."""
    hot = getattr(c, "frame_hot", None)
    return c if hot is None else type("Warm", (c,), {"frame": hot})


def mother(gross, mach, tw, ram, scram, c, fuel):
    """Aircraft of this take-off mass: load it can release, and its description."""
    climb = jet_climb(mach, tw, ram, fuel, c.q_sep, c.drag, c.dip, c.dip_time if ram else 0.0,
                      c.thrust_jet, c.isp_jet, scram, getattr(c, "polar", "paper"),
                      getattr(c, "scram_gain", 1.0), getattr(c, "on_back", 1.3))
    if climb is None or climb[4] < getattr(c, "least", 0.0):
        return None
    jp, rf, _, way, worst, where, _, sf = climb
    jet = (jp / c.isp_jet + (0.0 if fuel == "hydrogen" else rf)) * gross
    lh2 = ((rf if fuel == "hydrogen" else 0.0) + sf) * gross
    home = 0.0
    for _ in range(3):
        parts = M.jet_stage(gross, jet + home, lh2, tw * G0 * gross, ram * gross * 70e3, warm(c),
                            scram * gross)
        home = 0.0 if getattr(c, "land_away", False) else \
            C.fly_home(M.total(parts), way + C.TURN, c, c.lift_drag)
    return gross - jet - lh2 - M.total(parts) - home, dict(
        parts=parts, jet=jet + home, lh2=lh2, home=home, worst=worst, where=where, way=way,
        tw=tw, ram=ram * gross, scram=scram * gross, fuel=fuel, mach=mach,
        length=M.jet_body(gross, jet + home, lh2)[0])


def best_mother(gross, mach, c, scrams=(0.0,)):
    """Heaviest load over the jet thrust, the intakes and the ramjet fuel."""
    top = None
    if getattr(c, "engine_set", None):          # engines drawn in nacelle.py, hydrogen duct
        tw, ram = c.engine_set
        return mother(gross, mach, tw, ram if mach > 3.0 else 0.0, 0.0, c,
                      "hydrogen" if mach > 3.0 else "kerosene")
    fuels = getattr(c, "ram_fuels", ("kerosene", "hydrogen"))
    for tw in JETS:
        for ram in RAMS if mach > 3.0 else (0.0,):
            for fuel in fuels if ram else fuels[:1]:
                for scram in scrams:
                    got = mother(gross, mach, tw, ram, scram, c, fuel)
                    if got and (top is None or got[0] > top[0]):
                        top = got
    return top


def two_stages(gross, c, machs, scrams=(0.0,)):
    """D2, D2s and R3: best payload over the release Mach number."""
    top = None
    for mach in machs:
        m = best_mother(gross, mach, c, scrams)
        if m is None or m[0] <= 0.0:
            continue
        p, o = released(m[0], mach, round(altitude_for_q(mach, c.q_sep), -2), c)
        if o and (top is None or p > top["payload"]):
            top = dict(payload=p, orbiter=o, mother=m[1], load=m[0], sep=mach)
    return top


# -------------------------------------------------- winged rocket stage in between

def rocket_then_orbiter(load, start, c, tw1s, cuts):
    """Winged rocket stage and orbiter released together at start = (Mach, altitude...)."""
    f, b, top = C.FUELS["hydrogen"], C.FIRST[c.stage_fuel], None
    cda2, _ = C.orbiter_shape(100e3, f)
    for tw1 in tw1s:
        for cut in cuts:
            prop, dry1 = load * (1.0 - cut) * (1.0 + C.UNUSED), 0.12 * load
            for _ in range(4):
                parts = M.winged_rocket_stage(load, prop, b["ratio"], b["fuel"], tw1 * G0 * load,
                                              EPS_CH4, PC_CH4, 9, 0.0, 0.0, c, carried=True,
                                              landing=dry1)
                dry1 = M.total(parts)
            left = load - prop - dry1
            if left <= 0.0:
                continue
            for tw2 in (0.9, 1.2):
                share, _, sep = boosted_ascent(
                    start, tw1, b["isp"] * c.isp_rocket, 1.0 - b["sea"], 1.0e-4, M.CARRIED_WING,
                    cut, tw2, f["isp"] * c.isp_rocket, f["exit"], cda2, c.rot, c.drag,
                    z_apogee=c.apogee, load=c.pull_load)
                if sep is None or sep[1] > c.sep_max:
                    continue
                p, o = loaded(left, share, tw2, f, c, False)
                if o and (top is None or p > top["payload"]):
                    top = dict(payload=p, orbiter=o, stage=parts, stage_prop=prop, state=sep,
                               load=load, tw1=tw1, cut=cut)
    return top


def three_stages(gross, c, machs):
    """D3: aircraft, winged rocket stage, orbiter."""
    top = None
    for mach in machs:
        m = best_mother(gross, mach, c)
        if m is None or m[0] <= 0.0:
            continue
        start = (mach, round(altitude_for_q(mach, c.q_sep), -2))
        r = rocket_then_orbiter(m[0], start, c, (1.2, 1.5), CUTS)
        if r and (top is None or r["payload"] > top["payload"]):
            top = dict(r, mother=m[1], sep=mach)
    return top


def under_carrier(gross, c):
    """Load of a subsonic carrier aircraft of this take-off mass, and its empty mass."""
    load = gross / (M.CARRIER_GROSS + M.CARRIER_EMPTY * (c.structure_carrier - 1.0))
    return load, M.CARRIER_EMPTY * load * c.structure_carrier


def carried(gross, c, alone=False):
    """R1b of compare.py with its take-off mass given; alone = R1, no rocket stage."""
    load, empty = under_carrier(gross, c)
    if alone:
        p, o = released(load, *c.release[:2], c, *c.release[2:])
        return dict(payload=p, orbiter=o, load=load, dry0=empty, sep=c.release[0])
    r = rocket_then_orbiter(load, c.release, c, (1.2, 1.5), (0.28, 0.31, 0.35, 0.40, 0.45))
    return dict(r, dry0=empty, sep=c.release[0]) if r else None


# ------------------------------------------------------------------ one vehicle

def single(gross, c, machs=(3.0, 4.5, 5.5, 8.0, 10.0)):
    """D1: jets, ramjets, scramjets then rockets, one body, the heat shield of an orbiter."""
    f, top = C.FUELS["hydrogen"], None
    whole = type("Single", (warm(c),), dict(tps_jet=c.tps_orbiter, tps_glider=c.tps_orbiter))
    isp, area, twr = f["isp"] * c.isp_rocket, gross / M.JET_WING_LOAD, 1.2
    ways = [(mach, tw, ram, scram) for mach in machs for tw in JETS
            for ram in (RAMS if mach > 3.0 else (0.0,))
            for scram in (SCRAMS if mach > 6.0 else (0.0,))]
    if getattr(c, "engine_set", None):
        ways = [(mach,) + c.engine_set + (0.0,) for mach in machs if 3.0 < mach < 6.0]
    for mach, tw, ram, scram in ways:
        climb = jet_climb(mach, tw, ram, "hydrogen", c.q_sep, c.drag, c.dip,
                          c.dip_time if ram else 0.0, c.thrust_jet, c.isp_jet, scram,
                          getattr(c, "polar", "paper"), getattr(c, "scram_gain", 1.0), 1.0)
        if climb is None or climb[4] < getattr(c, "least", 0.0):
            continue
        jet, h2 = climb[0] * gross, (climb[1] + climb[7]) * gross
        lit = gross - jet - h2
        share = winged_ascent(mach, round(altitude_for_q(mach, c.q_sep), -2), 0.0, twr, isp,
                              f["exit"], 1.5e-4, C.round2(area / lit), c.rot, c.drag,
                              z_apogee=c.apogee, load=c.pull_load)[0]
        if share <= 0.0:
            continue
        arrive = lit * share
        kept = arrive * (1.0 - math.exp(-c.reserve * 9000.0 / (G0 * isp))) \
            + c.unused * (lit - arrive)
        oms = arrive * (1.0 - math.exp(-c.dv_oms / (G0 * C.ISP_OMS)))
        prop, thrust = lit - arrive + kept, twr * G0 * lit
        lox = prop * f["ratio"] / (1.0 + f["ratio"])
        v_ox = lox / M.RHO["LOX"] * M.ULLAGE
        inside = v_ox + 50.0                            # 50 m3 of payload bay, 5 t
        parts = M.jet_stage(gross, jet, h2 + prop - lox, tw * G0 * gross, ram * gross * 70e3,
                            whole, scram * gross, volume=inside)
        extra = {"oxygen tank": c.structure * c.tanks * M.TANK_ORBITER["LOX"] * v_ox,
                 "rocket engines": M.rocket_engines(6, thrust, 69.0, "LH2", c),
                 "rocket thrust structure": c.structure * c.frame * M.rocket_thrust_structure(thrust),
                 "manoeuvring system": 0.12 * oms}
        extra["margin on rockets"] = c.margin_booster * M.total(extra)
        parts.update(extra)
        p = arrive - kept - oms - M.total(parts)
        if top is None or p > top["payload"]:
            top = dict(payload=p, sep=mach, load=0.0, arrive=arrive, mother=dict(
                parts=parts, jet=jet, lh2=h2 + prop - lox, lox=lox, tw=tw, ram=ram * gross,
                scram=scram * gross, fuel="hydrogen", mach=mach, worst=climb[4], where=climb[5],
                home=0.0, way=climb[3],
                length=M.jet_body(gross, jet, h2 + prop - lox, inside)[0]))
    return top


# --------------------------------------------------------------- one option

def sized(name, goal, level):
    """Smallest take-off mass with this payload, in the record used by compare.py, or None."""
    gross = C.bisect(lambda g: payload(name, g, level, {}) - goal, 0.0, 200e3, 3000e3, 12)
    if gross is None:
        return None
    r = fly(name, gross, level, {})
    m, o = r["mother"], r["orbiter"]
    burnt = {"Jet A": m["jet"]}
    if m["lh2"]:
        burnt["LH2"] = m["lh2"]
    area, rocket = gross / M.JET_WING_LOAD, "stage" in r
    if rocket:
        burnt.update(C.split_first(r["stage_prop"], C.Case))
    out = C.option(name, goal, o, r["stage"] if rocket else m["parts"], gross, burnt, area,
                   math.sqrt(1.7 * area), m["tw"], f"level {level}",
                   jets=math.ceil(m["tw"] * G0 * gross / C.UNIT_JET), rockets=9 if rocket else 0,
                   sep=r["sep"], home=m["way"])
    return dict(out, mother=m)


def fly(name, gross, level, changes):
    """Payload and description of one option at a given take-off mass."""
    c = C.variant(**dict(LEVELS[level], **changes))
    if name == "D1":
        return single(gross, c)
    if name == "D2":
        return two_stages(gross, c, c.machs)
    if name == "D2s":
        return two_stages(gross, c, (6.0, 7.0, 8.0), SCRAMS)
    if name == "D3":
        return three_stages(gross, c, getattr(c, "leave", LEAVE))
    if name in ("R1", "R1b"):
        return carried(gross, c, name == "R1")
    c.aspect, c.ram_fuels = None, ("kerosene",)             # R3 as in compare.py
    return two_stages(gross, c, c.machs)


def payload(name, gross, level, changes):
    r = fly(name, gross, level, changes)
    return -1e9 if r is None else r["payload"]


PARTS = ("tanks", "frame", "gear", "shield", "rockets", "jets", "systems")
SAY = {"tanks": "tanks", "frame": "wings, bodies, shells", "gear": "landing gear",
       "shield": "heat shield", "rockets": "rocket engines", "jets": "turbojets, ramjets",
       "systems": "on-board systems"}


def lighter(level, parts, x):
    """Changes that multiply these families of parts by x, on top of the level."""
    out = {p: LEVELS[level].get(p, 1.0) * x for p in parts}
    if "frame" in parts:        # the carrier aircraft is one mass: counted with the airframes
        out["structure_carrier"] = LEVELS[level].get("structure_carrier", 1.0) * x
    return out


def needed(name, gross, level, changes, goal, parts):
    """Largest factor on these parts that gives the payload `goal`; None = not at 0.05."""
    def ok(x):
        return payload(name, gross, level, dict(changes, **lighter(level, parts, x))) >= goal
    lo, hi = 0.05, 1.0
    if not ok(lo):
        return None
    if ok(hi):
        return hi
    for _ in range(8):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if ok(mid) else (lo, mid)
    return lo


def dry_sum(r):
    """Dry mass of everything that flies, kg."""
    return (M.total(r["mother"]["parts"]) if "mother" in r else r["dry0"]) \
        + (M.total(r["stage"]) if "stage" in r else 0.0) \
        + (r["orbiter"]["dry"] if r.get("orbiter") else 0.0)


# ------------------------------------ engines drawn part by part, calc/nacelle.py

MODULES = 12                        # modules of requirements/nacelle.md at 575 t
MARGIN = 1.3                        # thrust / drag wanted there


def engine_set(count, intake, total):
    """Changes that put `count` nacelles on the aircraft at 575 t: intake in m2 each,
    total in kg for all of them, growth margin of 15 % included."""
    thrust, c = count * C.UNIT_JET, C.Case
    bare = thrust / (G0 * c.jet_tw) + c.ramjet_share * count * intake * 70e3 / G0
    return {"engine_set": (thrust / (G0 * DAY), count * intake / DAY),
            "jets": total / (1.0 + c.margin_booster) / bare}


def drawn(mach=5.5, height=None, rows=None):
    """Nacelle of calc/nacelle.py, as published or with its duct redrawn for another last
    Mach number and capture height: shocks on the lip half a Mach number above, burner
    height a quarter of the capture height, as there."""
    import nacelle as N
    rows = [dict(r) for r in rows or N.read_table()]
    if height:
        new = {"M_sep": mach, "M_sol": mach + 0.5, "M_h2": min(5.5, mach), "H_c": 1e3 * height,
               "h_ce": 250.0 * height}
        for r in rows:
            r["value"] = new.get(r["symbol"], r["value"])
    return N.Nacelle(rows)


def least_margin(n, count, mach, polar):
    """Least thrust/drag of nacelle.py up to this Mach number, 0 when it stops before."""
    import nacelle as N
    paper = N.T.drag_ratio
    n.v["N_mod"] = count
    if polar == "flown":            # same flight, drag measured on the XB-70
        N.T.drag_ratio = lambda m, x: N.T.flown_drag_ratio(m, x, 1.0)
    try:
        log = N.climb(n, mach, 0.1)
    finally:
        N.T.drag_ratio = paper
    return min(s["ratio"] for s in log) if log[-1]["mach"] >= mach - 1e-6 else 0.0


def jets_only(mach, polar):
    """Nacelle without the lower duct, weighed with the unit masses of nacelle.py."""
    n = drawn()
    parts = (3107.0, 5500.0 / 7.5 * n.y_low * n.width,      # turbojet, its own inlet
             40.0 * n.width * (2.0 * n.mm("L_fl") + n.mm("L_rp")))      # flap, ramp, skin
    for count in range(4, 25):
        r = jet_climb(mach, count * C.UNIT_JET / (G0 * DAY), 0.0, "kerosene", C.Case.q_sep,
                      polar=polar)
        if r and r[4] >= MARGIN:
            return dict(count=count, intake=0.0, unit=1.15 * sum(parts), height=0.0)
    return None


def lightest_nacelles(mach, polar):
    """Lightest set that keeps thrust 1.3 times drag up to this Mach number at 575 t."""
    import nacelle as N
    if mach <= 3.0:
        return jets_only(mach, polar)
    top = None
    for count in range(5, 17):
        def ok(h):
            try:
                return least_margin(drawn(mach, h), count, mach, polar) >= MARGIN
            except (ValueError, ZeroDivisionError, IndexError, TypeError):
                return False        # this duct cannot be drawn
        sizes = [h for h in (1.2, 1.6, 2.0, 2.4, 2.8, 3.2, 3.6) if ok(h)]
        if not sizes:
            continue
        high = sizes[0]
        low = high - 0.4
        for _ in range(3):
            mid = 0.5 * (low + high)
            low, high = (low, mid) if ok(mid) else (mid, high)
        n = drawn(mach, high)
        unit = sum(N.masses(n).values())
        if top is None or count * unit < top["count"] * top["unit"]:
            top = dict(count=count, intake=n.capture, unit=unit, height=high)
    return top


def by_separation(mach, gross, level, _):
    """Lightest nacelles for this separation, and the payloads they leave at 575 t."""
    n = lightest_nacelles(mach, LEVELS[level].get("polar", "paper"))
    if n is None:
        return None
    ch = engine_set(n["count"], n["intake"], n["count"] * n["unit"])
    return dict(n, D2=payload("D2", gross, level, dict(ch, machs=(mach,))),
                D3=payload("D3", gross, level, dict(ch, leave=(mach,))))


def module_for(name, gross, level, _, goal):
    """kg per module, margin included, with which 12 modules leave this payload."""
    intake = drawn().capture
    def ok(unit):
        return payload(name, gross, level, engine_set(MODULES, intake, MODULES * unit)) >= goal
    lo, hi = 500.0, 40000.0
    if not ok(lo):
        return None
    for _ in range(9):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if ok(mid) else (lo, mid)
    return lo


# ---------------------------------------------------------------------- checks

MAKS_M = (195.0 / air(8600.0)[2], 8600.0, math.radians(31.7))      # release [OD041, 043, 045]
MAKS_OS = (217.0 / air(8200.0)[2], 8200.0, math.radians(37.9))     # release [OD040, 042, 044]


def check_maks():
    """MAKS-M: 275 t released, 200 km at 51 degrees. Published: 38.0 t in orbit, 5.5 t of
    payload, so about 31 t without it [OD105, OD108, OD110]. Paper design."""
    c = C.variant(three=True, apogee=200e3, dv_oms=C.manoeuvres(200e3),
                  rot=earth_speed(0.0, 90.0) * math.cos(math.radians(51.0)))
    p, o = released(275e3, MAKS_M[0], MAKS_M[1], c, MAKS_M[2])
    c.dry_orbiter = 31.0 / 40.6
    return dict(orbit=275e3 * o["share"], dry=o["dry"], payload=p,
                copied=released(275e3, MAKS_M[0], MAKS_M[1], c, MAKS_M[2])[0])


def check_drag():
    """Least thrust/drag up to Mach 3 with the XB-70 drag and our turbojet curve, nothing
    on the back. That aircraft had 0.31 of its weight in thrust [XB] and reached Mach 3.08."""
    r = jet_climb(3.0, 0.31, 0.0, "kerosene", None, 1.0, 1.0, 0.0, 1.0, 1.0, 0.0, "flown", 1.0, 1.0)
    return r[4], r[5]


# ---------------------------------------------------------------- what is printed

# One change at a time. Flown or published vehicles that are heavier than the relations:
# SR-71 1.25 and XB-70 1.44 for the aircraft, Baikal 1.60 for the rocket stage, General
# Dynamics 1.47 for the orbiter (run masses.py).
DOUBTS = (
    ("nominal", {}),
    ("aircraft as heavy as SR-71", {"dry_jet": 1.25}),
    ("aircraft as heavy as XB-70", {"dry_jet": 1.44}),
    ("rocket stage as Baikal", {"dry_stage": 1.60}),
    ("orbiter as Gen. Dynamics", {"dry_orbiter": 1.47}),
    ("these heavy ones together", {"dry_jet": 1.44, "dry_stage": 1.60, "dry_orbiter": 1.47}),
    ("thrust 1.4 x drag at least", {"least": 1.4}),
    ("load fully on the back", {"on_back": 1.66}),
    ("turbojet thrust/weight 4", {"jet_tw": 4.0}),
    ("no return of the aircraft", {"land_away": True}),
    ("kerosene ramjets only", {"ram_fuels": ("kerosene",)}),
    ("textbook scramjet, +25 %", {"scram_gain": 1.25}),
    ("3-propellant orbiter", {"three": True}),
    ("kerosene rocket stage", {"stage_fuel": "kerosene"}),
    ("turn at 1.8 g", {"pull_load": 1.8}),
    ("turn at 1.35 g", {"pull_load": 1.35}),
    ("separation under 2.5 km/s", {"sep_max": 2500.0}),
    # the 12 modules of requirements/nacelle.md: 349 kN, 6.72 m2 of intake, 16.8 t each
    ("12 nacelles drawn, 201 t", engine_set(MODULES, 6.72, 201e3)),
    ("hot airframe not lighter", {"frame_hot": 1.0}),
    ("3 propellants, MAKS-M dry", {"three": True, "dry_orbiter": 31.0 / 40.6}),
)
ARM = 410.0                 # kg, Canadarm of the Shuttle [N1F], S
CRADLE = 0.10               # kg of support per kg of satellite brought back, A
MEET = {"dv_oms": C.manoeuvres(500e3) + 100.0}      # 100 m/s to reach the satellite, A
EQUATOR = {"rot": earth_speed(0.0, 90.0)}


def heading(text, names=OPTIONS):
    print("\n" + text + "\n" + " " * 28 + "".join(f"{n:>8s}" for n in names))


def row(label, values, digits=1, scale=1000.0):
    print(f"{label:28s}" + "".join(
        f"{'no':>8s}" if v is None or v <= -1e8 else f"{v/scale:8.{digits}f}" for v in values))


def describe(name, level, gross, r):
    if r is None:
        return f"{name:4s}{level} {gross/1000:4.0f}  nothing flies"
    m = r.get("mother")
    txt = (f"{name:4s}{level} {gross/1000:4.0f}{r['payload']/1000:8.1f}{dry_sum(r)/1000:7.0f}"
           f"{r['load']/1000:7.0f}{r['sep']:6.1f}")
    if not m:
        return txt + "   see compare.py edge"
    area = gross / M.JET_WING_LOAD
    span = math.sqrt((2.24 if name == "R3" else 1.7) * area)
    a = airport.check(gross, area, span, m["tw"])
    txt += (f"{span:6.0f}{m['length']:6.0f}{a['speed']:5.0f}{a['runway']:7.0f}{a['wheels']:7d}"
            f"{0.93*gross/a['wheels']/1000:7.1f}{math.ceil(m['tw']*G0*gross/C.UNIT_JET):6d}"
            f"{m['ram']:6.0f}{m['scram']:6.0f}{m['worst']:6.2f}")
    if "state" in r:
        s = r["state"]
        txt += f"  stage leaves at {s[1]:.0f} m/s, lands {(s[5]+C.coast_range(s))/1000+100:.0f} km away"
    return txt


HEAD = ("                pay t  dry t load t  Mach  span length m/s runway wheels t/wheel"
        "  jets  ram  scram thrust/drag")


def main():
    lines, jobs = [], []

    def ask(fun, *args):
        jobs.append((fun, args))
        return len(jobs) - 1

    sizes = [(n, lv, g, ask(fly, n, g, lv, {})) for n in OPTIONS for lv in LEVELS
             for g in (DAY, REC)]
    grown, ladder = {}, [("published relations, N0", {})]
    for label, more in STEPS:
        grown = dict(grown, **more)
        ladder.append(("+ " + label, grown))
    steps = [(label, [ask(payload, n, DAY, "N0", ch) for n in OPTIONS]) for label, ch in ladder]
    gap = [(f"{lv}, {goal/1000:.0f} t", [ask(needed, n, DAY, lv, {}, goal, PARTS) for n in OPTIONS])
           for lv in LEVELS for goal in (5e3, 20e3)]
    gain = [(SAY[p], [ask(payload, n, DAY, "N1", lighter("N1", (p,), 0.95)) for n in OPTIONS])
            for p in PARTS]
    gain += [("rocket impulse", [ask(payload, n, DAY, "N1", {"isp_rocket": 1.01}) for n in OPTIONS]),
             ("jet impulse", [ask(payload, n, DAY, "N1", {"isp_jet": 1.05}) for n in OPTIONS]),
             ("drag", [ask(payload, n, DAY, "N1", {"drag": 0.95}) for n in OPTIONS])]
    doubts = [(f"{label}", lv, [ask(payload, n, DAY, lv, ch) for n in OPTIONS])
              for lv in LEVELS for label, ch in DOUBTS]
    trips = [(label, lv, [ask(payload, n, DAY, lv, ch) for n in OPTIONS]) for lv in LEVELS
             for label, ch in (("lands empty only", {"down": 0.0}), ("from the equator", EQUATOR),
                               ("meets a satellite", MEET), (2e3, dict(MEET, down=2e3)),
                               (5e3, dict(MEET, down=5e3)))]
    alone = [(SAY[p], [ask(needed, n, DAY, "N1", {}, 20e3, (p,)) for n in OPTIONS]) for p in PARTS]
    slow = [(label, [ask(payload, n, g, lv, dict(ch, release=rel)) for n in ("R1", "R1b")
                     for lv in LEVELS for g in (DAY, REC)])
            for label, rel, ch in (("Mach 0.82, 9.5 km, level", C.Case.release, {}),
                                   ("MAKS-M release", MAKS_M, {}), ("MAKS-OS release", MAKS_OS, {}),
                                   ("MAKS-M, 3 propellants", MAKS_M, {"three": True}),
                                   ("the same, MAKS-M dry mass", MAKS_M,
                                    {"three": True, "dry_orbiter": 31.0 / 40.6}))]
    speeds = (2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0)
    leave = [(lv, [ask(payload, "D3", DAY, lv, {"leave": (mach,)}) for mach in speeds])
             for lv in LEVELS]
    maks = ask(check_maks)
    trio = ("D1", "D2", "D3")
    sets = [(t, [ask(payload, n, DAY, lv, engine_set(MODULES, 6.72, 1e3 * t)) for lv in LEVELS
                 for n in trio]) for t in (201, 84, 81)]
    units = [(label, [ask(module_for, n, DAY, lv, {}, goal[lv]) for lv in LEVELS for n in trio])
             for label, goal in (("5 t", dict(N0=5e3, N1=5e3)),
                                 ("as much as R1b", dict(N0=5.35e3, N1=7.28e3)))]
    stops = [(mach, [ask(by_separation, mach, DAY, lv, {}) for lv in LEVELS])
             for mach in (2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0)]
    got = C.run(jobs)
    val = lambda ids: [got[i] for i in ids]
    base = {lv: val([s[3] for s in sizes if s[1] == lv and s[2] == DAY]) for lv in LEVELS}
    base = {lv: [r["payload"] if r else None for r in base[lv]] for lv in LEVELS}

    m = got[maks]
    print("Check on MAKS-M [OD105, OD108, OD110], 275 t released, 200 km, paper design")
    print(f"  mass in orbit {m['orbit']/1000:.1f} t for 38.0 published ({100*(m['orbit']/38033-1):+.0f} %);"
          f" dry mass {m['dry']/1000:.1f} t for about 31;\n  payload {m['payload']/1000:.1f} t for 5.5, and"
          f" {m['copied']/1000:.1f} t with the dry mass of that design copied")
    t, where = check_drag()
    print(f"Check of the measured drag: XB-70, thrust 0.31 of weight, least thrust/drag {t:.2f} at "
          f"Mach {where:.1f}; it did reach Mach 3")
    print("\nPayload to 500 km, due east from 28.5 degrees. N0: published relations; N1: best "
          "figure flown\nor tested for each part\n" + HEAD)
    for n, lv, g, i in sizes:
        print(describe(n, lv, g, got[i]))
    heading("D3 by Mach number at the release: payload in t at 575 t", [f"{x:.1f}" for x in speeds])
    for lv, ids in leave:
        row(lv, val(ids))
    heading("Payload in t at 575 t, one step of technology after the other")
    for label, ids in steps:
        row(label, val(ids))
    heading("Dry parts, all together, must weigh this share of the level at 575 t (1.00 = reached)")
    for label, ids in gap:
        row(label, val(ids), 2, 1.0)
    heading("At N1 and 575 t: kg of payload gained when the part is 1 % lighter (better)")
    for label, ids in gain:
        k = 1.0 if label == "rocket impulse" else 5.0
        row(label, [None if v <= -1e8 else (v - b) / k for v, b in zip(val(ids), base["N1"])], 0, 1.0)
    heading("At N1 and 575 t: share of its mass that one part alone must reach for 20 t")
    for label, ids in alone:
        row(label, val(ids), 2, 1.0)
    for lv in LEVELS:
        heading(f"Payload in t at 575 t and {lv}, one change at a time")
        for label, level, ids in doubts:
            if level == lv:
                row(label, val(ids))
    for lv in LEVELS:
        heading(f"Satellites brought back, and the equator, 575 t and {lv}: change of payload in t")
        for label, level, ids in trips:
            if level == lv:
                v = [a - b for a, b in zip(val(ids), base[lv])]
                if label == "meets a satellite":
                    meets = v
                if isinstance(label, str):
                    row(label, v, 2)
                else:       # the orbiter must land its own payload and the satellite found
                    row(f"  and brings back {label/1000:.0f} t",
                        [min(a, b) - ARM - CRADLE * label for a, b in zip(v, meets)], 2)
    print("\nEngines drawn part by part in nacelle.py: 12 modules of 349 kN and 6.72 m2 of intake, "
          "575 t.\nPayload in t by mass of the 12 together, margin included"
          "\n                              N0:  D1      D2      D3  N1:  D1      D2      D3")
    for t, ids in sets:
        row(f"{t} t, {t/MODULES:.2f} t each", val(ids))
    for label, ids in units:
        row(f"t per module for {label}", val(ids))
    print("\nLightest nacelles that keep thrust 1.3 times drag up to the separation, and payload"
          " they leave.\nUp to Mach 3, turbojets alone. no = they cannot climb to the release height"
          "\nMach        modules  t each  intake m2  total t   D2 t   D3 t")
    for mach, ids in stops:
        for lv, r in zip(LEVELS, val(ids)):
            pay = "".join(f"{'no':>7s}" if r[n] <= -1e8 else f"{r[n]/1000:7.1f}" for n in ("D2", "D3"))
            print(f"{mach:4.1f}  {lv}{r['count']:10d}{r['unit']/1000:9.1f}{r['intake']:10.1f}"
                  f"{r['count']*r['unit']/1000:10.0f}{pay}")
    print("\nSlower release from the carrier aircraft: payload in t at 575 and 640 t, N0 then N1"
          "\n                                 R1 (orbiter alone)             R1b")
    for label, ids in slow:
        row(label, val(ids))


if __name__ == "__main__":
    main()
