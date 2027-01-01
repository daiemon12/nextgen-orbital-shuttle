"""Rocket engines, afterburning turbojet and ramjet: thrust and specific impulse.

Sources: ids in brackets, listed in calc/README.md.
Marks: S sourced, C calculated here, A assumed (varied in compare.py).
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from atmosphere import G0, GAMMA, P_SL, air, altitude_for_q  # noqa: E402

LBF = 4.4482216         # N per pound-force (exact definition, rounded)


# ---------------------------------------------------------------- rocket

class Rocket:
    """Thrust = vacuum thrust - ambient pressure x exit area."""

    def __init__(self, name, thrust_vac, isp_vac, thrust_sl=None, source=""):
        self.name, self.source = name, source
        self.thrust_vac, self.isp_vac = thrust_vac, isp_vac
        sl = thrust_vac if thrust_sl is None else thrust_sl
        self.exit_area = (thrust_vac - sl) / P_SL
        self.flow = thrust_vac / (G0 * isp_vac)

    def scaled(self, thrust_vac):
        """Same engine family with another total vacuum thrust."""
        k = thrust_vac / self.thrust_vac
        return Rocket(self.name, thrust_vac, self.isp_vac,
                      k * (self.thrust_vac - P_SL * self.exit_area), self.source)

    def isp_sl(self):
        return (self.thrust_vac - P_SL * self.exit_area) / (G0 * self.flow)


# Five F-1: 7 775 kN vacuum, 6 770 kN sea level, 304.1 s [RE60], S
F1_X5 = Rocket("5 F-1", 5 * 7775e3, 304.1, 5 * 6770e3, "RE60")
# Nine Merlin 1D: 8 227 / 7 607 kN, 312 s [LV24 table 5], S (unofficial)
MERLIN_X9 = Rocket("9 Merlin 1D", 8227e3, 312.0, 7607e3, "LV24")
# Merlin vacuum: 981 kN, 348 s [LV24 table 5], S (unofficial)
MERLIN_VAC = Rocket("Merlin vacuum", 981e3, 348.0, None, "LV24")
# Oxygen/methane, staged combustion, 16 MPa, area ratio 33: 349 s [RE44], C there.
# Sea-level ratio: nozzle theory, see sea_level_ratio().
ISP_CH4, EPS_CH4, PC_CH4 = 349.0, 33.0, 16e6
# Oxygen/hydrogen staged combustion, same method, 436.5 s [RE44];
# closed expander flown values 449 s RL10A-4 [RE12], 464 s Vinci [RE23];
# RS-25 452.3 s, 2 279 kN [RE16]
ISP_H2 = 452.3
EPS_H2 = 69.0


def sea_level_ratio(isp_vac, eps, pc, cstar):
    """Sea-level over vacuum thrust: 1 - p_sl x eps / (pc x CFvac)."""
    cf_vac = isp_vac * G0 / cstar
    return 1.0 - P_SL * eps / (pc * cf_vac)


# c* 1 830 m/s for oxygen/methane near mixture ratio 3.5: A, usual handbook
# value, only used for the pressure correction below 15 km
CSTAR_CH4 = 1830.0
SL_RATIO_CH4 = sea_level_ratio(ISP_CH4, EPS_CH4, PC_CH4, CSTAR_CH4)
BOOST_CH4 = Rocket("O2/CH4 staged combustion", 1e6, ISP_CH4, SL_RATIO_CH4 * 1e6, "RE44")


# --------------------------------------------------------------- turbojet

# Corrected thrust of an afterburning turbine-bypass engine, divided by its
# static value, and afterburning fuel consumption in lb/(lbf h), against Mach
# number: read by eye on figures 14 and 15 of [BT3], curve "Base", about +-3 %
TJ_MACH = (0.0, 0.25, 0.5, 0.7, 0.9, 1.1, 1.3, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0)
TJ_THRUST = (342, 320, 308, 318, 333, 310, 285, 274, 226, 180, 150, 122, 95, 70)
TJ_SFC = (1.67, 1.77, 1.83, 1.82, 1.80, 1.85, 1.90, 1.90, 1.90, 1.95, 1.98, 2.08, 2.27, 2.53)
TJ_MACH_MAX = 3.0       # the base engine stops here [BT3], S


def table(x, xs, ys):
    """Linear interpolation, ends held constant."""
    if x <= xs[0]:
        return ys[0]
    for i in range(1, len(xs)):
        if x <= xs[i]:
            f = (x - xs[i - 1]) / (xs[i] - xs[i - 1])
            return ys[i - 1] + f * (ys[i] - ys[i - 1])
    return ys[-1]


def recovery(mach):
    """Intake total pressure recovery, standard law used in [CC H5], S."""
    return 1.0 if mach <= 1.0 else 1.0 - 0.075 * (mach - 1.0) ** 1.35


def turbojet_ratio(mach, p):
    """Afterburning thrust / static sea-level thrust at pressure p.

    The corrected thrust is thrust / (engine-face total pressure / 101 325 Pa).
    """
    delta = p / P_SL * (1.0 + 0.2 * mach * mach) ** 3.5 * recovery(mach)
    return table(mach, TJ_MACH, TJ_THRUST) / TJ_THRUST[0] * delta


def turbojet_isp(mach):
    """Specific impulse in seconds, kerosene, afterburning [BT3]."""
    return 3600.0 / table(mach, TJ_MACH, TJ_SFC)


# ----------------------------------------------------------------- ramjet

# lower heating value J/kg, stoichiometric fuel/air ratio (textbook data)
FUELS = {"kerosene": (43.2e6, 0.068), "hydrogen": (120.0e6, 0.0291)}
T_BURNER = 2200.0       # K, burner exit [CC H5]
BURNER_LOSS = 0.10      # total pressure loss [CC H5]
BURNER_EFF = 0.95       # combustion efficiency [CC H5]
NOZZLE_COEF = 0.97      # velocity coefficient [CC H5]
GAMMA_HOT = 1.28        # burnt gas near 2 000 K, A
CP_HOT = 287.0 * GAMMA_HOT / (GAMMA_HOT - 1.0)


def enthalpy(t):
    """Enthalpy of air J/kg, cp = 950 + 0.165 T: straight fit through the usual
    table values 1 005 at 300 K, 1 141 at 1 000 K, 1 250 at 2 000 K, within 3 %."""
    return 950.0 * t + 0.0825 * t * t


def ramjet(mach, z, fuel):
    """Net thrust per kg/s of air (N s/kg) and specific impulse (s)."""
    p, rho, a = air(z)
    t0 = p / (rho * 287.053)
    tt = t0 * (1.0 + 0.2 * mach * mach)
    heat, stoich = FUELS[fuel]
    need = enthalpy(T_BURNER) - enthalpy(tt)
    f = need / (BURNER_EFF * heat - enthalpy(T_BURNER))
    t4 = T_BURNER
    if f > stoich:          # not reached below Mach 6, kept as a guard
        t4, f = tt + (T_BURNER - tt) * stoich / f, stoich
    pt4 = p * (1.0 + 0.2 * mach * mach) ** 3.5 * recovery(mach) * (1.0 - BURNER_LOSS)
    expo = (GAMMA_HOT - 1.0) / GAMMA_HOT
    drop = 1.0 - (p / pt4) ** expo
    if drop <= 0.0 or f <= 0.0:
        return 0.0, 1.0
    v_exit = NOZZLE_COEF * math.sqrt(2.0 * CP_HOT * t4 * drop)
    thrust = (1.0 + f) * v_exit - mach * a
    return thrust, thrust / (f * G0)


def capture(mach):
    """Share of the intake area that catches air: full from Mach 4 [BT2].

    Straight line from 0.35 at Mach 1: A.
    """
    return min(1.0, max(0.0, 0.35 + 0.65 * (mach - 1.0) / 3.0)) if mach >= 1.0 else 0.0


def ramjet_thrust(mach, z, area, fuel):
    """Net thrust N and specific impulse s for an intake of this area in m2.
    Shut above Mach 6, where the pressure recovery law no longer holds."""
    if mach < 1.0 or mach > 6.0:
        return 0.0, 1.0
    _, rho, a = air(z)
    flow = rho * mach * a * area * capture(mach)
    spec, isp = ramjet(mach, z, fuel)
    return max(0.0, flow * spec), isp


# --------------------------------------------------------------- scramjet

# Hydrogen, calculated in [CC24]: 2 983.5 s at Mach 5 and 25.5 km, 1 206.5 s at Mach 10
# and 35 km; straight line between (A). No flight has published a value.
SCRAM_MACH, SCRAM_ISP = (5.0, 10.0), (2983.5, 1206.5)


def scramjet_thrust(mach, q, speed, area):
    """Net thrust N and impulse s of a hydrogen scramjet burning all the air it catches
    (stoichiometric, 90 % burnt as in [CC52]: the fuel is paid in full)."""
    if mach < SCRAM_MACH[0]:
        return 0.0, 1.0
    isp = table(mach, SCRAM_MACH, SCRAM_ISP)
    flow = 2.0 * q / speed * area                   # density x speed = 2 q / speed
    return flow * FUELS["hydrogen"][1] * G0 * isp, isp


def scramjet_cycle(mach, z, squeeze=7.0, inlet=0.90, burn=0.90, nozzle=0.90):
    """Impulse s by the textbook method: compression to squeeze times the outside
    temperature, burning at constant pressure, expansion. Efficiencies A. This leaves out
    friction in the duct and cooling, so it is an upper value, used as a variation."""
    p, rho, a = air(z)
    t0, v0, cp, gas = p / (rho * 287.053), mach * a, 1100.0, 287.053
    heat, f = FUELS["hydrogen"]
    p3 = (squeeze / (squeeze * (1.0 - inlet) + inlet)) ** (cp / gas)
    v3 = math.sqrt(max(0.0, v0 * v0 - 2.0 * cp * t0 * (squeeze - 1.0)))
    v4 = v3 / (1.0 + f)
    cp = 1400.0                                     # burnt gas, A
    t4 = (1100.0 * t0 * squeeze + 0.5 * v3 * v3 + burn * f * heat) / (1.0 + f) - 0.5 * v4 * v4
    t4 /= cp
    drop = nozzle * (1.0 - p3 ** (-gas * 1.15 / cp))    # lighter gas: 1.15, A
    v9 = math.sqrt(v4 * v4 + 2.0 * cp * t4 * drop)
    return ((1.0 + f) * v9 - v0) / (f * G0)


# ------------------------------------------------------------------ checks

# note of the repository, section 5, q = 50 kPa: Mach, Isp kerosene, Isp hydrogen,
# thrust per m2 with kerosene in kN [CC H5]
NOTE = ((2.5, 1740, 4580, 119), (3.0, 1830, 4800, 98), (3.5, 1870, 4880, 79),
        (4.0, 1860, 4860, 62), (4.5, 1830, 4760, 48), (5.0, 1760, 4570, 35))


def main():
    print("Ramjet, q = 50 kPa, against the separate table of the repository note")
    print("Mach   Isp kerosene  note    Isp H2   note   kN/m2   note")
    for mach, ik, ih, f in NOTE:
        z = altitude_for_q(mach, 50e3)
        _, rho, a = air(z)
        tk, sk = ramjet(mach, z, "kerosene")
        _, sh = ramjet(mach, z, "hydrogen")
        print(f"{mach:4.1f} {sk:11.0f} {ik:8d} {sh:9.0f} {ih:6d} "
              f"{tk*rho*mach*a/1e3:7.0f} {f:6d}")
    print("\nTurbojet, q limited path: thrust / static thrust, Isp")
    for mach, q in ((0.5, 12e3), (0.9, 15e3), (1.2, 44e3), (2.0, 71.8e3), (3.0, 71.8e3)):
        z = altitude_for_q(mach, q)
        print(f"Mach {mach:3.1f} at {z/1000:5.1f} km: {turbojet_ratio(mach, air(z)[0]):5.2f}"
              f"  {turbojet_isp(mach):5.0f} s")
    print("Published afterburning Isp: 2 326 s static [CC02], about 1 800 s transonic [CC07]")
    print("\nHydrogen scramjet, q = 71.8 kPa: impulse used [CC24], textbook cycle, kN per m2 used")
    for mach in (6.0, 7.0, 8.0, 10.0):
        z = altitude_for_q(mach, 71.8e3)
        thrust, isp = scramjet_thrust(mach, 71.8e3, mach * air(z)[2], 1.0)
        print(f"Mach {mach:4.1f}: {isp:5.0f} s {scramjet_cycle(mach, z):6.0f} s {thrust/1e3:6.0f}")
    print(f"\nO2/CH4 sea-level thrust ratio {SL_RATIO_CH4:.3f}, "
          f"sea-level Isp {BOOST_CH4.isp_sl():.0f} s")


if __name__ == "__main__":
    main()
