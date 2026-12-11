"""Plan figure for the infrared study, Stages Q0 to Q4 (plans/infrared.png): where the classical models
stop, the leakage estimate for harvesting, the devices against the lengths that matter at 28 THz, and the
stages. Reads results on disk only (Stages B7 and B8); prints the numbers quoted in plans/infrared.md.
usage: .venv/bin/python tools/infrared_plan_fig.py plans/infrared.png
"""
import math, os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
sys.path.insert(0, os.path.dirname(__file__))
import pic_common as c
import short_funnel_common as b7

BLUE, VERM, GREEN, GREY, INK = "#0072B2", "#D55E00", "#009E73", "#6e6e6e", "#222222"
FILL, FILL2 = "#e9eef4", "#c9d6e4"
plt.rcParams.update({"font.size": 9.5, "axes.titlesize": 10.5, "axes.spines.top": False, "axes.spines.right": False})
out = sys.argv[1] if len(sys.argv) > 1 else "plans/infrared.png"

# ---- constants and scales ----
H_EV, HBAR, QE, KB, EPS0 = 4.135667e-15, 1.054572e-34, 1.602177e-19, 1.380649e-23, 8.854188e-12
VF, N2D, EPS = 1e6, 1.4e16, 3.8                    # m/s, m^-2, dielectric constant of the models
F_IR = 28.3                                        # THz, the CO2 laser line of the measurement
kF = math.sqrt(math.pi * N2D); EF = HBAR * VF * kF / QE
lamF = 2 * math.pi / kF * 1e9
w = 2 * math.pi * F_IR * 1e12
q_pl = w**2 * math.pi * HBAR**2 * EPS0 * 2 * EPS / (QE**2 * EF * QE)      # ungated sheet, local Drude weight
lam_pl = 2 * math.pi / q_pl * 1e9
ph = H_EV * F_IR * 1e12
print(f"E_F {EF * 1e3:.0f} meV, Fermi wavelength {lamF:.1f} nm, k_F {kF:.3g} 1/m")
print(f"photon at {F_IR} THz: {ph * 1e3:.0f} meV = {ph / EF:.2f} E_F = {ph / (KB * 300 / QE):.1f} kT(300 K); ceiling e/hf = {1 / ph:.2f} A/W")
print(f"path per period at {F_IR} THz: {VF / (F_IR * 1e12) * 1e9:.1f} nm; kT = hf at {KB * 300 / QE / H_EV / 1e12:.2f} THz; E_F = hf at {EF / H_EV / 1e12:.1f} THz")
print(f"plasmon of the ungated sheet at {F_IR} THz (local estimate, eps {EPS}): {lam_pl:.0f} nm, q / k_F {q_pl / kF:.2f}, phase speed {w / q_pl / VF:.2f} v_F")
print(f"subband spacing of a 100 nm neck: {math.pi * HBAR * VF / 100e-9 / QE * 1e3:.1f} meV; modes per valley and spin: {kF * 100e-9 / math.pi:.1f}")
x = ph / 2 / (KB * 300 / QE); mu = EF / (KB * 300 / QE)
print(f"interband absorption at {F_IR} THz, 300 K, relative to undoped: {math.sinh(x) / (math.cosh(mu) + math.cosh(x)):.3f}")

fig = plt.figure(figsize=(12.6, 10.4))
gs = fig.add_gridspec(3, 3, height_ratios=(1.0, 0.56, 0.74), hspace=0.36, wspace=0.34)

# ---------------------------------------------------------------- (a) what has been computed, and the ceiling
a = fig.add_subplot(gs[0, :2])
fits = c.static_fits(); B7 = c.b7_g3(); dec = c.decision()


def detected(ax, f, v, e, **kw):
    f, v, e = map(np.asarray, (f, v, e)); ok = v > 2 * e
    mk = {k: kw[k] for k in ("color", "marker", "ms") if k in kw}
    ax.errorbar(f[ok], v[ok], yerr=e[ok], capsize=2, lw=kw.get("lw", 1.4), ls=kw.get("ls", "-"), label=kw.get("label"), **mk)
    if (~ok).any():
        up = np.maximum(v[~ok], 0) + 2 * e[~ok]
        ax.errorbar(f[~ok], up, yerr=0.35 * up, uplims=True, fmt="none", ecolor=kw["color"], elinewidth=1.0, capsize=2.5)


for fm, ls, lab in (("uniform", "--", "classical, imposed uniform field"), ("local", ":", "classical, imposed drop at the neck")):
    fit, ac = B7[fm]; fg = [b7.figures(r, fit) for r in ac if r["f_Hz"] >= 0.09e12]
    detected(a, [g["f"] / 1e12 for g in fg], [g["R_abs"] for g in fg], [g["eR_abs"] for g in fg], color=GREY, marker="s", ms=4, ls=ls, lw=1.2, label=lab)
    for g in fg:
        if g["f"] > 9e12: print(f"(a) imposed {fm}, {g['f'] / 1e12:g} THz: {g['R_abs']:+.3f} +- {g['eR_abs']:.3f} A/W")
