# Plan: the infrared regime (Stages Q0 to Q4)

Written 2026-11-24, before any code or run. Awaiting approval. Figure:
`plans/infrared.png` (script `tools/infrared_plan_fig.py`, which reads
results on disk only and prints the numbers quoted here).

This is the outline of a new line of work, not of one stage. Only Stage Q0
is specified fully. Each stage from Q1 on gets its own detailed plan and
figure for approval before it runs, as every earlier stage did. The paper
is not touched by any of this.

## 1. The question

The paper's verdict covers the classical regime, up to a few terahertz. At
28 THz, where a response of a 0.5 um geometric diode was measured (Zhu et
al. 2013: 190 pA against 270 pA predicted from the dc curve), our models
give nothing, and the paper says they do not apply there. Two claims in the
literature rest on that regime: that a geometric diode rectifies infrared
light, and that it could harvest it.

**Does a graphene funnel rectify by its shape at 28 THz once the absorption
of single photons is in the model, and if it does, can it harvest power or
only detect?**

## 2. Scales (figure panels a and c)

Density 1.4e12 cm^-2 as in the paper, 300 K, dielectric constant 3.8.

| quantity | value |
|---|---|
| photon energy at 28.3 THz | 117 meV = 0.85 E_F = 4.5 k_B T |
| ceiling, one electron per absorbed photon, e / hf | 8.5 A/W |
| photon energy equals k_B T at | 6.3 THz |
| path of an electron in one period at 28 THz | 35 nm |
| Fermi wavelength | 30 nm |
| transit of the 0.55 um funnel in periods, f L / v_F | 15 (classical response is halved at 0.4) |
| plasmon wavelength of the ungated sheet at 28 THz, local estimate | about 48 nm (q / k_F = 0.6, phase speed 1.4 v_F) |
| subband spacing in a 100 nm neck; modes in it | 21 meV; 7 |
| electron-electron mean free path at 300 K (Table I of the paper) | 100 nm |
| interband absorption at 28 THz relative to undoped graphene | 4 % (Pauli blocked at this density) |

Three things follow.

1. The photon energy is close to the Fermi energy. An electron that absorbs
   one photon nearly doubles its momentum. A classical trajectory in a weak
   field cannot describe that.
2. The oscillating field will not be smooth. The device is about eleven
   plasmon wavelengths long, and the plasmon wavelength is close to the
   distance an electron travels in a period. The transit-time averaging
   that removes the classical response in a spread field need not apply to
   such a field. The local estimate of the wavelength is itself doubtful at
   q / k_F = 0.6.
3. The electron-electron mean free path is a fifth of the device at 300 K.
   A phase-coherent quantum calculation overstates interference there.

## 3. What is on disk already (panel a)

For the 0.55 um funnel, per absorbed watt:

- Imposed field (Stage B7): 0.70 A/W at 1 THz; at 10 THz 0.00 +- 0.03
  (uniform) and 0.05 +- 0.03 (drop at the neck); at 30 THz -0.02 +- 0.03
  and 0.02 +- 0.03.
- Computed field (Stage B8): 0.12 and 0.13 A/W at 1 THz for the two gates.
  The highest frequency run is 6 THz. **There is no computed-field run at
  10 or 28 THz.** The paper's "nothing at 30 THz" is an imposed-field
  statement.

So even the classical answer at 28 THz is incomplete: the field that
consequence 2 above is about was never computed there.

## 4. The harvesting estimate (panel b)

A rectenna that harvests must hold a voltage across its load. The funnel is
nearly ohmic at dc (computed asymmetry 1.05, measured asymmetries of 2 at most),
so that voltage drives a current back through it. For an element of
resistance R with short-circuit responsivity beta, the best load gives an
efficiency of beta^2 P R / 4, where P is the absorbed power. With
R = 1.16 kilohm (the 0.55 um funnel) and 0.1 uW absorbed:

