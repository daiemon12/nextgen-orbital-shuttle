"""Flow path of the combined-cycle nacelle, and check of its parameter table.

One module: one turbojet above one ramjet/scramjet duct, one set of ramps, one
common expansion ramp. The inputs are read in requirements/nacelle-parameters.tsv
(every row whose status is not C); every row marked C is calculated again here and
compared. The program stops with an error when one row differs by more than 0.5 %,
lies outside its own limits, or breaks a rule of the nacelle.

    python calc/nacelle.py            validation, flight points, walls, table check
    python calc/nacelle.py update     same, and writes the calculated rows again

Axes: x aft from the tip of the first ramp, y down from the vehicle skin, mm in
the table and m in this file. Two-dimensional flow, constant width.
Sources: report number, or id in brackets listed in calc/README.md and
sources/*.tsv. Marks: M measured, A announced, E estimated by someone
else, C calculated here, S assumed here.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import engines as E  # noqa: E402
import trajectory as T  # noqa: E402
from atmosphere import G0, R_AIR, altitude_for_q, exact  # noqa: E402

TABLE = os.path.join(HERE, "..", "requirements", "nacelle-parameters.tsv")
G = 1.4
TOLERANCE = 0.005           # relative, calculated row against the table

# Assumptions that shape the calculation but are not dimensions. All S unless noted.
TAKE_OFF_MASS = 575e3       # kg, whole vehicle, requirements/mission.md
M_ON = 1.1                  # duct lit as a helper; near Mach 1 in NTRS 19880006429
M_FUEL = M_ON               # hydrogen in the duct from there; 4.0 = kerosene below Mach 4
M_FULL = 1.5                # the turbojet takes its full corrected flow up to here
LAST_FLOW = 0.45            # corrected flow left at the hand-over / static
T_BURNER = 2500.0           # K, burner exit in ramjet mode
BLEED_LOW = 0.10            # bleed of the turbojet inlet; 0.1023 in CR-2008-215214
BLEED_HIGH = 0.05           # bleed of the ramjet inlet, share of its air
VISCOUS = 0.90              # extra pressure loss of the boundary layers, duct inlet
M_THROAT = 1.3              # turbojet inlet throat; 1.3 to 1.5 in CR-2008-215214
BEND = 4.0                  # bend length / throat height, from the cowl angle to level
BACK_PRESSURE = 0.5         # pressure rise held by the isolator / that of a normal shock
THETA, RE_THETA = 0.005, 1e4        # boundary layer entering the isolator, S
SAFETY = 1.5                # on burst pressure, NASA-STD-5012 [S01]
FRAME_STRESS = 550.0        # MPa, Haynes 282, rupture in 1 000 h at 649 C: 552 [M04]
PIN_SHEAR = 500.0           # MPa, nickel alloy pin below 650 C, S
EXPANSION, T_STRUCTURE = 14e-6, 800.0       # 1/K and K, hot nickel structure
MARGIN = 1.30               # least thrust / drag accepted up to separation
GAS_LIMIT = 2150.0          # K, afterburner; 2 100 K [CC02], with the error of the method


# ------------------------------------------------------------ gas dynamics

def turning(mach, beta):
    """Flow turning behind an oblique shock of angle beta, radians."""
    s = (mach * math.sin(beta)) ** 2
    return math.atan(2.0 / math.tan(beta) * (s - 1.0)
                     / (mach * mach * (G + math.cos(2.0 * beta)) + 2.0))


def shock(mach, degrees):
    """Weak oblique shock: Mach after, total pressure ratio, shock angle from the
    incoming flow (rad), static pressure ratio. None when the shock detaches."""
    if degrees < 1e-9:
        return mach, 1.0, math.asin(1.0 / mach), 1.0
    theta, low, high = math.radians(degrees), math.asin(1.0 / mach), 0.5 * math.pi
    a, b = low, high                        # strongest turning: golden section
    for _ in range(60):
        c, d = a + 0.382 * (b - a), a + 0.618 * (b - a)
        a, b = (c, b) if turning(mach, c) < turning(mach, d) else (a, d)
    top = 0.5 * (a + b)
    if theta >= turning(mach, top):
        return None
    for _ in range(60):
        mid = 0.5 * (low + top)
        low, top = (mid, top) if turning(mach, mid) < theta else (low, mid)
    beta = 0.5 * (low + top)
    n2 = (mach * math.sin(beta)) ** 2
    jump = 1.0 + 2.0 * G / (G + 1.0) * (n2 - 1.0)
    after = math.sqrt((1.0 + 0.2 * n2) / (G * n2 - 0.2)) / math.sin(beta - theta)
    total = (2.4 * n2 / (2.0 + 0.4 * n2)) ** 3.5 * jump ** -2.5
    return after, total, beta, jump


def train(mach, angles):
    """Series of shocks; angles = flow direction after each one, degrees.
    Returns Mach after the last, product of the total pressure ratios, static ratio."""
    total, static, before = 1.0, 1.0, 0.0
    for a in angles:
        r = shock(mach, abs(a - before))
        if r is None:
            return None
        mach, total, static, before = r[0], total * r[1], static * r[3], a
    return mach, total, static


def area_ratio(mach):
    """A/A* of the mass flow equation."""
    return ((1.0 + 0.2 * mach * mach) / 1.2) ** 3.0 / mach


def starting_contraction(mach):
    """Largest internal contraction that swallows a normal shock."""
    m2 = mach * mach
    loss = (6.0 * m2 / (m2 + 5.0)) ** 3.5 * (6.0 / (7.0 * m2 - 1.0)) ** 2.5
    return area_ratio(mach) * loss


def ramp_points(mach, angles, height):
    """Ramps whose shocks all meet a lip at this height: corners (x, y), lip x."""
    r = shock(mach, angles[0])
    lip = height / math.tan(r[2])
    points, now = [(0.0, 0.0)], r[0]
    for before, after in zip(angles, angles[1:]):
        r = shock(now, after - before)
        up, wall = math.tan(r[2] + math.radians(before)), math.tan(math.radians(before))
        x0, y0 = points[-1]
        x = (height - y0 + x0 * wall - lip * up) / (wall - up)
        points.append((x, y0 + (x - x0) * wall))
        now = r[0]
    return points, lip


def captured(mach, angles, points, at):
    """Height, in the free stream, of the streamline that reaches the point `at`."""
    lines, now, before = [], mach, 0.0
    for a, (x0, y0) in zip(angles, points):
        r = shock(now, a - before)
        if r is None:
            return None
        lines.append((x0, y0, math.tan(r[2] + math.radians(before)), math.tan(math.radians(a))))
        now, before = r[0], a
    x, y = at
    for x0, y0, up, wall in reversed(lines):
        if y < y0 + (x - x0) * up - 1e-9:       # behind this shock: go back to it
            back = (y - wall * x - y0 + up * x0) / (up - wall)
            x, y = back, y0 + (back - x0) * up
    return y


def recovery(mach):
    """Standard inlet recovery of MIL-E-5008B, as in engines.py; above Mach 5 the
    second part of the same curve, 800 / (M^4 + 935), from memory, S."""
    return E.recovery(mach) if mach <= 5.0 else 800.0 / (mach ** 4 + 935.0)


# ----------------------------------------------------- ramjet and scramjet duct

# Stream thrust analysis with constant properties. Values of the usual textbook
# example, quoted from memory and not checked on the book, S: efficiencies of compression,
# burning and expansion 0.90, heat capacities 1 090 and 1 510 J/(kg K).
CP_AIR, CP_GAS, R_GAS = 1090.0, 1510.0, 289.3
EFF_IN, EFF_BURN, EFF_OUT = 0.90, 0.90, 0.90
FRICTION = 0.1              # wall friction of the burner, same example
FUEL = {"hydrogen": (119.954e6, 0.0291), "kerosene": (43.2e6, 0.0675)}
GAS = CP_GAS / (CP_GAS - R_GAS)
CHOKE = math.sqrt(GAS / R_GAS) * (2.0 / (GAS + 1.0)) ** ((GAS + 1.0) / (2.0 * (GAS - 1.0)))
BURNER_LOSS = 0.10          # total pressure lost by the subsonic burner [CC H5]


def expand(flow, fuel, v4, t4, p4, p0, exit_area):
    """Exit temperature, speed, pressure and area used: full expansion, or the
    largest area available."""
    def state(p):
        t9 = t4 * (1.0 - EFF_OUT * (1.0 - (p / p4) ** (R_GAS / CP_GAS)))
        v9 = math.sqrt(v4 * v4 + 2.0 * CP_GAS * (t4 - t9))
        return t9, v9, (flow + fuel) * R_GAS * t9 / (p * v9)

    if p4 <= p0:
        return t4, v4, p0, 0.0
    low, high = p0, p4
    if state(p0)[2] > exit_area:
        for _ in range(60):
            mid = math.sqrt(low * high)
            low, high = (mid, high) if state(mid)[2] > exit_area else (low, mid)
    t9, v9, area = state(low)
    return t9, v9, low, area


def scram(mach, t0, p0, flow, rich, kind, psi, exit_area):
    """Burning in a supersonic stream after compression T3/T0 = psi."""
    heat, stoich = FUEL[kind]
    f = rich * stoich
    v0 = mach * math.sqrt(G * R_AIR * t0)
    v3 = math.sqrt(v0 * v0 - 2.0 * CP_AIR * t0 * (psi - 1.0))
    t3, p3 = psi * t0, p0 * (psi / (psi * (1.0 - EFF_IN) + EFF_IN)) ** (CP_AIR / R_GAS)
    v4 = v3 * ((1.0 + 0.5 * f) / (1.0 + f) - FRICTION / (2.0 * (1.0 + f)))
    t4 = t3 / (1.0 + f) * (1.0 + (EFF_BURN * f * heat + f * CP_GAS * 222.0
                                  + (1.0 + 0.25 * f) * v3 * v3 / 2.0) / (CP_GAS * t3)) \
        - v4 * v4 / (2.0 * CP_GAS)
    _, v9, p9, area = expand(flow, f * flow, v4, t4, p3, p0, exit_area)
    thrust = (1.0 + f) * flow * v9 + (p9 - p0) * area - flow * v0
    return {"thrust": thrust, "fuel": f * flow, "isp": thrust / (f * flow * G0),
            "flow": flow, "t4": t4, "p": p3, "rich": rich, "area": area, "limit": "capture"}


def ram(mach, t0, p0, flow, kind, t4_max, throat, burner, exit_area):
    """Subsonic burning. The air is the smallest of: captured, passed by the inlet
    throat, passed by the burner exit when it chokes."""
    heat, stoich = FUEL[kind]
    v0 = mach * math.sqrt(G * R_AIR * t0)
    tt = t0 + v0 * v0 / (2.0 * CP_AIR)
    pt = p0 * (1.0 + 0.2 * mach * mach) ** 3.5
    f = min(stoich, CP_GAS * (t4_max - tt) / (EFF_BURN * heat - CP_GAS * (t4_max - 222.0)))
    t4 = (CP_GAS * tt + EFF_BURN * f * heat + f * CP_GAS * 222.0) / ((1.0 + f) * CP_GAS)
    p4 = pt * recovery(mach) * (1.0 - BURNER_LOSS)
    limit = "capture"
    # half of the pressure loss is taken before the throat, 2 % of blockage: S
    most = 0.0404 * 0.98 * pt * math.sqrt(recovery(mach)) * throat \
        / math.sqrt(t0 * (1.0 + 0.2 * mach * mach))
    if most < flow:
        flow, limit = most, "inlet throat"
    most = p4 * burner * CHOKE / math.sqrt(t4) / (1.0 + f)
    if most < flow:
        flow, limit = most, "burner exit"
    _, v9, p9, area = expand(flow, f * flow, 0.0, t4, p4, p0, exit_area)
    thrust = max(0.0, (1.0 + f) * flow * v9 + (p9 - p0) * area - flow * v0)
    return {"thrust": thrust, "fuel": f * flow, "isp": thrust / (f * flow * G0),
            "flow": flow, "t4": t4, "p": p4, "rich": f / stoich, "area": area, "limit": limit}


# ------------------------------------------------------------- validation

def validate():
    """Two checks on published hardware: 1 % on the geometry of an inlet, 15 % on the
    impulse of a measured engine. The limits were written after exploratory runs."""
    print("1. Validation")
    # Mach 7 and Mach 4 over-under inlet, a calculated design: NASA CR-2008-215214
    ramps, corners = (6.5, 12.5, 19.5), ((0.0, 0.0), (2.36514, 0.26947), (3.38958, 0.49658))
    worst = 0.0
    rows = []
    for n, (m_ref, p_ref) in enumerate(((5.84, 0.900), (5.06, 0.854), (4.34, 0.808)), 1):
        m, p, _ = train(7.0, ramps[:n])
        rows += [(f"Mach after ramp {n}", m, m_ref), (f"recovery after ramp {n}", p, p_ref)]
    m, p, _ = train(7.0, ramps + (8.5,))
    rows += [("Mach after the cowl shock", m, 3.46), ("recovery after it", p, 0.715)]
    points, lip = ramp_points(7.0, ramps, 1.0)
    rows += [("start of ramp 2 / lip height", points[1][0], 2.36514),
             ("start of ramp 3 / lip height", points[2][0], 3.38958),
             ("lip station / lip height", lip, 4.29544),
             ("turbine duct capture at Mach 4",
              captured(4.0, ramps[:2], corners[:2], (3.330, 0.765)), 0.5719)]
    for name, ours, ref in rows:
        err = 100.0 * (ours / ref - 1.0)
        worst = max(worst, abs(err))
        print(f"   {name:34s}{ours:8.4f}{ref:9.4f}{err:+7.2f} %")
    print(f"   inlet, NASA CR-2008-215214: largest error {worst:.2f} %, limit 1 %")
    assert worst < 1.0, "inlet geometry does not reproduce CR-2008-215214"

    # Hydrogen ramjet/scramjet tested in a tunnel, stoichiometric [V14]. Exit area
    # 512.389 in2 over the area of the 18 in cowl. Compression from the throat Mach
    # number of about 2.46 read at Mach 6 (damaged scan), kept for the three speeds.
    ratio = 512.389 / (math.pi * 81.0)
    psi = (1.0 + 0.2 * 36.0) / (1.0 + 0.2 * 2.457 ** 2)
    errors = []
    for mach, tt, isp_ref in ((5.1, 2210.0 / 1.8, 2740.0), (6.0, 2998.0 / 1.8, 2360.0),
                              (7.25, 3000.0 / 1.8, 2170.0)):
        t0, p0 = tt / (1.0 + 0.2 * mach * mach), 1000.0
        flow = p0 / (R_AIR * t0) * mach * math.sqrt(G * R_AIR * t0)     # per m2 of cowl
        isp = [scram(mach, t0, p0, flow, 1.0, "hydrogen", k, ratio)["isp"]
               for k in (psi, 3.0, 4.5)]
        errors.append(100.0 * (isp[0] / isp_ref - 1.0))
        print(f"   Mach {mach:4.2f}: impulse {isp[0]:5.0f} s, measured {isp_ref:4.0f} s, "
              f"{errors[-1]:+5.1f} % (from {isp[1]:.0f} to {isp[2]:.0f} s if the unknown "
              "compression T3/T0 goes from 3.0 to 4.5)")
    print(f"   engine, NASA TM X-72822 [V14]: largest error {max(map(abs, errors)):.1f} %, limit 15 %")
    assert max(map(abs, errors)) < 15.0, "impulse does not reproduce V14"
    return worst, max(map(abs, errors))


# ------------------------------------------------------------- the table

COLUMNS = "name symbol value unit min max status source_or_formula drives".split()


def read_table():
    with open(TABLE, encoding="utf-8") as f:
        lines = [line.rstrip("\n").split("\t") for line in f if line.strip()]
    assert lines[0] == COLUMNS, f"columns of the table: {lines[0]}"
    rows = []
    for n, line in enumerate(lines[1:], 2):
        assert len(line) == len(COLUMNS), f"line {n}: {len(line)} columns"
        rows.append(dict(zip(COLUMNS, line)))
    names = [r["symbol"] for r in rows]
    assert len(names) == len(set(names)), "a symbol appears twice"
    return rows


def write_table(rows):
    with open(TABLE, "w", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(COLUMNS) + "\n")
        for r in rows:
            f.write("\t".join(r[c] for c in COLUMNS) + "\n")


class Nacelle:
    """Inputs of the table in SI units, then everything that follows from them."""

    def __init__(self, rows):
        self.v = {r["symbol"]: float(r["value"]) for r in rows if r["status"] != "C"}
        self.out, self.used = {}, set()
        self.inlet()
        self.turbojet_path()
        self.high_speed_duct()
        self.nozzle()
        self.structure()

    def __getitem__(self, key):
        self.used.add(key)
        return self.out[key] if key in self.out else self.v[key]

    def mm(self, key):
        return self[key] / 1000.0

    # ---------------------------------------------------- inlet, high speed side
    def inlet(self):
        o, s = self.out, self
        self.angles = (s["th_1"], s["th_2"], s["th_3"])
        self.width, self.height = s.mm("W_d"), s.mm("H_c")
        self.capture = self.width * self.height
        self.points, self.lip = ramp_points(s["M_sol"], self.angles, self.height)
        (x2, y2), (x3, y3) = self.points[1:]
        m3, p3, _ = train(s["M_sol"], self.angles)
        self.m_lip = m3
        cowl = shock(m3, s["th_3"] - s["th_c"])
        down = math.tan(math.radians(s["th_3"]) - cowl[2])      # cowl shock, from the lip
        wall = math.tan(math.radians(s["th_3"]))
        x = (self.height - y3 + x3 * wall - self.lip * down) / (wall - down)
        self.shoulder = (x, y3 + (x - x3) * wall)
        last = shock(cowl[0], s["th_c"])
        self.m_iso = last[0]
        total = p3 * cowl[1] * last[1] * VISCOUS
        self.psi = (1.0 + 0.2 * s["M_sol"] ** 2) / (1.0 + 0.2 * last[0] ** 2)
        contraction = area_ratio(s["M_sol"]) * total / area_ratio(last[0])
        self.throat = self.capture / contraction
        entry = (self.height - (y3 + (self.lip - x3) * wall)) * math.cos(math.radians(s["th_3"]))
        self.internal = entry * self.width / self.throat
        o.update(A_c=self.capture, x_r2=1000 * x2, y_r2=1000 * y2, x_r3=1000 * x3, y_r3=1000 * y3,
                 x_lip=1000 * self.lip, x_sh=1000 * x, y_sh=1000 * self.shoulder[1],
                 CR_hs=contraction, h_th=1000 * self.throat / self.width, CR_int=self.internal,
                 L_cf=1000 * (x - self.lip) / math.cos(math.radians(s["th_c"])))

    # -------------------------------------------------- turbojet and its own inlet
    def jet(self, mach, q):
        """Turbojet at one flight point: thrust from engines.py, air from the
        corrected flow law, gas temperature from the heat of the fuel."""
        z = altitude_for_q(mach, q) if mach > 0.0 else 0.0
        t0, p0, _, a = exact(z)
        tt = t0 * (1.0 + 0.2 * mach * mach)
        pt = p0 * (1.0 + 0.2 * mach * mach) ** 3.5
        face = pt * E.recovery(mach)
        law = 1.0                       # full corrected flow up to Mach M_tb, then
        if mach > M_FULL:         # straight line in 1/sqrt(Tt) to k_wc
            def cold(m):
                t = exact(altitude_for_q(m, 1000 * self["q_max"]))[0]
                return (t * (1.0 + 0.2 * m * m)) ** -0.5
            top = cold(M_FULL)
            law = 1.0 - (1.0 - LAST_FLOW) * (top - tt ** -0.5) / (top - cold(self["M_h1b"]))
        flow = self["Wc_tj"] * law * face / 101325.0 / math.sqrt(tt / 288.15)
        thrust = 1000 * self["F_tj"] * (E.turbojet_ratio(mach, p0) if mach > 0.0 else 1.0)
        fuel = thrust / (G0 * E.turbojet_isp(mach))
        t8 = (flow * CP_GAS * tt + fuel * (0.9 * 43.2e6 + CP_GAS * 222.0)) \
            / ((flow + fuel) * CP_GAS)
        v9 = (thrust + flow * mach * a) / (flow + fuel)
        drop = v9 * v9 / (2.0 * CP_GAS * t8 * EFF_OUT)
        p8 = p0 * (1.0 - drop) ** (-CP_GAS / R_GAS)
        throat = (flow + fuel) * math.sqrt(t8) / (CHOKE * p8)
        return {"thrust": thrust, "flow": flow, "fuel": fuel, "t8": t8, "p8": p8, "a8": throat,
                "face": face, "tt": tt, "pt": pt, "npr": p8 / p0}

    def low_throat(self, mach, q):
        """Height needed at the throat of the turbojet inlet."""
        j = self.jet(mach, q)
        air = j["flow"] * (1.0 + BLEED_LOW * min(1.0, mach / self["M_h1b"]))
        at = M_THROAT if mach >= 1.5 else 0.8
        total = j["pt"] * math.sqrt(E.recovery(mach))
        return air * math.sqrt(j["tt"]) / (0.0404 * total) * area_ratio(at) / self.width, j

    def turbojet_path(self):
        o, s = self.out, self
        m, q = s["M_h1b"], 1000 * s["q_max"]
        need, j = self.low_throat(m, q)
        t0, p0, rho, a = exact(altitude_for_q(m, q))
        air = j["flow"] * (1.0 + BLEED_LOW)
        tall = air / (rho * m * a * self.width)          # free stream height swallowed
        self.y_low = tall
        # the splitter nose turns about the shoulder; its tip must meet the streamline
        x3, y3 = self.points[2]
        xp, yp = self.shoulder
        length = math.hypot(xp - x3, yp - y3)
        low, high = 0.0, 30.0
        for _ in range(50):
            mid = 0.5 * (low + high)
            ang = math.radians(s["th_3"] - mid)
            tip = (xp - length * math.cos(ang), yp - length * math.sin(ang))
            c = captured(m, self.angles[:2], self.points[:2], tip)
            low, high = (mid, high) if c < tall else (low, mid)
        self.open = 0.5 * (low + high)
        # inside face lies on ramp 2 when closed: gap = distance to the pivot x sin(open)
        swing = math.sin(math.radians(self.open))
        back = need / swing
        x_t = xp - back * math.cos(math.radians(s["th_2"]))
        arm = (x_t - self.points[1][0]) / math.cos(math.radians(s["th_2"]))
        most = max(self.low_throat(mm, qq)[0] for mm, qq in ((0.0, 0.0), (0.9, 19e3), (1.1, 45e3)))
        drop = math.degrees(2.0 * math.asin((most - need) / (2.0 * arm)))
        # engine face: full corrected flow at Mach 0.55, hub / tip 0.35, usual values, S
        flux = 0.0404 * 101325.0 / math.sqrt(288.15) / area_ratio(0.55)
        across = math.sqrt(4.0 * s["Wc_tj"] / (math.pi * (1.0 - 0.35 ** 2) * flux))
        face = 0.25 * math.pi * across ** 2
        grow = math.sqrt(face / math.pi) - math.sqrt(need * self.width / math.pi)
        diff = grow / math.tan(math.radians(s["a_diff"]))
        x_face = x_t + diff
        o.update(H_ls=1000 * tall, L_sp=1000 * length, d_sp=self.open, th_w=s["th_3"] - s["th_2"],
                 h_tl=1000 * need, h_tl0=1000 * most, x_tl=1000 * x_t, d_r2=drop,
                 L_r2=1000 * arm, D_face=1000 * across, L_df=1000 * diff, x_face=1000 * x_face)

    # ------------------------------------------------ isolator, burner
    def high_speed_duct(self):
        o, s = self.out, self
        h = self.throat / self.width
        # floor and roof run at the cowl angle from the shoulder, then bend level
        bend = BEND * h
        drop = bend * math.tan(0.5 * math.radians(s["th_c"]))
        floor = self.shoulder[1] + h / math.cos(math.radians(s["th_c"])) + drop
        x_iso = self.shoulder[0] + bend
        # shock train length, law for round ducts, used with the height (DTIC ADA581901)
        m = self.m_iso
        rise = BACK_PRESSURE * 2.8 / 2.4 * (m * m - 1.0)
        theta = THETA * h
        iso = math.sqrt(h * theta) * (50.0 * rise + 170.0 * rise * rise) \
            / ((m * m - 1.0) * RE_THETA ** 0.25)
        x_b = x_iso + iso
        h_ce = s.mm("h_ce")
        burner = h_ce * self.width
        length = (h_ce - h) / math.tan(math.radians(s["a_cb"]))
        self.burner, self.h_ce = burner, h_ce
        self.floor = floor
        o.update(y_fl=1000 * floor, x_iso=1000 * x_iso, L_iso=1000 * iso, x_cb=1000 * x_b,
                 L_cb=1000 * length,
                 x_ce=1000 * (x_b + length), y_ce=1000 * (floor + h_ce - h))

    # ------------------------------------------------ turbojet bay and nozzle
    def nozzle(self):
        o, s = self.out, self
        roof = o["y_fl"] - o["h_th"]
        axis = roof - s["t_mid"] - 0.5 * s["D_tj"]
        top = axis - 0.5 * s["D_tj"]                    # upper wall of the turbojet nozzle
        hinge = max(o["x_face"] + s["L_tj"] + s["L_ab"] + s["L_tr"], o["x_ce"])
        y_h = roof - 0.5 * s["t_mid"]
        path = ((0.0, 0.0), (0.9, 19e3), (1.1, 45e3), (1.5, 67.9e3), (2.0, 71.8e3),
                (2.5, 71.8e3), (s["M_h1b"], 1000 * s["q_max"]))
        sizes = [self.jet(m, q)["a8"] for m, q in path]
        big, small = 1000 * max(sizes) / self.width, 1000 * min(sizes) / self.width
        shut = math.degrees(math.asin((y_h - top) / s["L_fl"]))
        wide = math.degrees(math.asin((y_h - top - big) / s["L_fl"]))
        x8 = hinge + s["L_fl"] * math.cos(math.radians(shut))
        exit_h = o["y_ce"] + s["h_up"]
        self.exit_area = exit_h / 1000 * self.width
        ramp = (top + s["h_up"]) / math.tan(math.radians(0.5 * (s["a_r0"] + s["a_r9"])))
        o.update(y_ax=axis, x_hf=hinge, y_hf=y_h, h_8=big, h_8m=small, a_fl=shut, d_fl=shut - wide,
                 x_8=x8, h_9=exit_h, k_9=self.exit_area / self.capture, L_rp=ramp, L_all=x8 + ramp)

    # ------------------------------------------------ structure
    def structure(self):
        o, s = self.out, self
        # cowl flap: turned inward until the duct swallows its shock at the hand-over
        inside = train(s["M_h1b"], self.angles)[0]
        entry = self.internal * self.throat / self.width
        wanted = starting_contraction(inside) * self.throat / self.width
        flap = math.degrees(math.asin((entry - wanted) / s.mm("L_cf")))
        _, p0, _, _ = exact(altitude_for_q(s["M_h2"], 1000 * s["q_max"]))
        peak = p0 * (1.0 + 0.2 * s["M_h2"] ** 2) ** 3.5 * recovery(s["M_h2"])
        span = (self.width - s["n_web"] * s.mm("t_web")) / (s["n_web"] + 1.0)
        moment = SAFETY * peak * s.mm("p_fr") * span ** 2 / 12.0    # clamped beam
        depth = moment / (1e6 * FRAME_STRESS * 1e-6 * s["b_cap"] * s["t_cap"])
        long = (o["x_ce"] - o["x_sh"]) / 1000
        front, rear = s["x_pf"], o["x_face"] + s["L_tj"]
        top = 1000 * s["q_max"]
        push = [self.jet(m, E.table(m, T.PATH_MACH, T.PATH_Q))["thrust"]
                + self.high_speed(m, E.table(m, T.PATH_MACH, T.PATH_Q), False)["thrust"]
                for m in (1.1, 1.5, 2.0, 2.5, s["M_h1b"])]
        push += [self.high_speed(m, top, True)["thrust"] for m in (4.0, 5.0, s["M_sep"])]
        # two front lugs in double shear, factor 1.4 on failure [S01], doubled for an unstart, S
        self.pin = 1000 * math.sqrt(2.0 * 1.4 * max(push) / (math.pi * PIN_SHEAR * 1e6))
        o.update(d_cf=flap, p_hs=peak / 1e6, h_fr=1000 * depth,
                 n_fr=math.ceil(long / s.mm("p_fr")) + 1, W_n=s["W_d"] + 2.0 * s["t_sd"],
                 H_n=o["y_ce"] + s["h_frd"], x_pr=rear, F_max=max(push) / 1e3,
                 g_py=EXPANSION * (T_STRUCTURE - 288.15) * (rear - front),
                 h_dv=self.boundary_layer() * 1000)

    def boundary_layer(self):
        """Turbulent boundary layer on the skin ahead, at the hand-over Mach number:
        flat plate, 0.37 x / Re^0.2, with the usual (1 + 0.1 M2) thickening, S."""
        m = self["M_h1b"]
        t, _, rho, a = exact(altitude_for_q(m, 1000 * self["q_max"]))
        mu = 1.458e-6 * t ** 1.5 / (t + 110.4)
        x = self.mm("x_fb")
        return 0.37 * x / (rho * m * a * x / mu) ** 0.2 * (1.0 + 0.1 * m * m) ** 0.5

    # ------------------------------------------------ performance
    def compression(self, mach, share):
        """T3/T0 at the isolator entry when this fixed throat swallows the share."""
        _, total, _ = train(mach, self.angles + (self["th_c"],))
        last = shock(train(mach, self.angles + (self["th_c"],))[0], self["th_c"])
        total *= (last[1] if last else 1.0) * VISCOUS
        need = area_ratio(mach) * total * self.throat / (self.capture * share)
        low, high = 1.0, mach
        for _ in range(50):
            mid = 0.5 * (low + high)
            low, high = (mid, high) if area_ratio(mid) < need else (low, mid)
        return (1.0 + 0.2 * mach * mach) / (1.0 + 0.2 * low * low)

    def high_speed(self, mach, q, closed, kind=None, mode=None):
        """Duct under the turbojet. closed = the splitter nose lies on ramp 2."""
        t0, p0, rho, a = exact(altitude_for_q(mach, q))
        share = E.capture(mach)                     # law of engines.py below Mach 2
        if mach >= 2.0:
            n = 3 if closed else 2
            share = min(1.0, captured(mach, self.angles[:n], self.points[:n],
                                      (self.lip, self.height)) / self.height)
        air = rho * mach * a * self.capture * share
        if not closed:
            air = max(0.0, air - self.jet(mach, q)["flow"] * (1.0 + BLEED_LOW))
        air *= 1.0 - BLEED_HIGH
        if kind is None:
            kind = "kerosene" if mach < M_FUEL - 1e-6 else "hydrogen"
        if mode is None:
            mode = "scram" if mach > self["M_h2"] + 1e-6 else "ram"
        if mode == "scram":
            r = scram(mach, t0, p0, air, 1.0, kind, self.compression(mach, share),
                      self.exit_area)
        else:
            r = ram(mach, t0, p0, air, kind, T_BURNER, self.throat, self.burner,
                    self.exit_area)
        r.update(kind=kind, mode=mode, tt=t0 * (1.0 + 0.2 * mach * mach))
        return r


def climb(n, last=5.5, step=0.05):
    """Whole vehicle on the path of trajectory.py. Returns the list of states."""
    mass, mach, log = TAKE_OFF_MASS, 0.3, []
    start, modules = mass, n["N_mod"]
    while True:
        q = E.table(mach, T.PATH_MACH, T.PATH_Q)
        z = altitude_for_q(mach, q)
        _, p, _, a = exact(z)
        drag = T.drag_ratio(mach, q * start / mass) * mass * G0
        closed = mach > n["M_h1b"] - 1e-6
        jet = jf = 0.0
        if not closed:
            j = n.jet(mach, q)
            jet, jf = j["thrust"], j["fuel"]
        duct = None
        if mach >= M_ON - 1e-6:
            duct = n.high_speed(mach, q, closed)
        push = modules * (jet + (duct["thrust"] if duct else 0.0))
        burn = modules * (jf + (duct["fuel"] if duct and duct["thrust"] > 0.0 else 0.0))
        log.append({"mach": mach, "q": q, "z": z, "mass": mass, "drag": drag / modules, "jet": jet,
                    "duct": duct, "ratio": push / drag, "useful": (push - drag) / burn / G0})
        if mach >= last - 1e-6 or push <= drag:
            return log
        up = mach + step
        z2 = altitude_for_q(up, E.table(up, T.PATH_MACH, T.PATH_Q))
        v, v2 = mach * a, up * exact(z2)[3]
        dt = (0.5 * (v2 * v2 - v * v) + G0 * (z2 - z)) * mass / ((push - drag) * 0.5 * (v + v2))
        gas = modules * duct["fuel"] * dt if duct and duct["kind"] == "hydrogen" else 0.0
        log[-1].update(dt=dt, h2=gas, jp=burn * dt - gas)
        mass -= burn * dt
        mach = round(up, 6)


# ------------------------------------------------------------- walls and mass

SIGMA = 5.670e-8
STANTON = 0.002             # duct walls, S: skin friction coefficient of about 0.003
RECOVERED = 0.89            # recovery factor of a turbulent layer, textbook
COLD_H2, HOT_H2, CP_H2 = 50.0, 900.0, 14500.0           # K, K, J/(kg K), S
COLD_JP, HOT_JP, CP_JP = 300.0, 650.0, 2500.0           # below coking, see [E04], S
WALL = 1100.0               # K, hot side of a cooled nickel wall, S


def viscosity(t):
    return 1.458e-6 * t ** 1.5 / (t + 110.4)


def outer_wall(n, mach, ramps, x):
    """Wall temperature of an uncooled ramp seen from outside: turbulent plate at the
    reference temperature, heat in = heat radiated (emissivity 0.8, S)."""
    t0, p0, _, _ = exact(altitude_for_q(mach, 1000 * n["q_max"]))
    m, _, jump = train(mach, n.angles[:ramps])
    total = t0 * (1.0 + 0.2 * mach * mach)
    t, p = total / (1.0 + 0.2 * m * m), p0 * jump
    v, hot = m * math.sqrt(G * R_AIR * t), t * (1.0 + RECOVERED * 0.2 * m * m)
    low, high = t, hot
    for _ in range(50):
        wall = 0.5 * (low + high)
        ref = t * (1.0 + 0.032 * m * m + 0.58 * (wall / t - 1.0))
        rho = p / (R_AIR * ref)
        h = 0.0296 * (rho * v * x / viscosity(ref)) ** -0.2 * 0.71 ** (-2.0 / 3.0) \
            * rho * v * 1005.0
        low, high = (wall, high) if h * (hot - wall) > 0.8 * SIGMA * wall ** 4 else (low, wall)
    return wall


def lip_heating(n, mach):
    """Undisturbed stagnation heat flux on the cowl lip, W/m2, cold wall: relation of
    NASA TR R-376 for air, 1.7415e-4 sqrt(rho / r) V^3 (constant from memory, S)."""
    _, _, rho, a = exact(altitude_for_q(mach, 1000 * n["q_max"]))
    return 1.7415e-4 * math.sqrt(rho / n.mm("r_lip")) * (mach * a) ** 3


def duct_heat(n, mach):
    """Heat into the isolator and burner walls, W, mean burner flux, heat the fuel takes."""
    d = n.high_speed(mach, 1000 * n["q_max"], True)
    h, w, webs = n.mm("h_th"), n.width, n["n_web"]
    air_side = STANTON * d["flow"] / (h * w) * CP_AIR * (0.95 * d["tt"] - WALL)
    mean = 0.5 * (h + n.mm("h_ce"))
    gas_side = STANTON * d["flow"] / (mean * w) * CP_GAS * (0.95 * d["t4"] - WALL)
    heat = max(0.0, air_side) * 2.0 * (w + h) * n.mm("L_iso") \
        + gas_side * 2.0 * (w + (1.0 + webs) * mean) * n.mm("L_cb")
    sink = d["fuel"] * (CP_H2 * (HOT_H2 - COLD_H2) if d["kind"] == "hydrogen"
                        else CP_JP * (HOT_JP - COLD_JP))
    return heat, gas_side, sink


def masses(n):
    """First estimate of one module, kg. Error: unknown, take +-50 %."""
    rho, panel, cover = 8200.0, 30.0, 40.0      # kg/m3; kg/m2 of cooled wall and of
    #                                             flaps, ramp and outer skin: S
    h = 0.5 * (n["h_th"] + n["h_ce"]) / 1000
    around = 2.0 * (n.width + h) + n["n_web"] * h
    ring = (2.0 * n["b_cap"] * n["t_cap"] * 1e-6 + 0.002 * n.mm("h_fr")) * around
    long = (n["x_ce"] - n["x_sh"]) / 1000
    parts = {
        "turbojet [BT4]": 3107.0,
        "ramps, splitter, cowl, diffuser [CC02], by capture area": 5500.0 / 7.5 * n.capture,
        "frames of the hot duct": n["n_fr"] * ring * rho,
        "cooled walls": panel * around * long,
        "flap, expansion ramp, outer skin": cover * n.width * (2.0 * n.mm("L_fl")
                                                               + n.mm("L_rp") + long)}
    parts["growth margin 15 % [LV24]"] = 0.15 * sum(parts.values())
    return parts


# ------------------------------------------------------------------ report

def flight_points(n):
    """Table of the flight points, one module."""
    q_of = lambda m: E.table(m, T.PATH_MACH, T.PATH_Q)
    log = {round(s["mach"], 2): s for s in climb(n, 7.0)}
    print("\n2. Flight points, one module of", int(n["N_mod"]))
    print("  Mach   km    kPa   Tt K  pt2/pt0  air, kg/s     thrust, kN        drag  thrust  "
          "useful  duct")
    print("                            jet duct   jet    duct  jet  duct   sum    kN   /drag  "
          "impulse s")
    j = n.jet(0.0, 0.0)
    print(f"  0.00   0.0    0.0    288   1.00      {j['flow']:5.0f}    0 {j['thrust']/1e3:5.0f}"
          f"    0 {j['thrust']/1e3:5.0f}")
    for mach in (0.9, 1.1, 1.5, 2.0, 2.5, 2.95, 3.0, 4.0, 5.0, 5.5, 6.0, 6.5, 7.0):
        s = log.get(mach)
        if s is None:
            print(f"  {mach:4.2f}  not reached: thrust below drag")
            continue
        d = s["duct"]
        closed = mach > n["M_h1b"] - 1e-6
        jet = None if closed else n.jet(mach, q_of(mach))
        t0 = exact(s["z"])[0]
        air = jet["flow"] if jet else 0.0
        push = s["jet"] + (d["thrust"] if d else 0.0)
        print(f"  {mach:4.2f} {s['z']/1e3:5.1f} {s['q']/1e3:6.1f} {t0*(1+.2*mach*mach):6.0f}"
              f"   {E.recovery(mach):4.2f} {recovery(mach) if d and d['mode'] == 'ram' else 0:4.2f}"
              f" {air:5.0f} {d['flow'] if d else 0:4.0f} {s['jet']/1e3:5.0f}"
              f" {d['thrust']/1e3 if d else 0:4.0f} {push/1e3:5.0f} {s['drag']/1e3:5.0f}"
              f"  {s['ratio']:5.2f}   {s['useful']:5.0f}   "
              + (f"{d['mode']}, {d['kind']}, fuel/stoich {d['rich']:.2f}, {d['isp']:.0f} s, "
                 f"limit {d['limit']}" if d else "not lit"))
    base = climb(n, n["M_sep"])
    for last in (n["M_sep"], 6.5):
        c = climb(n, last)
        print(f"  climb to Mach {c[-1]['mach']:.1f}: {sum(s.get('dt', 0) for s in c):.0f} s, "
              f"kerosene {sum(s.get('jp', 0) for s in c)/1e3:.0f} t, hydrogen "
              f"{sum(s.get('h2', 0) for s in c)/1e3:.0f} t, mass left {c[-1]['mass']/1e3:.0f} t")
    return base, log


def hand_overs(n, log):
    print("\n3. Hand-overs, one module, kN")
    q = 1000 * n["q_max"]
    for m in (2.0, 2.5, n["M_h1b"]):
        j, both, alone = n.jet(m, q), n.high_speed(m, q, False), n.high_speed(m, q, True)
        print(f"  Mach {m:.1f}: turbojet {j['thrust']/1e3:.0f} + duct {both['thrust']/1e3:.0f}"
              f" -> duct alone, splitter closed {alone['thrust']/1e3:.0f}"
              f" ({100*alone['thrust']/(j['thrust']+both['thrust']):.0f} %)")
    # a nozzle built for Mach 5 loses much near Mach 1: gross thrust coefficient 0.72 to
    # 0.84 at Mach 1.2 (NASA TM-106924, calculated), against 0.97 supposed in the curve, S
    z = altitude_for_q(1.1, 45e3)
    j, d = n.jet(1.1, 45e3), n.high_speed(1.1, 45e3, False)
    net = j["thrust"] + d["thrust"]
    gross = net + (j["flow"] + d["flow"]) * 1.1 * exact(z)[3]
    drag = log[1.1]["drag"]
    print(f"  Mach 1.1, thrust / drag {net/drag:.2f}; with the published nozzle loss "
          + " to ".join(f"{(net - gross * (1.0 - k / 0.97))/drag:.2f}" for k in (0.72, 0.84)))
    print("  Nozzle total pressure, kPa, turbojet / duct: " + ", ".join(
        f"Mach {m}: {n.jet(m, k)['p8']/1e3:.0f} / {n.high_speed(m, k, False)['p']/1e3:.0f}"
        for m, k in ((1.1, 45e3), (2.0, q), (3.0, q))))
    print("  Duct alone, hydrogen: subsonic burning at 2 500 K against supersonic, stoichiometric")
    for m in (4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0):
        r = [n.high_speed(m, q, True, "hydrogen", k) for k in ("ram", "scram")]
        print(f"  Mach {m}: {r[0]['thrust']/1e3:.0f} kN, {r[0]['isp']:.0f} s against "
              f"{r[1]['thrust']/1e3:.0f} kN, {r[1]['isp']:.0f} s")


def walls(n):
    print("\n4. Walls")
    for m in (3.0, 5.0, 5.5, 6.5):
        print(f"  Mach {m}: ramp 1 at 3 m {outer_wall(n, m, 1, 3.0):.0f} K, ramp 2 at 2 m "
              f"{outer_wall(n, m, 2, 2.0):.0f} K, lip {lip_heating(n, m)/1e6:.1f} MW/m2 undisturbed")
    worst = 0.0
    for m in (3.0, 4.0, 5.0, 5.5, 6.5):
        heat, flux, sink = duct_heat(n, m)
        print(f"  Mach {m}: duct heat {heat/1e6:.0f} MW, burner {flux/1e6:.1f} MW/m2, "
              f"fuel can take {sink/1e6:.0f} MW")
        if M_FUEL <= m <= n["M_sep"]:
            worst = max(worst, heat / sink)
    print(f"  Burner pressure at Mach {n['M_h2']:.1f}: {n['p_hs']:.2f} MPa")
    parts = masses(n)
    print("  Mass of one module, kg, first estimate, +-50 %:")
    for k, x in parts.items():
        print(f"    {k:56s}{x:7.0f}")
    one = sum(parts.values())
    print(f"    {'total':56s}{one:7.0f}   all modules {one*n['N_mod']/1e3:.0f} t, "
          f"{100*one*n['N_mod']/TAKE_OFF_MASS:.0f} % of take-off mass")
    return worst


def rules(n, base, heat):
    """What the nacelle must respect, whatever the values of the table."""
    roof = n["y_fl"] - n["h_th"]
    jets = [n.jet(m, E.table(m, T.PATH_MACH, T.PATH_Q))["t8"] for m in (1.1, 1.5, 2.0, 2.5, 3.0)]
    stations = [0.0] + [n[k] for k in ("x_r2", "x_r3", "x_lip", "x_sh", "x_iso", "x_cb", "x_hf",
                                       "x_8", "L_all")]
    return (
        ("separation Mach number reached", base[-1]["mach"] >= n["M_sep"] - 1e-6),
        (f"thrust / drag at least {MARGIN}", min(s["ratio"] for s in base) >= MARGIN),
        ("shocks stay outside the lip up to separation", n["M_sol"] >= n["M_sep"]),
        ("stations in order from front to back", stations == sorted(stations)),
        ("turbojet throat between ramp 3 and the splitter hinge",
         n["x_r3"] < n["x_tl"] < n["x_sh"]),
        ("ramp 2 drops less than its own angle", n["d_r2"] < n["th_2"] - n["th_1"]),
        ("turbojet and its duct clear the hot duct",
         n["y_ax"] + 0.5 * max(n["D_tj"], n["D_face"]) < roof
         and n["x_face"] + n["L_tj"] + n["L_ab"] < n["x_hf"] + 1.0),
        ("afterburner not hotter than its limit", max(jets) <= GAS_LIMIT),
        ("turbojet fits between the side walls", n["D_tj"] < n["W_d"]),
        ("frame depth drawn holds the burner pressure", n["h_frd"] >= n["h_fr"]),
        ("pylon pins drawn hold twice the largest thrust", n["d_pin"] >= n.pin),
        ("front attachment ahead of the turbojet", n["x_pf"] < n["x_face"]),
        ("hand-overs in order", n["M_h1a"] < n["M_h1b"] < n["M_h2"] <= n["M_sol"]),
        ("fuel can cool the duct", heat < 1.0),
        ("flap opens less than it can turn", n["d_fl"] < n["a_fl"]))


def check(rows, n, update):
    """Compare every calculated row; return the list of faults."""
    faults = []
    for r in rows:
        value = float(r["value"] or "nan")
        if r["status"] == "C":
            if r["symbol"] not in n.out:
                faults.append(f"{r['symbol']}: marked C, but not calculated")
                continue
            ours = n.out[r["symbol"]]
            if update:
                r["value"] = f"{ours:.4g}" if abs(ours) < 1000 else f"{ours:.0f}"
                value = float(r["value"])
            if not abs(value - ours) <= TOLERANCE * abs(ours):
                faults.append(f"{r['symbol']}: table {value:g}, calculated {ours:.4g}")
        elif r["status"] not in ("M", "A", "E", "S"):
            faults.append(f"{r['symbol']}: unknown status {r['status']}")
        if not float(r["min"]) <= value <= float(r["max"]):
            faults.append(f"{r['symbol']}: {value:g} is outside {r['min']} to {r['max']}")
    return faults


def main():
    update = "update" in sys.argv[1:]
    inlet, engine = validate()
    rows = read_table()
    n = Nacelle(rows)
    base, log = flight_points(n)
    hand_overs(n, log)
    heat = walls(n)
    faults = check(rows, n, update)
    if update:
        write_table(rows)
    verdict = rules(n, base, heat)
    print(f"\n5. Table: {len(rows)} rows, {sum(r['status'] == 'C' for r in rows)} calculated")
    print("  inputs that no formula reads yet:",
          ", ".join(r["symbol"] for r in rows if r["status"] != "C" and r["symbol"] not in n.used))
    for name, good in verdict:
        print(f"  {'yes' if good else 'NO ':4s}{name}")
        if not good:
            faults.append("rule broken: " + name)
    if faults:
        print("\nFAIL\n  " + "\n  ".join(faults))
        sys.exit(1)
    print(f"\nPASS. Inlet within {inlet:.2f} % of a published design, impulse within "
          f"{engine:.1f} % of a measured engine.")


if __name__ == "__main__":
    main()