for d, col in ((300, BLUE), (30, VERM)):
    rs = [r for r in c.series("funnel", "sym", d) if r["f"] >= 0.09]; f = [r["f"] for r in rs]; v, e = [], []
    for r in rs:
        m, s = (dec[d]["I"], dec[d]["e"]) if abs(r["f"] - 1) < 1e-6 else (r["I"], r["e"])
        P = dec[d]["P"] if abs(r["f"] - 1) < 1e-6 else r["P"]
        v.append(m / P); e.append(s / P)
    detected(a, f, v, e, color=col, marker="o", ms=5, label=f"classical, computed field, gate at {d} nm")
    print(f"(a) computed field, gate {d} nm: highest frequency run {max(f):g} THz; at 1 THz {v[f.index(1.0)]:.3f} A/W")
ff = np.logspace(-1, 2, 50)
a.plot(ff, 1 / (H_EV * ff * 1e12), color=INK, lw=1.6)
a.text(0.33, 1.75e3, "ceiling: one electron per absorbed photon, $e/hf$", color=INK, fontsize=9, rotation=-13.5, va="center", rotation_mode="anchor")
fk = KB * 300 / QE / H_EV / 1e12
a.axvspan(fk, 100, color="#f3f3f3", zorder=0)
a.text(fk * 1.08, 4.5e3, "photon energy above $k_BT$ (300 K):\nthe classical models are not valid", color=GREY, fontsize=9, va="top")
a.axvline(F_IR, color=GREEN, lw=1.4)
a.plot([F_IR], [1 / ph], "o", color=GREEN, ms=7, zorder=5)
a.text(F_IR * 1.08, 0.9, f"28 THz\n{ph * 1e3:.0f} meV\nceiling\n{1 / ph:.1f} A/W", color=GREEN, fontsize=9, va="center")
a.annotate("", xy=(F_IR, 5.0), xytext=(F_IR, 0.09), arrowprops=dict(arrowstyle="<->", color=GREEN, lw=1.2))
a.text(F_IR / 1.1, 0.33, "the question:\nwhere between?", color=GREEN, fontsize=9, ha="right", va="center")
a.set_xscale("log"); a.set_yscale("log"); a.set_xlim(0.09, 100); a.set_ylim(5e-3, 6e3)
a.set_xlabel("frequency (THz)"); a.set_ylabel("rectified current per absorbed watt (A/W)")
a.set_title("(a) The 0.55 um funnel: what is computed, and what a photon allows", loc="left")
a.legend(frameon=False, fontsize=8.8, loc="lower left", bbox_to_anchor=(0.0, 0.46))
a.set_xticks([0.1, 0.3, 1, 3, 10, 30, 100]); a.set_xticklabels(["0.1", "0.3", "1", "3", "10", "30", "100"])

# ---------------------------------------------------------------- (b) the leakage estimate
b = fig.add_subplot(gs[0, 2])
R = 1 / fits[300]["Gqs"]
P = np.logspace(-9, -4, 200)
for frac, col, lab in ((1.0, INK, "at the ceiling"), (1 / 3, BLUE, "a third of it (asymmetry 2)"), (0.09, VERM, "9 % of it (asymmetry 1.2)")):
    beta = frac / ph; eta = beta**2 * P * R / 4; k = eta <= 0.5
    b.plot(P[k], eta[k], color=col, lw=2, label=lab)
    print(f"(b) beta {beta:.2f} A/W, R {R:.0f} ohm: efficiency at 0.1 uW {beta**2 * 1e-7 * R / 4:.2e}")
therm = [(math.pi**2 / 6) * (KB * T) ** 2 / (2 * math.pi * HBAR) for T in (300, 1000)]
print(f"(b) thermal power in one mode, one polarisation: {therm[0] * 1e9:.0f} nW (300 K) to {therm[1] * 1e9:.0f} nW (1000 K)")
b.axvspan(therm[0], therm[1], color="#f3f3f3", zorder=0)
b.text(math.sqrt(therm[0] * therm[1]), 0.25, "one antenna,\nthermal source\n300 to 1000 K", color=GREY, fontsize=8.6, ha="center", va="top")
b.set_xscale("log"); b.set_yscale("log"); b.set_xlim(1e-9, 1e-4); b.set_ylim(1e-7, 1)
b.set_xlabel("absorbed power per element (W)"); b.set_ylabel("conversion efficiency $\\beta^{2}PR/4$")
b.set_title("(b) Harvesting: a nearly ohmic\nelement leaks (estimate)", loc="left")
b.legend(frameon=False, fontsize=8.6, loc="lower right", title="responsivity $\\beta$ at 28 THz", title_fontsize=8.6)

# ---------------------------------------------------------------- (c) devices and lengths, one scale
cx = fig.add_subplot(gs[1, :])


def funnel(Wc, Lc, alpha, Wn, Ld, s=1.0):
    Lt = (Wc - Wn) / 2 / math.tan(math.radians(alpha))
    top = [(0, Wc / 2), (Lc, Wc / 2), (Lc + Lt, Wn / 2), (Lc + Lt, Wc / 2), (Lc + Lt + Ld, Wc / 2)]
    return np.array(top + [(x, -y) for x, y in reversed(top)]) * s


