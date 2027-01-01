"""A range of vehicles: how to reach 35 786 km, what each one carries, what robots change.

    python calc/family.py            everything, with the checks first
    python calc/family.py check      the checks alone

Masses of the orbiters, of the rocket stage and of the carrier come from
calc/costs_inputs.tsv (written by compare.py), costs per flight from costs.py,
which is called and not changed. Marks: S sourced (FA ids in
sources/family-sources.tsv, others in calc/README.md and sources/), C calculated
here, A assumed. Everything printed is calculated. Standard library only.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import costs  # noqa: E402
from atmosphere import G0  # noqa: E402

MU = 3.986004418e14         # m3/s2, Earth, textbook
RE = 6378137.0              # m, equator, textbook
R_GEO = 42164.0e3           # m, 35 786 km above the equator, textbook
BIG, SMALL = "R1b_5t_1.00", "R1b_2t_1.00"     # the two orbiters in calc/costs_inputs.tsv
LOW = RE + 500.0e3          # m, orbit of requirements/mission.md, S
ENTRY = 120.0e3             # m, where entry speed is quoted, convention
DAY = 86400.0
SIGMA = 5.670374e-8         # W/m2/K4, textbook
K_HEAT = 1.75e-4            # stagnation heating, docs/reuse/airframe-and-thermal.md, S
EMISSIVITY = 0.85           # same page, S
EFFECTIVE = 0.02            # speed kept in reserve on every burn, as in [FA01], S


# ------------------------------------------------------------------ orbits

def vis(r, a):
    return math.sqrt(MU * (2.0 / r - 1.0 / a))


def turn(v1, v2, angle):
    return math.sqrt(max(v1 * v1 + v2 * v2 - 2.0 * v1 * v2 * math.cos(angle), 0.0))


def transfer(r1, r2, tilt_deg):
    """Two burns between circular orbits, plane change shared at best, m/s."""
    a, tilt = 0.5 * (r1 + r2), math.radians(tilt_deg)

    def burns(first):
        return (turn(vis(r1, r1), vis(r1, a), first * tilt),
                turn(vis(r2, a), vis(r2, r2), (1.0 - first) * tilt))
    share = min((i / 400.0 for i in range(401)), key=lambda s: sum(burns(s)))
    return burns(share)


def drop(r1, perigee, tilt_deg):
    """One burn from a circular orbit to an ellipse that dips to `perigee`."""
    a = 0.5 * (r1 + perigee)
    return turn(vis(r1, r1), vis(r1, a), math.radians(tilt_deg))


def entry_speed(r1, perigee=RE + 50.0e3):
    """Inertial speed at 120 km after that burn."""
    return vis(RE + ENTRY, 0.5 * (r1 + perigee))


def slow_transfer(r1, r2, tilt_deg):
    """Edelbaum: continuous low thrust between circular orbits, textbook."""
    v1, v2 = vis(r1, r1), vis(r2, r2)
    return math.sqrt(v1 * v1 + v2 * v2
                     - 2.0 * v1 * v2 * math.cos(0.5 * math.pi * math.radians(tilt_deg)))


def share_between(r1, r2, tilt_deg, low, high):
    """Share of a slow transfer, in speed change, spent between two altitudes."""
    v0, vf = vis(r1, r1), vis(r2, r2)
    half = 0.5 * math.pi * math.radians(tilt_deg)
    beta = math.atan2(math.sin(half), v0 / vf - math.cos(half))
    total = slow_transfer(r1, r2, tilt_deg)
    inside = 0
    for i in range(4000):
        s = (i + 0.5) / 4000.0 * total
        v = math.sqrt(v0 * v0 - 2.0 * v0 * s * math.cos(beta) + s * s)
        inside += low <= MU / (v * v) - RE <= high
    return inside / 4000.0


# ------------------------------------------------------------------ heat of the return

def glide_heating(v_entry, load_lift, ld, nose):
    """Shallowest glide that the lift can hold, from entry speed down. load_lift =
    m/(Cl S). The lift points down above orbital speed and up below it. Largest
    flux W/m2, its speed, heat load J/m2, largest slowing in g."""
    r = RE + 70.0e3
    top, at, heat, slow = 0.0, 0.0, 0.0, 0.0
    v, step = v_entry, 5.0
    while v > 1000.0:
        need = abs(MU / (r * r) - v * v / r)          # m/s2 that the lift must give
        rho = 2.0 * load_lift * need / (v * v)
        flux = K_HEAT * math.sqrt(rho / nose) * v ** 3
        drag = max(need / ld, 0.05)                   # m/s2, floor near orbital speed, A
        if flux > top:
            top, at = flux, v
        heat += flux * step / drag
        slow = max(slow, drag / G0)
        v -= step
    return top, at, heat, slow


def skin(flux):
    """Temperature in deg C of a wall that radiates all it receives."""
    return (flux / (EMISSIVITY * SIGMA)) ** 0.25 - 273.15


# ------------------------------------------------------------------ vehicles on file

def fleet_rows():
    """{vehicle: {stage: kg dry}} and propellants, read by the rules of costs.py."""
    fleet, _, placeholder = costs.load()
    if placeholder:
        raise SystemExit("calc/costs_inputs.tsv is missing: run compare.py first")
    return {v.name: v for v in fleet}


def dry(vehicle, stage):
    return sum(vehicle.mass[stage].values())


def loaded(name):
    """{(stage, propellant): kg} of one vehicle, from the same file."""
    return {(stage, item): value for vehicle, stage, kind, item, value
            in costs.read_rows(costs.INPUT)[0]
            if vehicle == name and (kind == "propellant" or item == "storable propellant")}


def rocket_fuel(name, stage):
    return sum(v for (where, item), v in loaded(name).items()
               if where == stage and item in ("LOX", "LH2", "LCH4"))


# Propellants: exhaust speed m/s, what is lost between the tanker and the tug
FUEL = {
    "hydrogen, oxygen": dict(c=0.99 * 4500.0, lost=0.05, leak=0.002),  # [FA01] S, A, A per day
    "methane, oxygen": dict(c=349.0 * 452.3 / 436.5 * G0, lost=0.03, leak=0.0005),  # RE44, A, A
    "storable": dict(c=320.0 * G0, lost=0.01, leak=0.0),                     # A, near [RE13]
}
LEFT = 0.01                 # propellant that stays in the tanks, A
CARGO = 5000.0              # kg to 500 km per orbiter flight, requirements/mission.md, S
TANKER_GEAR = 0.10          # share of the cargo taken by tank, pump and coupling, A
BETWEEN = 9.0               # days between two flights, requirements/mission.md, S

# Chemical tug. The design of [FA01] with its 20 % contingency weighs 4 307 kg
# without brake for 38 t of propellant: 1 200 kg + 8.5 % gives 4 430, C.
TUG_FIXED, TUG_SHARE = 1200.0, 0.085
BRAKE = 0.08                # brake / mass that enters; [FA01] 6.4 %, 7.6 with contingency


def chemical(up, down, fuel, tilt=28.5, brake=True):
    """Propellant and dry mass of a tug from 500 km to GEO and back, loads in kg."""
    c = FUEL[fuel]["c"] / (1.0 + EFFECTIVE)
    out = sum(transfer(LOW, R_GEO, tilt))
    if brake:                # dip into the air, then 130 m/s of trim and climb, A near [FA01]
        back, trim = drop(R_GEO, RE + 80.0e3, tilt), 130.0
    else:
        back, trim = out, 0.0
    prop = 5000.0
    for _ in range(200):
        base = TUG_FIXED + TUG_SHARE * prop + LEFT * prop
        low = base + down
        shield = BRAKE * low / (1.0 - BRAKE) if brake else 0.0
        home = (low + shield) * math.exp(trim / c)
        at_geo = home * math.exp(back / c) - down + up
        start = at_geo * math.exp(out / c)
        new = (start - base - shield - up) / (1.0 - LEFT)
        if new > 2.0e6:
            return None
        if abs(new - prop) < 1.0:
            break
        prop = new
    return dict(prop=prop, dry=TUG_FIXED + TUG_SHARE * prop + shield, start=start,
                out=out, back=back + trim)


def flights_for(prop, fuel, cargo=CARGO):
    """Orbiter flights that bring this much propellant, boil-off in waiting counted."""
    each = cargo * (1.0 - TANKER_GEAR) * (1.0 - FUEL[fuel]["lost"])
    n, held = 0, 0.0
    while held < prop and n < 500:
        held = held * (1.0 - FUEL[fuel]["leak"] * BETWEEN) + each
        n += 1
    return n


# Electric tug. AEPS, one 12 kW Hall string: 2 800 s, 57 % with its power unit
# (NASA figure), over 60 % (maker) [FA05], S.
EP_C, EP_EFF = 2800.0 * G0, 0.57
EP_BUS = 1100.0             # kg, structure, avionics, attitude control, docking, A
EP_PER_KW = 22.0            # kg per kW: array 12, thrusters and power units 8 [FA05], cooling 2, A
EP_TANK = 0.08              # tank / propellant, A
DARK = 0.12                 # time lost in shadow and pointing, A
EP_LIFE = 1770.0            # kg of xenon one 12 kW thruster is designed to burn [FA08], S


def electric(up, down, kw, tilt=28.5, lost_power=0.0):
    """Propellant, days each way and dry mass of an electric tug of this power."""
    dv = slow_transfer(LOW, R_GEO, tilt) * (1.0 + EFFECTIVE)
    grow = math.exp(dv / EP_C)
    thrust = 2.0 * EP_EFF * kw * 1000.0 * (1.0 - lost_power) / EP_C
    prop = 1000.0
    for _ in range(100):
        own = (EP_BUS + EP_PER_KW * kw + EP_TANK * prop) * 1.15        # 15 % margin, A
        low = own + LEFT * prop + down
        geo = low * grow
        start = (geo - down + up) * grow
        new = start - own - up
        if abs(new - prop) < 0.1:
            break
        prop = new
    days = [(m1 - m2) * EP_C / thrust / DAY / (1.0 - DARK)
            for m1, m2 in ((start, start / grow), (geo, low))]
    return dict(prop=prop, dry=own, start=start, up=days[0], down=days[1], dv=dv, thrust=thrust)


# ------------------------------------------------------------------ checks

def check():
    print("CHECKS on published cases (calculated, published, error)")

    def line(name, got, ref, unit, form="{:,.0f}"):
        print(f"  {name:58s}{form.format(got):>9s}{form.format(ref):>9s} {unit:5s}"
              f"{100.0 * (got / ref - 1.0):+6.1f} %")

    # 1. Flown: Inertial Upper Stage from the Shuttle to GEO, 2 268 kg [FA02]. Its
    #    inert mass is split in proportion to the two loaded motors (A).
    total, p1, p2, load = 14760.0, 9709.0, 2749.0, 2268.0
    inert = total - p1 - p2
    first = inert * 0.45
    m0 = total + load
    dv1 = 295.5 * G0 * math.log(m0 / (m0 - p1))
    m2 = m0 - p1 - first
    dv2 = 303.5 * G0 * math.log(m2 / (m2 - p2))
    need = sum(transfer(RE + 296.0e3, R_GEO, 28.5))
    line("1. IUS, flown: speed its masses give / speed needed to GEO", dv1 + dv2, need, "m/s")

    # 2. NASA design of a space-based tug with an air brake [FA01]: 38 t of hydrogen
    #    and oxygen, 6 039 kg left at the end with its contingency and residuals.
    c = 0.99 * 4500.0 / (1.0 + EFFECTIVE)
    low = RE + 370.0e3
    out, back = sum(transfer(low, R_GEO, 28.5)), drop(R_GEO, RE + 80.0e3, 28.5) + 91.0
    end, prop = 6039.0, 38000.0
    a, b = math.exp(out / c), math.exp(back / c)
    line("2. NASA tug, paper: load to GEO, stage back empty",
         ((prop + end) / a - end * b) / (1.0 - 1.0 / a), 13500.0, "kg")
    line("   same: load to GEO and back", (prop + end - end * a * b) / (a * b - 1.0), 7130.0, "kg")
    line("   same: speed to GEO / its budget", out, 4215.0, "m/s")

    line("   same: speed at 120 km on the way back", entry_speed(R_GEO, RE + 80.0e3), 10311.0, "m/s")

    # 3. Hottest wall of the Shuttle, 1 538 C on the carbon nose and wing edges [AT45].
    #    250 m2 and 40 deg [LV14]; 93 t at entry, lift coefficient 0.85 and nose of 0.65 m (A)
    top = glide_heating(entry_speed(RE + 300.0e3), 93000.0 / (0.85 * 250.0), 1.05, 0.65)[0]
    line("3. Shuttle: hottest wall, returning from 300 km", skin(top), 1538.0, "C")

    # 4. Slow transfer, published numerical solution [FA03]: 1 500 kg, 1 N, 6 000 s,
    #    300 km to GEO in the plane of the equator, 77.65 days
    dv = slow_transfer(RE + 300.0e3, R_GEO, 0.0)
    days = 1500.0 * (1.0 - math.exp(-dv / (6000.0 * G0))) * 6000.0 * G0 / 1.0 / DAY
    line("4. Slow transfer, numerical solution: time", days, 77.65, "days", "{:.2f}")


# ------------------------------------------------------------------ question 1

def question_orbiter(big):
    print("\n1. SHOULD THE WINGED ORBITER GO TO 35 786 KM?")
    print("  Speed from 500 km, m/s: start orbit tilt | up | back to the air | back with "
          "engines | slow, one way")
    for tilt in (0.0, 5.0, 28.5, 51.6):
        up = sum(transfer(LOW, R_GEO, tilt))
        print(f"    {tilt:5.1f} deg {up:8.0f} {drop(R_GEO, RE + 50e3, tilt):8.0f} {up:8.0f} "
              f"{slow_transfer(LOW, R_GEO, tilt):8.0f}")
    empty = dry(big, "orbiter")
    tank = rocket_fuel(BIG, "orbiter")
    c = 452.3 * G0 / (1.0 + EFFECTIVE)
    out, back = sum(transfer(LOW, R_GEO, 28.5)), drop(R_GEO, RE + 50.0e3, 28.5)
    print(f"  Orbiter: {empty/1000:.1f} t dry, tanks for {tank/1000:.1f} t of hydrogen and oxygen")
    for load in (0.0, 2000.0, 5000.0):
        low = (empty + load) * math.exp(100.0 / c) + LEFT * tank
        prop = low * (math.exp((out + back) / c) - 1.0)
        print(f"    {load/1000:.0f} t up and back: {prop/1000:5.1f} t of propellant in orbit, "
              f"{100*prop/tank:3.0f} % of its tanks, "
              f"{flights_for(prop, 'hydrogen, oxygen')} tanker flights")
    spare = c * math.log((empty + 400.0 + CARGO) / (empty + 400.0))
    v = vis(LOW, LOW) + spare - 60.0                    # 60 m/s kept to come down, A
    a = 1.0 / (2.0 / LOW - v * v / MU)
    print(f"    without refuelling, 5 t of propellant instead of cargo: {spare:.0f} m/s, "
          f"apogee {(2*a - LOW - RE)/1000:,.0f} km at most, load 0 t")

    print("  Return, same orbiter, 15.4 t at entry, nose of 0.5 m, 40 deg of incidence")
    length, width, wing = 20.0, 3.3, 44.0               # m, m2, architecture-comparison.md, S
    plan = 0.85 * length * width + 0.8 * wing           # m2, C, shares A
    angle = math.radians(40.0)                          # as the Shuttle [LV14], S
    cn = 2.0 * math.sin(angle) ** 2                     # Newtonian flat plate, textbook
    cl, cd = cn * math.cos(angle), cn * math.sin(angle) + 0.05
    mass = empty + CARGO
    print(f"    plan area {plan:.0f} m2, L/D {cl/cd:.2f}, m/(Cd S) {mass/(cd*plan):.0f} kg/m2")
    saved = []
    for name, r1 in (("500 km", LOW), ("35 786 km", R_GEO)):
        v = entry_speed(r1)
        top, at, heat, slow = glide_heating(v, mass / (cl * plan), cl / cd, 0.5)
        saved.append((v, top, heat))
        print(f"    from {name:10s} {v:6.0f} m/s, {top/1000:5.0f} kW/m2 at {at:5.0f} m/s, "
              f"wall {skin(top):5.0f} C, heat {heat/1e6:4.0f} MJ/m2, {slow:.2f} g")
    (v1, q1, h1), (v2, q2, h2) = saved
    print(f"    ratio: speed {v2/v1:.2f}, energy {(v2/v1)**2:.2f}, flux {q2/q1:.1f}, "
          f"heat {h2/h1:.1f}")
    limit = EMISSIVITY * SIGMA * (1650.0 + 273.15) ** 4
    print(f"    a wall at 1 650 C radiates {limit/1000:.0f} kW/m2; same flux from GEO needs a "
          f"nose of {0.5*(q2/limit)**2:.1f} m")


def question_tug(big):
    print("\n2. TUGS FROM 500 KM, 28.5 DEG, TO 35 786 KM AND BACK")
    low_cost, mid_cost = (costs.total(big, costs.same(c), 200) / 1e6 for c in (0, 1))
    print(f"  one orbiter flight: {low_cost:.0f} to {mid_cost:.0f} M$ at 200 flights (costs.py)")
    print("  a. chemical tug | load up, down t | propellant t | dry t | start t | "
          "flights: propellant + load | M$ per trip")
    cases = ((2.0, 0.0), (2.0, 2.0), (5.0, 0.0))
    for fuel, brake in (("hydrogen, oxygen", False), ("hydrogen, oxygen", True),
                        ("methane, oxygen", True), ("storable", True)):
        for up, down in cases:
            t = chemical(up * 1000, down * 1000, fuel, brake=brake)
            label = f"{fuel}, {'air brake' if brake else 'engines'}"
            if t is None:
                print(f"    {label:28s} {up:.0f}, {down:.0f}: does not close")
                continue
            n = flights_for(t["prop"], fuel)
            add = math.ceil(up * 1000 / CARGO)
            print(f"    {label:28s} {up:.0f}, {down:.0f} {t['prop']/1000:8.1f} {t['dry']/1000:6.1f}"
                  f" {t['start']/1000:7.1f} {n:6d} + {add}"
                  f"   {(n+add)*low_cost:5.0f} to {(n+add)*mid_cost:,.0f}")
    print("  near the equator (5 deg), hydrogen and oxygen, air brake, 2 t up:", end=" ")
    t = chemical(2000, 0, "hydrogen, oxygen", tilt=5.0)
    print(f"{t['prop']/1000:.1f} t, {flights_for(t['prop'], 'hydrogen, oxygen')} + 1 flights")

    print("  b. electric tug | load up, down t | propellant t | dry t | start t | days up, back |"
          " newton | orbiter loads")
    for kw in (25.0, 50.0, 100.0):
        for up, down in ((2.0, 0.0), (2.0, 2.0), (3.5, 0.0)):
            e = electric(up * 1000, down * 1000, kw)
            loads = (e["prop"] / (1.0 - TANKER_GEAR) / 0.99 + up * 1000) / CARGO
            print(f"    {kw:3.0f} kW {up:.1f}, {down:.1f} {e['prop']/1000:6.2f} {e['dry']/1000:6.2f}"
                  f" {e['start']/1000:6.1f} {e['up']:5.0f} {e['down']:5.0f} {e['thrust']:6.2f}"
                  f" {loads:6.2f}")
    e = electric(2000, 0, 50.0, tilt=5.0)
    print(f"    50 kW, 2.0 up, from 5 deg: {e['prop']/1000:.2f} t, {e['up']:.0f} + {e['down']:.0f} days")
    e = electric(2000, 0, 50.0)
    inner = share_between(LOW, R_GEO, 28.5, 1000e3, 8000e3)
    print(f"    speed change one way {slow_transfer(LOW, R_GEO, 28.5):.0f} m/s; share of the trip "
          f"between 1 000 and 8 000 km: {100*inner:.0f} %, so {inner*e['up']:.0f} days up and "
          f"{inner*e['down']:.0f} back at 50 kW")
    for loss in (0.05, 0.10, 0.20):
        trips = math.log(0.5) / math.log((1.0 - loss) ** 2)
        print(f"    array losing {100*loss:.0f} % per crossing: {100*(1-loss)**2:.0f} % left after one "
              f"round trip, half left after {trips:.1f}")

    print(f"    thrusters: 4 of 12 kW, designed for {EP_LIFE:,.0f} kg of xenon each [FA08]: worn out "
          f"after {4*EP_LIFE/e['prop']:.1f} round trips with 2 t up")
    grow = math.exp(e["dv"] / EP_C)
    for kw in (25.0, 50.0):
        own = (EP_BUS + EP_PER_KW * kw + EP_TANK * 1000.0) * 1.15
        print(f"    first trip, one way, everything in ONE flight of {CARGO/1000:.0f} t, {kw:.0f} kW: "
              f"{(CARGO/grow - own)/1000:.1f} t of servicer with the tug at 35 786 km, "
              f"{CARGO*(1-1/grow):,.0f} kg of propellant")
    rads = belt_dose(e["up"]), belt_dose(e["down"])
    print(f"    belt dose behind 4 mm of aluminium, upper estimate: {rads[0]/1000:.0f} krad up, "
          f"{rads[1]/1000:.0f} krad back at 50 kW")
    print(f"    price of 2 t to 35 786 km at one flight per trip: {low_cost/2:.0f} to {mid_cost/2:.0f} "
          "thousand $ per kg, tug and servicer not counted")

    print("  c. air brake in many passes: 4 t coming back, flux on a 1 ft sphere kept low")
    for area, note in ((60.0, "body and skirt"), (150.0, "open arrays of 50 kW")):
        for flux in (5e3, 50e3, 150e3):
            n, days, dv = many_passes(4000.0, 2.2 * area, flux)
            print(f"    {area:4.0f} m2 ({note}), {flux/1000:4.0f} kW/m2, wall {skin(flux):5.0f} C: "
                  f"{n:6,d} passes, {days:5.0f} days for {dv:.0f} m/s")


# Dose in the belts behind 4 mm of aluminium over the equator, rad a year in tissue
# [FA09]: 2.7 mSv/h at 1 000 km, 4.1e5 rad/year in the middle of the proton belt (3 000
# km), 3.1e5 in the electron belt (read near 20 000 km), back to the value of 1 000 km at
# 40 000 km. Straight lines between them in logarithms: no credit for the gap between
# the belts nor for the tilt of the orbit, so this is an upper estimate (C).
DOSE = ((500e3, 50.0), (1000e3, 2.37e3), (3000e3, 4.1e5), (20000e3, 3.1e5), (40000e3, 2.37e3))


def belt_dose(days):
    """rad for one slow crossing that lasts this many days, 28.5 deg to GEO."""
    v0, vf = vis(LOW, LOW), vis(R_GEO, R_GEO)
    half = 0.5 * math.pi * math.radians(28.5)
    beta = math.atan2(math.sin(half), v0 / vf - math.cos(half))
    total, dose = slow_transfer(LOW, R_GEO, 28.5), 0.0
    for i in range(2000):
        s = (i + 0.5) / 2000.0 * total
        z = MU / (v0 * v0 - 2.0 * v0 * s * math.cos(beta) + s * s) - RE
        for (z1, d1), (z2, d2) in zip(DOSE, DOSE[1:]):
            if z <= z2:
                x = math.log(max(z, z1) / z1) / math.log(z2 / z1)
                dose += math.exp(math.log(d1) + x * math.log(d2 / d1)) / 365.25 * days / 2000.0
                break
    return dose


def question_depot():
    """A tank that waits at 500 km and is filled flight after flight."""
    print("  d. depot in low orbit, hydrogen and oxygen, one tanker flight every 9 days")
    each = CARGO * (1.0 - TANKER_GEAR) * (1.0 - FUEL["hydrogen, oxygen"]["lost"])
    print(f"    {each/1000:.1f} t delivered per flight; tank for 20 t, dry: "
          f"{(TUG_FIXED + TUG_SHARE*20000)/1000:.1f} t (same rule as the tug), one flight")
    for need, job in ((chemical(2000, 2000, "hydrogen, oxygen")["prop"], "tug with air brake"),
                      (chemical(2000, 2000, "hydrogen, oxygen", brake=False)["prop"], "tug, engines only")):
        cells = []
        for leak in (0.0005, 0.002, 0.01, 0.02):
            held, n = 0.0, 0
            while held < need and n < 60:
                held, n = held * (1.0 - leak) ** BETWEEN + each, n + 1
            cells.append(f"{100*leak:g} %: " + (f"{n} flights, {(n-1)*BETWEEN:.0f} days" if n < 60
                                               else "never full"))
        print(f"    {need/1000:.0f} t for the {job}, by loss a day: " + "; ".join(cells))


def many_passes(mass, cda, flux, target=LOW):
    """Passes and days to lower the apogee from GEO to 500 km, flux held on a 1 ft
    sphere. The speed lost in one pass is that of an exponential atmosphere, scale
    height 7 km near 100 km (A); density is free, no weather. At most 1/30 of the
    job per pass, to stay in control (A)."""
    rp, scale = RE + 100.0e3, 7.0e3
    ra, n, time, spent = R_GEO, 0, 0.0, 0.0
    whole = vis(rp, 0.5 * (rp + R_GEO)) - vis(rp, 0.5 * (rp + target))
    while ra > target and n < 200000:
        a = 0.5 * (ra + rp)
        e = (ra - rp) / (ra + rp)
        v = vis(rp, a)
        rho = (flux / (K_HEAT * v ** 3)) ** 2 * 0.3048
        path = math.sqrt(2.0 * math.pi * rp * scale * (1.0 + e) / max(e, 0.02))
        dv = min(0.5 * rho * v * cda / mass * path, whole / 30.0)
        time += 2.0 * math.pi * math.sqrt(a ** 3 / MU)
        v -= dv
        spent += dv
        a = 1.0 / (2.0 / rp - v * v / MU)
        ra = 2.0 * a - rp
        n += 1
    return n, time / DAY, spent


def question_range(fleet):
    print("\n3. THE RANGE")
    big, small = fleet[BIG], fleet[SMALL]
    o5, o2 = dry(big, "orbiter"), dry(small, "orbiter")
    top5 = o5 + big.payload + rocket_fuel(BIG, "orbiter") + big.propellant["STORABLE"]
    top2 = o2 + small.payload + rocket_fuel(SMALL, "orbiter") + small.propellant["STORABLE"]
    stage, prop5 = dry(big, "rocket stage"), rocket_fuel(BIG, "booster")
    drop5 = stage + prop5 + top5
    ratio = drop5 / (stage + LEFT * prop5 + top5)          # same speed from the stage
    left = stage + LEFT * prop5 + top2
    prop2 = left * (ratio - 1.0)
    drop2 = stage + prop2 + top2
    jet = loaded(BIG)["booster", "JP"] * drop2 / drop5     # in proportion, A
    print(f"  cargo orbiter on the stage: {top5/1000:.1f} t, stage {stage/1000:.1f} t dry with "
          f"{prop5/1000:.0f} t of propellant, {drop5/1000:.0f} t released")
    print(f"  small orbiter {top2/1000:.1f} t on the SAME stage: {prop2/1000:.0f} t of propellant "
          f"({100*prop2/prop5:.0f} % full), {drop2/1000:.0f} t released, take-off "
          f"{(dry(big, 'carrier aircraft') + drop2 + jet)/1000:.0f} t with the same carrier; "
          f"{small.gross/1000:.0f} t with a carrier and a stage of its own")
    print(f"  thrust: the 3 engines of the cargo orbiter would be {3.0*top2/top5:.1f} on the small one")
    parts = small.mass["orbiter"]
    print("  dry mass of the small orbiter by price class, kg: "
          + ", ".join(f"{k} {m:.0f}" for k, m in parts.items()))
    shared = sum(parts.get(k, 0.0) for k in ("systems", "rocket engines"))
    tiles = parts.get("thermal protection", 0.0)
    print(f"  common with the cargo one: engines and systems {100*shared/o2:.0f} %, with heat "
          f"shield pieces {100*(shared+tiles)/o2:.0f} % of its dry mass")
    print("  Endurance: energy for 2 kW all day, fuel cell 0.4 kg/kWh (docs/reuse/onboard-systems.md)")
    for days in (3, 7, 30, 270):
        print(f"    {days:3d} days: {48*days:6,d} kWh, {0.4*48*days:6,.0f} kg of reactants")
    print(f"    solar array for 2 kW in low orbit, day and night: {array(2000.0):.0f} m2")


def array(watts):
    """m2 for a steady load in low orbit: 62 % of light, 1 361 W/m2, cells 28 %,
    losses 35 % in ageing, pointing and battery (A)."""
    return watts / (0.62 * 1361.0 * 0.28 * 0.65)


def question_cleaning():
    print("\n4. CLEANING LOW ORBITS")
    c = 320.0 * G0
    for z in (600e3, 800e3, 1000e3):
        r = RE + z
        slow = vis(RE + 350e3, RE + 350e3) - vis(r, r)
        direct = drop(r, RE + 50e3, 0.0)
        both = sum(transfer(RE + 350e3, r, 0.0))
        print(f"  {z/1000:5.0f} km: to 350 km {slow:4.0f} m/s, aimed at the ocean {direct:4.0f} m/s, "
              f"climb back for the next one {both:4.0f} m/s")
    own, body = 1500.0, 3000.0       # kg, servicer and a dead rocket stage of 3 t [FA20], S
    for name, speed in (("storable", c), ("electric", EP_C)):
        r = RE + 800e3
        down = vis(RE + 350e3, RE + 350e3) - vis(r, r)
        mass, fuel, n = own + 1000.0, 1000.0, 0
        while True:
            used = (mass + body) * (1.0 - math.exp(-down * 1.1 / speed))
            used += (mass - used) * (1.0 - math.exp(-down * 1.1 / speed))
            if used > fuel:
                break
            mass, fuel, n = mass - used, fuel - used, n + 1
        print(f"  servicer of {own/1000:.1f} t with 1 t of {name} propellant: {n} stages of 3 t moved "
              "from 800 to 350 km, same orbit plane")
    print(f"  radio to 35 786 km and back: {2*(R_GEO-RE)/299792458.0:.2f} s")
    for di in (1.0, 5.0):
        print(f"  plane change of {di:.0f} deg at 800 km: "
              f"{2*vis(RE+800e3, RE+800e3)*math.sin(math.radians(di)/2):.0f} m/s")


def question_ground(big):
    print("\n5. ROBOTS ON THE GROUND (costs.py, its knobs only)")
    wage = costs.WAGE / 1700.0
    shuttle = 750e3 * wage / 1e6
    print(f"  Shuttle, 750 000 hours per flight [LV03] at {wage:.0f} $ an hour: {shuttle:.0f} M$")
    print(f"  Falcon 9 booster, 0.25 M$ [LV28] to 1 M$ [EC21] of work between flights: at most "
          f"{0.25e6/wage:,.0f} to {1e6/wage:,.0f} hours, if all of it were labour at this wage")
    for c, name in enumerate(costs.CASE):
        item, info = costs.cost(big, costs.same(c), 200)
        staff = costs.STAFF[c] * info["years"] * 1700.0 / 200.0
        print(f"  {name:7s} upkeep {item['refurbishment']/1e6:5.2f} M$ per flight, so "
              f"{0.7*item['refurbishment']/wage:8,.0f} hours if 70 % is labour; permanent staff "
              f"{staff:8,.0f} hours per flight at 200 flights")
    print("  cost per flight, M$ | narrow: labour is 70 % of upkeep | wide: and half of the staff")
    for c, name in enumerate(costs.CASE):
        for n in (200, 1000):
            base = costs.total(big, costs.same(c), n) / 1e6
            years = costs.cost(big, costs.same(c), n)[1]["years"]
            cells = []
            for cut in (0.3, 0.6, 0.9):
                hands = costs.total(big, costs.same(c), n, costs.Knobs(upkeep=1 - 0.7 * cut)) / 1e6
                wide = costs.total(big, costs.same(c), n,
                                   costs.Knobs(upkeep=1 - 0.7 * cut, staff=1 - 0.5 * cut)) / 1e6
                cells.append(f"-{100*cut:.0f} %: {hands:6.1f} / {wide:6.1f} ({100*(wide/base-1):+.0f} %)")
            print(f"  {name:7s}{n:5d} flights {base:6.1f} | " + " | ".join(cells)
                  + f" | robots worth {(base-wide)*n/years:.0f} M$ a year at most")
    mixed = dict(costs.same(1), upkeep=2)
    print("  middle case, but upkeep as high as a Shuttle-like heat shield (high case):")
    for n in (200, 1000):
        base = costs.total(big, mixed, n) / 1e6
        cut = [costs.total(big, mixed, n, costs.Knobs(upkeep=1 - 0.7 * x)) / 1e6 for x in (.3, .6, .9)]
        print(f"    {n} flights {base:.1f}, hands-on hours cut by 30, 60, 90 %: "
              + ", ".join(f"{x:.1f}" for x in cut))


def main():
    check()
    if "check" in sys.argv[1:]:
        return
    fleet = fleet_rows()
    big = fleet[BIG]
    question_orbiter(big)
    question_tug(big)
    question_depot()
    question_range(fleet)
    question_cleaning()
    question_ground(big)


if __name__ == "__main__":
    main()
