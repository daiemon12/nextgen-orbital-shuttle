"""Stage masses by part, from published statistical relations.

Two families, never fitted on the vehicles of this study:
  [MER] University of Maryland lecture: tanks, insulation, rocket engines,
        thrust structure, fairings, avionics, wiring (SI units).
  [HASA] NASA CR-182226: wing, fin, body, thermal protection, landing gear,
        hydraulics, electrical, turbojet, ramjet (pounds and feet, converted here).
Marks: S sourced, C calculated here, A assumed (varied in compare.py).
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from atmosphere import G0  # noqa: E402

LB = 0.45359237         # kg per pound (definition)
FT2 = 0.09290304        # m2 per square foot (definition)
FT3 = 0.028316847       # m3 per cubic foot (definition)
LBF = 4.4482216         # N per pound-force

# propellant densities kg/m3 [MER slide 8]; kerosene jet fuel 800: usual value
RHO = {"LH2": 71.0, "LOX": 1140.0, "RP1": 820.0, "LCH4": 423.0, "JP": 800.0}
ULLAGE = 1.03           # empty share of a tank, A


# ------------------------------------------------ relations of [MER], SI units

def tank(volume, fuel):
    """Bare tank mass kg from its volume m3."""
    return (9.09 if fuel == "LH2" else 12.16) * volume


def insulation(area, fuel):
    """Cryogenic tank insulation kg."""
    return {"LH2": 2.88, "LOX": 1.123, "LCH4": 1.123}.get(fuel, 0.0) * area


def rocket_engine(thrust, eps, fuel="RP1"):
    """Pump-fed engine, vacuum thrust in N, eps = nozzle area ratio.

    The [MER] relation is 30 to 40 % light for hydrogen engines (RS-25, J-2X and
    LE-9 in the repository note), so hydrogen uses the published RS-25 value:
    3 526 kg for 2 279 kN [RE16]."""
    if fuel == "LH2":
        return 3526.0 / 2279e3 * thrust
    return 7.81e-4 * thrust + 3.37e-5 * thrust * math.sqrt(eps) + 59.0


def rocket_thrust_structure(thrust):
    return 2.55e-4 * thrust


def gimbal(thrust, chamber_pressure):
    return 237.8 * (thrust / chamber_pressure) ** 0.9375


def fairing(area):
    """Unpressurised shell (interstage, skirt, payload bay), area in m2."""
    return 4.95 * area ** 1.15


def avionics(gross):
    return 10.0 * gross ** 0.361


def wiring(gross, length):
    return 1.058 * math.sqrt(gross) * length ** 0.25


# --------------------------------------------- relations of [HASA], SI in and out

def wing(loaded, area, aspect, taper, thick, sweep_deg, ulf):
    """Wing with control surfaces and carry-through. loaded = mass without fuel."""
    s, w = area / FT2, loaded / LB
    shape = ((w * ulf / 1000.0) ** 0.52 * s ** 0.7 * aspect ** 0.47
             * ((1.0 + taper) / thick) ** 0.4
             * (0.3 + 0.7 / math.cos(math.radians(sweep_deg))))
    return 0.2958 * shape ** 1.017 * LB


def fin(area):
    return 5.0 * (area / FT2) ** 1.09 * LB


# The printed exponents (0.15, 0.16, 1.05) give 20 % less than the "Model"
# column of the report's own tables 6, 8 and 12. The factor 1.25 restores the
# column: it is read on the source, not fitted on our vehicles.
BODY_FACTOR = 1.25


def body(length, diameter, wetted, ulf, mf, qmax=47880.0):
    """Body shell without tanks. qmax in Pa (47 880 Pa = 1 000 lb/ft2)."""
    q = qmax / 47.880259
    sigma = (length * ulf / diameter) ** 0.15 * q ** 0.16 * (wetted / FT2) ** 1.05
    return 0.341 * BODY_FACTOR * mf * sigma * LB


def thermal_protection(unit, body_wetted, wing_area):
    """unit in kg/m2 on the lower half of the body and on the wing."""
    return unit * (0.5 * body_wetted + wing_area)


def landing_gear(mass):
    """Take-off mass for a runway take-off, landing mass for a vertical one."""
    return 0.00916 * (mass / LB) ** 1.124 * LB


def gear_for(gross, dry, inp):
    """Landing gear of a runway first stage, without or with a take-off cart."""
    return landing_gear(1.3 * dry if inp.trolley else gross)


def jet_thrust_structure(thrust):
    return (0.00625 * thrust / LBF + 69.0) * LB


def hydraulics(surfaces, length, span, qmax=47880.0):
    q = qmax / 47.880259
    return 2.64 * (surfaces / FT2 * q / 1000.0) ** 0.334 * \
        ((length + span) / 0.3048) ** 0.5 * LB


def electrical(gross, length):
    return 1.167 * (gross / LB) ** 0.5 * (length / 0.3048) ** 0.25 * LB


def equipment(gross):
    """1 % of gross mass. The fixed 10 000 lb of the source is left out:
    crew and passenger equipment, and the vehicle is uncrewed (A)."""
    return 0.01 * gross


# ------------------------------------------------------------- design choices

class Inputs:
    """Every uncertain number of the mass model. compare.py changes them."""
    margin_booster = 0.15       # growth margin, first stage [LV24], S
    margin_orbiter = 0.10       # growth margin, upper stage [LV24], S
    recovery_share = 0.15       # legs and fins / dry mass [LV24], S
    structure = 1.0             # multiplies every structural part
    structure_jet = 1.0         # extra factor, air-breathing stage only
    structure_orbiter = 1.0     # extra factor, orbiter only
    structure_carrier = 1.0     # extra factor, subsonic carrier only
    jet_tw = 5.3                # thrust/weight, turbojet with its intake [CC02], S
    ramjet_share = 0.01         # ramjet mass x g / thrust [HASA], S
    # factors on a whole dry mass, used to copy a published design (see compare.py)
    dry_orbiter = 1.0
    dry_jet = 1.0
    dry_stage = 1.0
    # factors on one family of parts, all vehicles but the subsonic carrier (concept.py)
    tanks = 1.0                 # tanks, and the tanks that are also the body
    frame = 1.0                 # wings, fins, bodies without tanks, shells, thrust structures
    gear = 1.0
    shield = 1.0                # thermal protection
    rockets = 1.0               # rocket engines
    jets = 1.0                  # turbojets, ramjets and scramjets
    systems = 1.0               # hydraulics, avionics, electrical, equipment
    engine_mass = {}            # kg per N of thrust by fuel, instead of the relation
    aspect = None               # span2/area of the air-breathing stage; None: JET_WING
    scram_unit = 138.8          # kg per m2 of scramjet intake, cooling included [CC52], S
    pull_load = 2.0             # g, turn after the release in flight, A
    down = None                 # kg landed from the payload; None: all of it (abort)
    trolley = False             # True: a cart left on the runway carries the take-off load
    bay_density = 100.0         # kg/m3 of stacked satellites, A
    tps_orbiter = 3.0 * LB / FT2     # 3 lb/ft2, Shuttle orbiter input [HASA], S
    tps_jet = 1.5 * LB / FT2         # Mach 6 transport input [HASA], S
    tps_glider = 2.15 * LB / FT2     # rocket booster input [HASA], S
    stage_load = 40000.0        # kg/m2, lift-off mass / section, A between
    #                             Saturn V (36 t/m2) and Falcon 9 (52 t/m2)


def cylinder(volume, diameter):
    """Length and wetted area of a cylinder holding this volume."""
    length = volume / (0.25 * math.pi * diameter ** 2)
    return length, math.pi * diameter * length


def total(parts):
    return sum(parts.values())


def close(parts, margin, factor):
    """Add the growth margin, after an optional factor on the whole dry mass."""
    if factor != 1.0:
        parts["copy of a published design"] = (factor - 1.0) * total(parts)
    parts["margin"] = margin * total(parts)
    return parts


def rocket_engines(count, thrust, eps, fuel, inp):
    """Mass of count engines giving this vacuum thrust together."""
    if fuel in inp.engine_mass:
        return inp.rockets * inp.engine_mass[fuel] * thrust
    return inp.rockets * count * rocket_engine(thrust / count, eps, fuel)


# ------------------------------------------------- rocket first stage, vertical

def rocket_stage(prop, ratio, fuel, thrust, eps, pc, engines, diameter, above,
                 inp=Inputs, recovery=True, margin=None):
    """Parts of a rocket stage. prop = all propellant on board, ratio = O/F,
    above = mass carried on top (used for avionics and wiring)."""
    k = inp.structure
    v_ox = prop * ratio / (1.0 + ratio) / RHO["LOX"] * ULLAGE
    v_fu = prop / (1.0 + ratio) / RHO[fuel] * ULLAGE
    l_ox, a_ox = cylinder(v_ox, diameter)
    l_fu, a_fu = cylinder(v_fu, diameter)
    shell = fairing(math.pi * diameter * diameter)   # a skirt one diameter long
    gross = prop + above
    length = l_ox + l_fu + 3.0 * diameter
    parts = {
        "tanks": k * inp.tanks * (tank(v_ox, "LOX") + tank(v_fu, fuel)),
        "insulation": insulation(a_ox, "LOX") + insulation(a_fu, fuel),
        "skirt, intertank, interstage": k * inp.frame * 3.0 * shell,
        "thrust structure": k * inp.frame * rocket_thrust_structure(thrust),
        "engines": rocket_engines(engines, thrust, eps, fuel, inp),
        "gimbals": engines * gimbal(thrust / engines, pc),
        "avionics, wiring": inp.systems * (avionics(gross) + wiring(gross, length)),
    }
    parts["margin"] = (inp.margin_booster if margin is None else margin) * total(parts)
    if recovery:
        parts["legs, fins"] = inp.recovery_share / (1.0 - inp.recovery_share) * total(parts)
    return parts


# ----------------------------------------------------------- winged orbiter

ORBITER_RATIO = 6.0                       # O/F of the orbiter [RE16]: 6.03, S
ORBITER_FINENESS = 6.0                    # body length/diameter, 5.1 to 6.3 [HASA], S
WING_LOAD_ORBITER = 71.75 * LB / FT2      # landing, Shuttle [HASA table 8], S
# integral tanks that are also the body: 1.7 and 2.13 lb/ft3, orbiter of [HASA table 3]
TANK_ORBITER = {"LH2": 1.7 * LB / FT3, "LOX": 2.13 * LB / FT3, "LCH4": 2.13 * LB / FT3}


def orbiter_body(prop, bay_volume, ratio=ORBITER_RATIO, fuel="LH2"):
    """Tank volumes, body length, diameter and wetted area.
    0.85 is the share of the enclosing cylinder (pointed nose): checked on the
    General Dynamics orbiter of [HASA table 9] within 10 %."""
    v_ox = prop * ratio / (1.0 + ratio) / RHO["LOX"] * ULLAGE
    v_fu = prop / (1.0 + ratio) / RHO[fuel] * ULLAGE
    volume = 1.1 * (v_ox + v_fu + bay_volume)        # 10 % lost space, A
    d = (volume / (0.85 * 0.25 * math.pi * ORBITER_FINENESS)) ** (1.0 / 3.0)
    length = ORBITER_FINENESS * d
    return v_ox, v_fu, length, d, 0.85 * math.pi * d * length


# The wing relation was fitted on aircraft whose mass without fuel is about 60 % of
# take-off mass (HYCAT-4 0.62, supersonic transport 0.53 [HASA]). A rocket stage is
# emptier, but its wing still lifts the full load when it leaves a runway or a carrier.
# Its ultimate load is the turn of trajectory.py (Inputs.pull_load) x 1.5, textbook.
LIFTED_SHARE = 0.6


def orbiter(prop, oms, payload, thrust, gross, inp=Inputs, engines=3, eps=69.0,
            ratio=ORBITER_RATIO, fuel="LH2", pc=20.6e6, pulled=False):
    """Parts of the winged orbiter and its wing area. pulled = True when the orbiter,
    tanks full, turns up on its own wing after an aircraft has released it."""
    k = inp.structure * inp.structure_orbiter
    bay = payload / inp.bay_density
    v_ox, v_fu, length, d, wet = orbiter_body(prop, bay, ratio, fuel)
    bay_len = bay / (0.25 * math.pi * d * d)
    fixed = {
        "tanks and body": k * inp.tanks * (TANK_ORBITER["LOX"] * v_ox + TANK_ORBITER[fuel] * v_fu),
        "payload bay shell": k * inp.frame * fairing(math.pi * d * bay_len),
        "insulation": insulation(wet * 0.8, "LOX" if fuel in ("LCH4", "RP1") else "LH2"),
        "engines": rocket_engines(engines, thrust, eps, fuel, inp),
        "gimbals": engines * gimbal(thrust / engines, pc),
        "thrust structure": k * inp.frame * rocket_thrust_structure(thrust),
        "manoeuvring system": 0.12 * oms,            # tanks and thrusters, A
        "avionics, electrical": inp.systems * (avionics(gross) + electrical(gross, length)),
        "equipment": inp.systems * equipment(gross),
    }
    down = payload if inp.down is None else min(payload, inp.down)
    landing = 1.45 * total(fixed) + down
    for _ in range(12):                 # the wing carries its own mass
        area = landing / WING_LOAD_ORBITER
        span = math.sqrt(1.96 * area)
        parts = dict(fixed)
        lifted = [wing(landing, area, 1.96, 0.2, 0.11, 21.0, 5.25)]
        if pulled:
            lifted.append(wing(LIFTED_SHARE * gross, area, 1.96, 0.2, 0.11, 21.0,
                               1.5 * inp.pull_load))
        parts["wing"] = k * inp.frame * max(lifted)
        parts["fin"] = k * inp.frame * fin(0.13 * area)
        parts["thermal protection"] = inp.shield * thermal_protection(inp.tps_orbiter, wet, area)
        parts["landing gear"] = k * inp.gear * landing_gear(landing)
        parts["hydraulics"] = inp.systems * hydraulics(1.13 * area, length, span)
        close(parts, inp.margin_orbiter, inp.dry_orbiter)
        new = total(parts) + down       # must land with its payload after an abort
        if abs(new - landing) < 2e-4 * new:
            break
        landing = new
    return parts, area


# -------------------------------------------------- air-breathing first stage

# Mach 6 transport of [HASA table 3], column HYCAT-4: wing and fin geometry, S
JET_WING_LOAD = 100.0 * LB / FT2
JET_WING = dict(aspect=2.24, taper=0.13, thick=0.03, sweep_deg=50.0, ulf=3.75)
JET_MF = 1.12                            # skin temperature factor of the body, S
JET_FINENESS = 10.0                      # body length/diameter, A
JET_LENGTH = 2.5                         # body length / sqrt(wing area), from the
#                                          78 m and 142 ft span drawing of [BT1], A
TANK_JET = {"JP": 0.0176 * RHO["JP"],    # 1.76 % of kerosene, supersonic transport
            "LH2": 1.75 * LB / FT3}      # of [HASA table 12]; HYCAT-4 for hydrogen


def jet_body(gross, jp, lh2, volume=0.0):
    """Body length and wetted area of the runway stage; volume = other contents in m3."""
    area = gross / JET_WING_LOAD
    length = JET_LENGTH * math.sqrt(area)
    need = ((jp / RHO["JP"] + lh2 / RHO["LH2"]) * ULLAGE + volume) / 0.7     # 70 % filled, A
    hold = 0.8 * 0.25 * math.pi * length ** 3 / JET_FINENESS ** 2
    length *= max(1.0, need / hold) ** (1.0 / 3.0)
    return length, 0.8 * math.pi * length * length / JET_FINENESS


def jet_stage(gross, jp, lh2, jet_thrust, ram_thrust, inp=Inputs, scram_area=0.0, volume=0.0):
    """Parts of the runway first stage. gross = take-off mass with the orbiter.
    scram_area = intake of a separate scramjet duct, m2; the heat shield is then the
    heavier one, because the stage goes beyond the Mach 6 of the transport."""
    k = inp.structure * inp.structure_jet
    area = gross / JET_WING_LOAD
    length, wet = jet_body(gross, jp, lh2, volume)
    plan = JET_WING if inp.aspect is None else dict(JET_WING, aspect=inp.aspect)
    span = math.sqrt(plan["aspect"] * area)
    unit = inp.tps_glider if scram_area else inp.tps_jet
    parts = {
        "wing": k * inp.frame * wing(gross - jp - lh2, area, **plan),
        "body": k * inp.frame * body(length, length / JET_FINENESS, wet, JET_WING["ulf"], JET_MF),
        "fins": k * inp.frame * fin(0.16 * area),
        "thermal protection": inp.shield * thermal_protection(unit, wet, area),
        "landing gear": k * inp.gear * gear_for(gross, 0.4 * gross, inp),
        "tanks": k * inp.tanks * (TANK_JET["JP"] * jp / RHO["JP"]
                                  + TANK_JET["LH2"] * lh2 / RHO["LH2"]),
        "turbojets, intakes": inp.jets * jet_thrust / (G0 * inp.jet_tw),
        "ramjets": inp.jets * inp.ramjet_share * ram_thrust / G0,
        "thrust structure": k * inp.frame * jet_thrust_structure(jet_thrust),
        "hydraulics": inp.systems * hydraulics(1.16 * area, length, span),
        "avionics, electrical": inp.systems * (avionics(gross) + electrical(gross, length)),
        "equipment": inp.systems * equipment(gross),
    }
    if scram_area:
        parts["scramjets"] = inp.jets * inp.scram_unit * scram_area
    return close(parts, inp.margin_booster, inp.dry_jet)


# ------------------------------ winged rocket first stage, take-off from a runway

# integral tanks that are also the body, rocket booster of [HASA table 3], S
TANK_WINGED = {"LOX": 1.25 * LB / FT3, "LCH4": 1.25 * LB / FT3, "RP1": 1.25 * LB / FT3,
               "LH2": 1.0 * LB / FT3}
# Wing of a stack released by an aircraft, m2 per kg: NASA Point Design 2, 87 m2 for
# 138.3 t, 6.3e-4 [PD2]
CARRIED_WING = 6.0e-4


def winged_rocket_stage(gross, prop, ratio, fuel, thrust, eps, pc, engines, jp,
                        jet_thrust, inp=Inputs, carried=False, landing=0.0, pulled=True):
    """Parts of a rocket stage that lands on a runway. It also takes off from one,
    unless carried is True: then the gear is sized for landing, and the wing for the
    harder of landing and turning up with everything on board after the release
    (landing only when pulled is False)."""
    k = inp.structure
    v_ox = prop * ratio / (1.0 + ratio) / RHO["LOX"] * ULLAGE
    v_fu = prop / (1.0 + ratio) / RHO[fuel] * ULLAGE
    d = (1.15 * (v_ox + v_fu) / (0.85 * 0.25 * math.pi * 7.0)) ** (1.0 / 3.0)
    length, wet = 7.0 * d, 0.85 * math.pi * d * 7.0 * d      # body length/diameter 7, A
    area = gross / JET_WING_LOAD
    lifted = max(gross - prop - jp, LIFTED_SHARE * gross)
    wing_mass, gear = wing(lifted, area, **JET_WING), gear_for(gross, 0.3 * gross, inp)
    if carried:
        area = max(landing / WING_LOAD_ORBITER, CARRIED_WING * gross if pulled else 0.0)
        wing_mass = wing(landing, area, 1.96, 0.2, 0.11, 21.0, 5.25)
        if pulled:
            wing_mass = max(wing_mass, wing(LIFTED_SHARE * gross, area, 1.96, 0.2, 0.11, 21.0,
                                            1.5 * inp.pull_load))
        gear = landing_gear(landing)
    span = math.sqrt(JET_WING["aspect"] * area)
    parts = {
        "tanks and body": k * inp.tanks * (TANK_WINGED["LOX"] * v_ox + TANK_WINGED[fuel] * v_fu),
        "insulation": insulation(0.5 * wet, "LOX"),
        "wing": k * inp.frame * wing_mass,
        "fins": k * inp.frame * fin(0.16 * area),
        "thermal protection": inp.shield * thermal_protection(inp.tps_glider, wet, area),
        "landing gear": k * inp.gear * gear,
        "engines": rocket_engines(engines, thrust, eps, fuel, inp),
        "gimbals": engines * gimbal(thrust / engines, pc),
        "thrust structure": k * inp.frame * (rocket_thrust_structure(thrust)
                                             + jet_thrust_structure(jet_thrust) * (jet_thrust > 0)),
        "turbojets, intakes": inp.jets * jet_thrust / (G0 * inp.jet_tw),
        "jet fuel tanks": k * inp.tanks * TANK_JET["JP"] * jp / RHO["JP"],
        "hydraulics": inp.systems * hydraulics(1.16 * area, length, span),
        "avionics, electrical": inp.systems * (avionics(gross) + electrical(gross, length)),
        "equipment": inp.systems * equipment(gross - prop),
    }
    return close(parts, inp.margin_booster, inp.dry_stage)


# -------------------------------------------------------- subsonic carrier aircraft

# Two aircraft that flew and were designed for this work. An-225: 285 t empty, 275 t
# on top, 620 t at take-off [AN225, MAKS]; Stratolaunch Roc: 227 t empty, 250 t under
# the wing, 590 t at take-off [ROC]. Mean of the two, per kg carried, S
CARRIER_EMPTY = 0.5 * (285.0 / 275.0 + 226.8 / 250.0)
CARRIER_GROSS = 0.5 * (620.0 / 275.0 + 589.7 / 250.0)


def carrier(load, inp=Inputs):
    """Empty mass by part (shares of a large transport, A), take-off mass, fuel."""
    empty = CARRIER_EMPTY * load * inp.structure_carrier
    gross = CARRIER_GROSS * load + (empty - CARRIER_EMPTY * load)
    shares = {"wing": 0.30, "body": 0.24, "fins": 0.05, "landing gear": 0.10,
              "turbofans, nacelles": 0.16, "equipment": 0.15}
    return {name: s * empty for name, s in shares.items()}, gross, gross - empty - load


# ------------------------------------------------------------------ checks

def line(name, got, ref, note=""):
    print(f"  {name:40s} {got/1000:8.1f} t   {ref/1000:8.1f} t  {100*(got/ref-1):+6.0f} %  {note}")


def check_reading():
    """The relations as coded against the 'Model' column printed in [HASA]."""
    print("Reading check: coded relation, printed model column of [HASA]")
    line("Shuttle wing", wing(197447 * LB, 2751.6 * FT2, 1.96, .2, .11, 21, 5.25), 12523 * LB)
    line("HYCAT-4 wing", wing(611578 * LB, 9819.8 * FT2, 2.24, .13, .03, 50, 3.75), 110542 * LB)
    line("Supersonic transport wing",
         wing(349346 * LB, 8712.4 * FT2, 1.904, .096, .03, 58, 3.75), 80691 * LB)
    line("HYCAT-4 body", body(13.9, 1, 23982 * FT2, 3.75, 1.12), 105147 * LB, "factor 1.25 in")
    line("Shuttle body", body(5.12, 1, 10298 * FT2, 5.25, 1.12), 38028 * LB, "factor 1.25 in")
    line("HYCAT-4 landing gear", landing_gear(981981 * LB), 49776 * LB)
    line("HYCAT-4 thermal protection",
         thermal_protection(1.5 * LB / FT2, 23982 * FT2, 10438 * FT2), 33637 * LB)
    line("HYCAT-4 hydraulics",
         hydraulics(12009 * FT2, 391.5 * .3048, 148.3 * .3048), 1413 * LB)
    line("HYCAT-4 electrical", electrical(981981 * LB, 391.5 * .3048), 5144 * LB)


def check_flown():
    """Dry masses of stages that flew, no margin added."""
    print("\nFlown stages: relation (no growth margin), published dry mass")
    f9 = rocket_stage(410900, 2.33, "RP1", 8227e3, 16, 9.7e6, 9, 3.66, 139000, margin=0.0)
    line("Falcon 9 first stage, legs in", total(f9), 24700, "22.2 [LV25] to 27.2 [LV24]")
    f92 = rocket_stage(107500, 2.33, "RP1", 981e3, 165, 9.7e6, 1, 3.66, 25000,
                       recovery=False, margin=0.0)
    line("Falcon 9 second stage", total(f92), 4250, "4.0 [LV25] to 4.5 [LV24]")
    s1c = rocket_stage(4730675 * LB, 2.32, "RP1", 5 * 7775e3, 16, 6.9e6, 5, 10.06,
                       754000, recovery=False, margin=0.0)
    line("Saturn V S-IC", total(s1c), 287531 * LB, "[AP1]")
    s2 = rocket_stage(977166 * LB, 5.18, "LH2", 5141516, 27.5, 5.3e6, 5, 10.06,
                      214000, recovery=False, margin=0.0)
    line("Saturn V S-II", total(s2), 79714 * LB, "[AP1]")
    xb = jet_stage(542000 * LB, 288400 * LB, 0.0, 6 * 28000 * LBF, 0.0, Zero)
    line("XB-70 (Mach 3 aircraft)", total(xb), 253600 * LB, "[XB]")
    # 172 000 lb at take-off, 12 219 US gal of fuel, two J58 of 34 000 lbf [SR71]; its own
    # span2/area of 1.7. The wing loading and the length are those of the relation.
    sr = jet_stage(172000 * LB, 46255e-3 * RHO["JP"], 0.0, 2 * 34000 * LBF, 0.0, Blackbird)
    line("SR-71A (Mach 3.3 aircraft)", total(sr), 67500 * LB, "[SR71]")


class Zero(Inputs):
    margin_booster = margin_orbiter = 0.0


class Blackbird(Zero):
    aspect = 1.7


def check_studies():
    """Dry masses of studies that were never built, no margin on either side."""
    print("\nPaper studies: relation (no growth margin), study value without margin")
    b = jet_stage(1044906 * LB, 199112 * LB, 0.0, 8 * 78400 * LBF, 1.0e6 * LBF, Zero)
    line("NASA Beta II first stage", total(b), 366599 * LB, "[BT1]")
    g = 402337 * LB
    o, _ = orbiter(324525 * LB, 0.0, 10000 * LB, 2280e3, g, Zero, engines=1, pulled=True)
    line("NASA Beta II orbiter", total(o), 58915 * LB, "[BT1], crewed")
    dry = 17500.0
    b = winged_rocket_stage(130400.0, 109700.0, 2.6, "RP1", 212.6e3 * G0, 37.0, 25.0e6, 1, 1500.0,
                            1.5 * dry * G0 / 5.0, Zero, carried=True, landing=dry, pulled=False)
    line("Baikal fly-back rocket stage", total(b), dry, "[BAI] design, 17.2 to 17.8 t")
    g = 250000.0
    o, _ = orbiter(212000.0, 2500.0, 5000.0, 7.85e6, g, Zero, engines=4, pulled=True)
    line("Interim HOTOL (air-launched)", total(o), 33100, "[IH], payload assumed 5 t")
    g = 891795 * LB
    o, _ = orbiter(629496 * LB, 2930 * LB, 50000 * LB, 1e6 * LBF, g, Zero, engines=3, eps=35.0)
    line("General Dynamics orbiter", total(o), 195535 * LB, "[HASA table 9], jets out")


def main():
    check_reading()
    check_flown()
    check_studies()


if __name__ == "__main__":
    main()