x0 = 0.0
for s, lab in ((1.0, "0.55 um, 100 nm neck:\nthe funnel of the paper"), (0.64, "0.35 um"), (0.36, "0.20 um:\ndevelopment\ndevice")):
    p = funnel(500, 100, 30, 100, 100, s)
    cx.fill(p[:, 0] + x0, p[:, 1], color=FILL if s == 1.0 else FILL2, ec=INK, lw=1.0)
    cx.text(x0 + p[:, 0].max() / 2, -290, lab, ha="center", va="top", color=INK, fontsize=9)
    x0 += p[:, 0].max() + 240
p = funnel(400, 169, 45, 75, 169)
cx.fill(p[:, 0] + x0, p[:, 1], color=FILL, ec=INK, lw=1.0)
cx.text(x0 + p[:, 0].max() / 2, -290, "0.50 um, 75 nm neck:\nthe diode measured at\n28 THz (Zhu 2013)", ha="center", va="top", color=INK, fontsize=9)
x0 += p[:, 0].max() + 230
BARS = ((lamF, INK, f"Fermi wavelength, {lamF:.0f} nm"),
        (VF / (F_IR * 1e12) * 1e9, GREEN, f"path of an electron in one period at 28 THz, {VF / (F_IR * 1e12) * 1e9:.0f} nm"),
        (lam_pl, VERM, f"plasmon wavelength at 28 THz, about {lam_pl:.0f} nm (local estimate)"),
        (100.0, BLUE, "electron-electron mean free path at 300 K, 100 nm (Table I)"),
        (700.0, GREY, "momentum mean free path, 700 nm"))
for i, (L, col, lab) in enumerate(BARS):
    y = 225 - i * 98
    cx.plot([x0, x0 + L], [y, y], color=col, lw=3, solid_capstyle="butt")
    if L < 300: cx.text(x0 + 135, y, lab, va="center", color=col, fontsize=9)
    else: cx.text(x0, y - 62, lab, va="center", color=col, fontsize=9)
cx.set_aspect("equal"); cx.set_xlim(-20, 4000); cx.set_ylim(-420, 290); cx.axis("off")
cx.set_title("(c) The devices and the lengths that matter at 28 THz, to one scale", loc="left")

# ---------------------------------------------------------------- (d) the stages
dx = fig.add_subplot(gs[2, :]); dx.set_xlim(0, 102.2); dx.set_ylim(-2.5, 31); dx.axis("off")
ST = (("Q0", "Prior work, estimates", "no simulation", "Is the answer published?\nLeakage estimate of (b),\nwritten out. What was\nmeasured at 28 THz.", FILL),
      ("Q1", "Classical reference", "existing particle code, hours", "Computed field at 10 and\n28 THz: current, absorbed\npower, map of the\noscillating potential.", FILL),
      ("Q2", "Quantum solver", "new code: the main cost", "Photon-assisted transport\non a graphene lattice.\nSeven acceptance tests,\nthen the cost per run.", FILL2),
      ("Q3", "Quantum response", "days of machine time", "1 to 28 THz, three lengths,\nthree field profiles,\nmirror and rough edges,\n300 K.", FILL2),
      ("Q4", "Heating and verdict", "small model, then text", "Thermoelectric current of\nthe same device; detector\nand harvester figures;\nthe measurement.", FILL2))
W, G0 = 17.4, 3.45
for i, (tag, name, cost, body, col) in enumerate(ST):
    x = 0.4 + i * (W + G0)
    dx.add_patch(FancyBboxPatch((x, 6.0), W, 23.6, boxstyle="round,pad=0.25,rounding_size=0.8", fc=col, ec=INK, lw=1.0))
    dx.text(x + 0.8, 27.3, tag, fontsize=11, fontweight="bold", color=INK, va="center")
    dx.text(x + 0.8, 24.0, name, fontsize=9.4, fontweight="bold", color=INK, va="center")
    dx.text(x + 0.8, 20.9, cost, fontsize=8.3, color=VERM if i >= 2 else GREEN, va="center")
    dx.text(x + 0.8, 18.2, body, fontsize=8.3, color=INK, va="top", linespacing=1.35)
    if i < 4: dx.annotate("", xy=(x + W + G0 - 0.3, 18), xytext=(x + W + 0.4, 18), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.3))
GATE = ("stop if already answered", "gives Q3 its field", "stop if a test fails; the cost\nsets the largest device", "stop if under 1 % of the\nceiling in every case")
for i, t in enumerate(GATE):
    dx.text(0.4 + (i + 1) * (W + G0) - G0 / 2, 1.6, "gate: " + t, fontsize=8.4, color=GREY, ha="center", va="center", linespacing=1.25)
dx.set_title("(d) The stages. Each stage from Q1 on gets its own detailed plan before it runs", loc="left")

fig.savefig(out, dpi=170, bbox_inches="tight")
print("wrote", out)
