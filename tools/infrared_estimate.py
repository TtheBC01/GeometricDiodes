"""Stage Q0, the harvesting estimate (results/INFRARED_PRIOR.md, section 2). No simulation: reads the
static curves of the 0.55 um funnel on disk (Stage B8, computed field; Stage B7, imposed field) and
evaluates the photon-step (Tucker) responsivity and the efficiency of a nearly ohmic element under load.
usage: .venv/bin/python tools/infrared_estimate.py
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import pic_common as c
import short_funnel_common as b7

H_EV, HBAR, KB, QE = 4.135667e-15, 1.054572e-34, 1.380649e-23, 1.602177e-19
F = 28.3e12
VPH = H_EV * F                      # photon voltage hf/e, V
CEIL = 1 / VPH                      # A/W
RANT = 75.0


def curve(fit):
    return lambda V: fit["G1"] * V + fit["I2"] * V**2 + fit["I3"] * V**3 + fit["I4"] * V**4


def photon_step(I, V0=0.0):
    """Tucker responsivity at bias V0: (e/hf) [I(V+) - 2 I(V) + I(V-)] / [I(V+) - I(V-)], per absorbed watt."""
    return CEIL * (I(V0 + VPH) - 2 * I(V0) + I(V0 - VPH)) / (I(V0 + VPH) - I(V0 - VPH))


print(f"photon voltage hf/e at {F / 1e12} THz: {VPH * 1e3:.1f} mV; ceiling e/hf {CEIL:.2f} A/W")
print("\nstatic curves of the 0.55 um funnel (fit to +-0.05 and +-0.1 V; the photon step needs +-0.117 V, a short extrapolation)")
cases = [(f"computed field, gate {d} nm", c.static_fits()[d]) for d in c.GATES] + \
        [(f"imposed field, {fm}", c.b7_g3()[fm][0]) for fm in b7.FIELDS]
rows = []
for name, fit in cases:
    I = curve(fit); R = 1 / fit["Gqs"]
    A = I(VPH) / abs(I(-VPH)); beta_q = photon_step(I); beta_cl = fit["I2"] / fit["G1"]
    rows.append((name, R, A, beta_cl, beta_q))
    print(f"  {name:32s} R {R:6.0f} ohm  A(0.1 V) {fit['A']:.3f}  A(hf/e) {A:.3f}  classical I2/G {beta_cl:.3f} A/W  photon step {beta_q:.3f} A/W = {beta_q / CEIL * 100:.1f} % of ceiling")

therm = {T: (math.pi**2 / 6) * (KB * T) ** 2 / (2 * math.pi * HBAR) for T in (300, 600, 1000)}
print("\nthermal power in one spatial mode, one polarisation, all frequencies, (pi^2/6)(kT)^2/h:")
for T, P in therm.items(): print(f"  {T:5d} K: {P * 1e9:6.0f} nW")

print("\nefficiency of an ohmic element with short-circuit responsivity beta under its best load, beta^2 P R / 4")
print("(P absorbed; output voltage at that load beta P R / 2)")
R = rows[0][1]
for lab, beta in (("ceiling", CEIL), ("asymmetry 2 at hf/e: a third of the ceiling", CEIL / 3), ("asymmetry 1.2: 9 % of the ceiling", CEIL * 0.2 / 2.2),
                  ("photon step on the computed static curve", rows[0][4])):
    out = "  ".join(f"P {P * 1e9:5.0f} nW: eta {beta**2 * P * R / 4:.1e}, V {beta * P * R / 2 * 1e3:.3f} mV" for P in (therm[300], 1e-7, therm[1000]))
    print(f"  beta {beta:5.2f} A/W ({lab}), R {R:.0f} ohm\n      {out}")
k = 4 * RANT * R / (RANT + R) ** 2
print(f"\ncoupling of one {R:.0f} ohm element to a {RANT:.0f} ohm antenna, if its impedance at 28 THz were its dc resistance: {k:.3f}")
print(f"per available watt the efficiency is then multiplied by {k:.3f}^2 = {k * k:.3f} (less power absorbed, and the efficiency is proportional to it)")
print("N elements in parallel or in series, matched: the same current responsivity, resistance R/N or N R with P/N each: efficiency divided by N")
print(f"resistance at which an element with the ceiling responsivity would reach the photon voltage at {therm[1000] * 1e9:.0f} nW: {2 * VPH / (CEIL * therm[1000]) / 1e3:.0f} kilohm")