| responsivity at 28 THz | efficiency at 0.1 uW |
|---|---|
| the ceiling, 8.5 A/W | 2e-3 |
| a third of it (what a dc asymmetry of 2 would give in the photon-step theory) | 2e-4 |
| 9 % of it (asymmetry 1.2) | 2e-5 |

A thermal source delivers 43 nW (300 K) to 470 nW (1000 K) to one antenna
mode in one polarisation, before any loss. The efficiency stays
proportional to power, as it was in the terahertz range, because the
leakage is ohmic. This estimate is mine and is not checked against the
literature; Stage Q0 writes it out with the antenna mismatch and checks it.
If it holds, the harvesting question is answered without a simulation and
the remaining stages are about detection only.

## 5. The stages (panel d)

### Q0. Prior work and estimates. No simulation.

- Search and read, with every source verified as in
  `paper/refs_verification.md`:
  1. photon-assisted (Floquet) transport in asymmetric ballistic
     conductors, quantum ratchets and the mesoscopic photovoltaic effect;
  2. the quantum theory of rectenna diodes that steps the dc curve by
     hf / e, and whether anyone has tested its assumption of an
     instantaneous response for a geometric diode;
  3. what dominates the measured mid-infrared response of graphene
     devices: thermoelectric, photovoltaic or bolometric;
  4. the 28 THz measurement itself: power, polarisation, controls, doping;
  5. the optical constants of SiO2 and boron nitride near 28 THz, and the
     non-local conductivity of graphene at q / k_F of 0.6;
  6. later optical-frequency measurements on geometric diodes.
- Write out the estimate of section 4.
- Output: `results/INFRARED_PRIOR.md`.
- **Gate:** if the question is already answered in print, stop and report.
  If the harvesting estimate holds, drop harvesting from the later stages.
- Cost: comparable to the prior-work search of 2026-11-10.

### Q1. The classical reference at 10 and 28 THz. Existing particle code.

- The 0.55 um funnel, its mirror-symmetric control and the strip, two
  gates, with the computed field, at 10 and 28.3 THz. Output: rectified
  current, absorbed power and the map of the oscillating potential.
- The time step and the grid must be refined first: 2.5 fs is 14 steps per
  period at 28 THz and 5 nm is ten cells per plasmon wavelength. I expect
  runs of about an hour each in place of four minutes; the detailed plan
  gives the convergence checks.
- **Gate:** none. Whatever it finds, it supplies the field for Q3 and the
  classical number the quantum result must be compared with.

### Q2. The quantum solver. New code; this is the main cost.

- Electrons on a graphene lattice with the lattice constant scaled up by a
  factor s, crossing a potential that oscillates at the drive frequency.
  The rectified current is taken to second order in the drive from
  scattering states at the energies E and E +- hf.
- Acceptance tests before any production run:
  1. conductance steps of a ribbon, and the conductance of the neck
     against the classical value;
  2. the same result at s = 2, 3 and 4 on the 0.20 um device;
  3. current conservation: the dc currents at the two contacts agree;
  4. a mirror-symmetric device gives zero;
  5. a uniform oscillating potential across a barrier gives the known
     Bessel-function weights of the photon sidebands;
  6. the second-order result agrees with a full calculation with
     sidebands at small amplitude;
  7. at 1 THz, where hf is 4 meV, the model reproduces the trajectory
     code with the same imposed field (0.70 A/W for the 0.55 um funnel).
     A disagreement here is a finding to be understood, since seven modes
     in the neck may diffract, and the tolerance will be set in the
     detailed plan.
- **Cost, and a correction.** I said earlier that the 0.55 um device fits
  on this Mac. It does, but slowly. The photon energy limits the scaling to
  s of about 3, because the bands must stay linear up to E_F + hf. That
  gives 1565 sites across the leads and 740 slices. One dense solve of that
  size takes 0.19 s here (measured), which I estimate at five to ten
  minutes per energy and of the order of a day per configuration. The
  0.20 um device takes minutes. Q2 ends by measuring this.
- **Gate:** stop if a test fails and cannot be explained. The measured cost
  decides whether Q3 includes the 0.55 um device or stops at 0.35 um.

### Q3. The quantum response. Days of machine time.

- Frequencies 1, 3, 10 and 28.3 THz; three lengths at one density (0.20,
  0.35, 0.55 um); three field profiles (uniform, drop at the neck, the map
  from Q1); mirror edges and rough edges; 300 K. The 0.50 um device of the
  measurement at 28.3 THz. About forty runs.
- **Gate:** if the response is below 1 % of the ceiling (0.09 A/W) in
  every case at 28 THz, stop and report a negative result without Q4.

### Q4. Heating, and the verdict.

- The thermoelectric current of the same device under the same absorbed
  power. A uniformly doped channel between two cold contacts gives no
  thermoelectric voltage whatever its shape, so this model needs the
  doping by the metal contacts, and its plan depends on what Q0 finds.
- Detector figures (noise-equivalent power), the harvesting figures with
  the leakage of section 4, and the comparison with the 190 pA measured.

## 6. Guesses, recorded before any run

- Q1: no classical rectified current above the 0.05 uA floor at 28 THz for
  either gate, with an absorbed power that is not small.
- Q3: with a uniform field, below 1 % of the ceiling at 28 THz. With the
  field of Q1 I do not know; up to 10 % of the ceiling would not surprise
  me.
- Harvesting: below 1e-3 at 0.1 uW per element in every case.

## 7. What the result will not cover

- One electron at a time, phase coherent. Collisions between electrons,
  which at 300 K happen within 100 nm, are left out.
- The field comes from the classical run and does not respond to the
  quantum current.
- A constant dielectric. The optical phonons of SiO2 and boron nitride lie
  near 28 THz and will change the field; Q0 finds the numbers and the
  detailed plan of Q1 decides whether a second dielectric constant is run.
- The scaled lattice does not have the atomic structure of a real edge.
- No measurement tests the model, as in the paper.

## 8. Approval asked

Stage Q0 only. It costs no machine time, and its result decides whether
the harvesting question is closed and how Q1 to Q4 are specified.

## 9. Outcome of Q0 (2026-11-25)

Record: `results/INFRARED_PRIOR.md`. No simulation was run.

- Gate: the question is **not** answered in print, so the study is not
  stopped by Q0. Harvesting **is** closed by the estimate, which has the
  form published by Grover, Joshi and Moddel (2013), and leaves the later
  stages.
- Corrections to this plan:
  - Section 2: the plasmon wavelength at 28 THz is about 60 nm with the
    non-local response, not 48 nm. Panel (c) of the figure shows the local
    estimate.
  - Section 2: interband absorption is not negligible. In clean graphene at
    300 K it is comparable to or larger than the Drude absorption at
    117 meV.
  - Section 4: 0.1 uW is more than one antenna with a 10 % band collects
    from a thermal source (0.6 to 18 nW for 300 to 1000 K).
  - Section 5, Q4: a funnel with scattering edges has a non-uniform Seebeck
    coefficient (Harzheim et al. 2018), so it can be a thermocouple by its
    shape, without contact doping.
  - Section 7: at 28 THz hBN is between its phonon bands and its effective
    dielectric constant is close to 3.8. The concern applies to SiO2.
- The measured 28 THz device had a mean free path of 45 nm and is
  diffusive. The ballistic models do not describe it.
- Proposed change of order, not yet approved: the thermoelectric estimate
  (Q4) before the classical reference (Q1) and the quantum solver (Q2).

## 10. Decision (2026-12-10)

The study stops after Q0, at Todd's decision. Stages Q1 to Q4 are not
planned in detail and not run. The question that started it, whether a
graphene geometric diode could harvest infrared power, is answered by the
estimate in `results/INFRARED_PRIOR.md`, section 2. Whether a ballistic
funnel rectifies at 28 THz by absorbing single photons stays open. If the
work is taken up again, the cheap first step is the thermoelectric estimate
for the funnel, and the 28 THz paper has to be re-read for its controls.
