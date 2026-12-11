# Stage Q0: prior work and estimates for the infrared regime (2026-11-25)

Plan: `plans/infrared.md`. No simulation was run. Four independent searches
were made, one per topic, each asked for evidence on both sides; the six
sources that carry the conclusions were then checked again at the source.
The estimate of section 2 is `tools/infrared_estimate.py`.

Verification level of each source:

- **A2**: abstract, table or full text read directly in the second check.
- **F**: full text read by the search, not re-read in the second check.
- **A**: abstract or record page only, read by the search.
- **S**: search snippet or secondary source only. Check before citing.

"My arithmetic" marks numbers computed here from sourced inputs.

## 1. Answers to the three questions of the gate

1. **Is the question answered in print? No.** No published calculation or
   measurement establishes whether a transit-time-limited graphene
   geometric diode rectifies by absorbing single photons at a photon energy
   near the Fermi energy. Theory allows it and gives no number for this
   case (section 3). The one measurement at 28 THz has no published
   control against a thermal origin, and no replication (section 4).
2. **Does the harvesting estimate hold? Yes.** The same formula is in the
   rectenna literature, and the best measured 28 THz rectenna converts
   1.7e-8 of the incident power (section 2). Harvesting should be dropped
   from the later stages.
3. **What was measured at 28 THz?** A diffusive device, not a ballistic
   one: mean free path about 45 nm in a 500 nm diode with a 75 nm neck on
   SiO2. Its 190 pA is one tenth of what an ordinary thermoelectric
   response could supply at the same absorbed power (section 4). The
   ballistic models of this project, classical or quantum, do not describe
   that device.

## 2. Harvesting

### 2.1 The estimate

An element of resistance R that is nearly ohmic at dc, with short-circuit
responsivity beta per absorbed watt, delivers at most beta^2 P R / 4 of the
absorbed power P to a load, at an output voltage beta P R / 2. In the
photon-step theory (2.2) the zero-bias responsivity is
(e/hf) (A - 1)/(A + 1), where A is the ratio of forward to reverse current
at the photon voltage hf/e = 117 mV. The efficiency is then

    eta = [(A - 1)/(A + 1)]^2  P R / (4 V_ph^2).

For the 0.55 um funnel, from the static curves on disk (fits to +-0.05 and
+-0.1 V, extrapolated to +-0.117 V):

| static curve | R (ohm) | A at hf/e | photon-step responsivity (A/W) | share of the ceiling 8.54 A/W |
|---|---|---|---|---|
| computed field, either gate (Stage B8) | 1164 | 1.07 | 0.28 | 3.3 % |
| imposed drop at the neck (Stage B7) | 1271 | 1.15 | 0.61 | 7.2 % |
| imposed uniform field (Stage B7) | 1156 | 1.67 | 2.1 | 25 % |

Efficiency per absorbed watt, R = 1164 ohm:

| absorbed power | at the ceiling | photon step on the computed curve |
|---|---|---|
| 0.58 nW (300 K source, one mode, 10 % band at 28 THz) | 1.2e-5 | 1.3e-8 |
| 18 nW (1000 K source, same band) | 3.9e-4 | 4.1e-7 |
| 43 nW (300 K, one mode, all frequencies) | 9.0e-4 | 9.6e-7 |
| 473 nW (1000 K, one mode, all frequencies) | 1.0e-2 | 1.1e-5 |

Three further losses, none included above:

- One 1164 ohm element on a 75 ohm antenna absorbs 23 % of the available
  power if its impedance at 28 THz is its dc resistance, and the efficiency
  per available watt falls by 0.23^2 = 0.05.
- An array of N elements matched to the antenna, in parallel or in series,
  divides the efficiency by N.
- The ceiling responsivity is not available to a nearly ohmic element in
  this theory; the right-hand column is the consistent one.

The plan quoted 2e-3 at 0.1 uW at the ceiling. That number stands, but
0.1 uW is more than a single antenna with a realistic bandwidth collects
from a thermal source. The power in one mode over all frequencies,
(pi^2/6)(kT)^2/h, is an upper bound; in a 10 % band at 28 THz it is 0.6 to
18 nW for sources from 300 to 1000 K (my arithmetic).

### 2.2 What the literature says

| Source | Level | What it shows |
|---|---|---|
| Grover, Joshi, Moddel, "Quantum theory of operation for rectenna solar cells", J. Phys. D 46, 135106 (2013), doi:10.1088/0022-3727/46/13/135106 | A2 (abstract), F (body; equations are images and were not legible) | The dc current under illumination is the dark curve sampled at steps of V_ph = hf/e. Responsivity between the classical I''/2I' and the limit 1/V_ph. For a diode whose reverse resistance R2 is below V_ph^2/P, the efficiency is 0.25 P R2 / V_ph^2 (Secs. 3.2 and 4, for R2 much larger than the forward resistance). The abstract: efficiency improves with reduced reverse dark current and with power. The only speed condition stated is RC. Transit time is not mentioned. Geometric diodes appear in the introduction as candidate rectifiers. |
| Byrnes, Blanchard, Capasso, PNAS 111, 3927 (2014) | F | A 70 ohm antenna and diode develop about 1 mV rms from the Earth's emission, far below kT/q. A slightly asymmetric diode acts as a good diode shunted by a resistor. A useful rectifier would need about 500 kilohm and a step-up of 7000 in impedance. Lists geometric diodes as a candidate that would need a transit much shorter than about 15 fs. |
| Belkadi, Weerakkody, Moddel, Nat. Commun. 12, 2925 (2021), doi:10.1038/s41467-021-23182-0 | A2 (abstract, text, Table 1) | Best measured 28 THz rectenna found. Resonant-tunnelling double-insulator diode, 13 kilohm, 0.5 A/W at zero bias, CO2 laser. Best row of Table 1: open-circuit voltage 91.7 uV, short-circuit current 14.3 nA, coupling 5.1 %, conversion efficiency 17e-9. The text puts earlier rectennas at about 1e-10 and the self-bias at about 100 uV. Several reviews misquote the 17e-9 as a percentage. |
| Fohrmann et al., "Single mode thermal emission", Opt. Express 23, 27672 (2015), doi:10.1364/OE.23.027672 | A2 (abstract) | The power a thermal emitter can put into one mode depends only on its temperature and cannot be raised by resonant coupling. 0.47 uW at 1000 K (S), which equals (pi^2/6)(kT)^2/h. |
| Joshi and Moddel, Appl. Phys. Lett. 102, 083901 (2013); J. Appl. Phys. 118, 084503 (2015) | S, A | Limits of 100 % (monochromatic) and 44 % (solar) for an ideal diode. Not read. |

The form of the estimate is the published one: with A large,
[(A - 1)/(A + 1)]^2 goes to 1 and section 2.1 reduces to the formula of
Grover et al. The estimate adds only the factor for a weak asymmetry, which
is my arithmetic from the standard photon-step responsivity. Belkadi's
Table 1 reproduces as V_oc^2 / (4 R P) = 1.7e-8 (my arithmetic), so the
measured record follows the same law.

**Verdict.** A funnel with a dc asymmetry of 1.07 to 1.7 at the photon
voltage would convert between 1e-8 and 3e-5 of the power it absorbs from a
thermal source in a 10 % band, before mismatch, even if the photon-step
theory applied to it in full. No result of the later stages could change this by the four
orders of magnitude a harvester needs, because the limit comes from the dc
curve and not from the infrared response.

## 3. Rectification by photon absorption in a ballistic conductor

### 3.1 Theory

| Source | Level | What it shows |
|---|---|---|
| Pedersen and Buttiker, Phys. Rev. B 58, 12993 (1998), arXiv:cond-mat/9803306 | A2 (abstract), F | The general theory. The rectified current at second order is a second difference of the transmission in steps of the photon energy, so it needs a transmission that varies with energy on that scale; a point contact with transmission 0 or 1 gives none. The photon-step (Tien-Gordon) picture assumes the internal potential follows the applied one and, in the abstract's words, predicts a zero-bias current for a symmetric barrier "in violation of basic symmetry principles". With the internal potential computed, the current is proportional to the asymmetry. Corrections of order hf/E_F are dropped, so hf near E_F is outside the theory as written. Transit time is not analysed. |
| San-Jose, Prada, Kohler, Schomerus, Phys. Rev. B 84, 155408 (2011), arXiv:1103.5597 | A2 (abstract, Secs. I and II), F | The closest calculation: a ballistic graphene ribbon with an oscillating gate over one half, Floquet scattering, zero temperature. No current in the slow limit; a current needs a frequency above v_F/L, a period shorter than the transit. With a weak drive the one-photon probability is (U/2hf)^2 times a transmission, so the current falls as 1/f^2 at fixed amplitude. About 3 nA for a 10 um ribbon, 40 ueV drive, 0.5 THz. The largest part comes from energies within one photon of the Dirac point. Not a funnel; no temperature, no dephasing. |
| Moskalets and Buttiker, Phys. Rev. B 66, 205320 (2002) | F | One oscillating parameter gives a dc current if spatial symmetry is broken and the drive is fast. If the scattering matrix hardly varies over hf, no current. |
| Polianski and Buttiker, Phys. Rev. B 76, 205308 (2007), arXiv:0707.3159 | F (first three quarters) | The only source found on how coherent rectification falls above the inverse dwell time: mean-square second-order conductance as 1/f^4 without interactions, 1/f^3 to 1/f^6 with them. The result depends on where the ac voltage is applied. |
| Vavilov, Ambegaokar, Aleiner, Phys. Rev. B 63, 195313 (2001) | F | Open quantum dot: the photovoltaic part of the current saturates at high frequency and does not vanish; its variance falls as 1/T. |
| Pershin and Piermarocchi, arXiv:cond-mat/0507698 | F | A bent single-mode ballistic wire: the zero-bias photocurrent peaks at hf = E_F. For E_F = 1 meV at 10 mK. |
| Feng and Hu, Phys. Rev. B 48, 5354 (1993) | S | Predicted a responsivity near e/hf for a ballistic point contact matched to its antenna. |
| Yakubo, Feng, Hu, Phys. Rev. B 54, 7987 (1996) | S | Wave-packet simulations: photon absorption changes the transmission when the period is short compared with the traversal of the field region, and depends strongly on the width of that region. Not read; it bears directly on a transit-limited device. |
| Glazov and Ganichev, Phys. Rep. 535, 101 (2014), arXiv:1306.2049 | F (most) | Regime map for graphene: classical for hf far below E_F, quantum as hf approaches E_F; absorption within the band needs scattering for hf below E_F. |

### 3.2 Experiment

| Source | Level | What it shows |
|---|---|---|
| Wyss et al., Appl. Phys. Lett. 63, 1522 (1993); Janssen et al., J. Phys. Condens. Matter 6, L163 (1994) | S | Open ballistic point contacts under 0.3 THz and far-infrared light: the signals were assigned to heating of the contacts and to classical rectification, not to photon absorption. |
| Otteneder et al., Phys. Rev. Applied 10, 014015 (2018), arXiv:1712.07984 | F | Photon-assisted transport was found in point contacts only in the tunnelling regime, at 4 K, and falls more than tenfold from 0.69 to 1.63 THz. |
| Jiang et al., Phys. Rev. B 84, 125429 (2011), arXiv:1105.6262 | A2 (abstract), F | Second-order dc currents in unpatterned graphene under a CO2 laser at room temperature, at hf of 114 to 135 meV with E_F about 300 meV. So dephasing at 300 K does not remove second-order currents at this photon energy. The asymmetry is the substrate and oblique incidence, not a shape. |

### 3.3 What it means for the funnel

In favour of a response at 28 THz: coherent theory allows a zero-bias
current in an asymmetric ballistic conductor, and the classical transit
cut-off is not a cut-off in it. Against a large one: every such current
carries the factor (e V_ac / hf)^2 and needs a transmission that varies
over hf; the calculated tails above the inverse dwell time fall as a power
of frequency; the favourable calculations are at zero temperature with hf
far below E_F or at meV energies; and open ballistic point contacts showed
heating. None of the sources treats a many-mode funnel at hf = 0.85 E_F
and 300 K.

One point changes the design of a quantum model. With a long momentum
relaxation time the absorption at 117 meV is not mainly the Drude
absorption: at 300 K the thermal tail of the interband transitions gives a
real sheet conductivity of 0.04 to 0.06 e^2/4hbar against 0.012 for the
Drude term at 0.7 ps (computed by the search from the standard formulas; I
did not recompute it), and measured values in the blocked window are near
0.3 (Li et al., Nat. Phys. 4, 532 (2008), via a review; S). The classical
particle code has no interband transitions. A lattice model has both bands.

## 4. The measurement at 28 THz and the thermal alternative

### 4.1 The measurement

Zhu, Joshi, Grover, Moddel, J. Phys. D 46, 185101 (2013). Read in full for
this project on 2026-11-10 (`paper/refs_verification.md`); not readable
today (paywall), so nothing new was verified in it.

- Recorded on 2026-11-10: neck 75 nm, shoulder 400 nm, diode 500 nm long,
  measured mean free path about 45 nm, zero-bias responsivity 0.12 A/W for
  the stand-alone diode and 0.0285 A/W for the rectenna diode, 190 pA
  measured against 270 pA estimated, RC the only speed limit discussed.
- From secondary sources today (S): exfoliated graphene, resistance
  3 kilohm, antenna 100 ohm, coupling 12 %, chopped CO2 laser with lock-in
  detection, a cosine-squared dependence on polarisation.
- **Not found, then or now:** the laser intensity at the device, a
  symmetric-device control, a reversed-diode control, the gate dependence
  of the optical signal, and any argument against a thermal origin. The
  2026-11-10 record does not mention them. The paper has to be re-read
  for these before anything is written about it.
- My arithmetic: 270 pA at 0.0285 A/W is 9.5 nW delivered to the diode.

No later measurement above 3 THz on a geometric diode or ballistic
rectifier was found, and no published criticism, replication or thermal
reinterpretation of the 28 THz result.

### 4.2 The thermal alternative

| Source | Level | What it shows |
|---|---|---|
| Song, Rudner, Marcus, Levitov, Nano Lett. 11, 4688 (2011), arXiv:1105.1142 | F | The hot-carrier current at a junction is (S1 - S2) dT / R and vanishes for uniform density. Several sign changes with gate voltage distinguish it from a photovoltaic current. |
| Badioli et al., Nano Lett. 14, 6374 (2014), arXiv:1601.04531 | F | Closest experiment: graphene on SiO2 with Ti/Au contacts at 6 to 10 um, zero bias. Both contributions are thermoelectric: heating by absorption in the SiO2 phonon band, and absorption in the graphene at the contact edge. Relative units only. |
| Castilla et al., Nano Lett. 19, 2765 (2019); Nat. Commun. 11, 4872 (2020) | F | Encapsulated junctions with antennas, 1.8 to 4.2 THz and 6 to 10 um: thermoelectric, 25 to 27 mA/W external, 80 pW/Hz^1/2, cooling length 0.5 um, about 7 K per absorbed microwatt. |
| Cai et al., Nat. Nanotechnol. 9, 814 (2014) | A | Two-terminal graphene with dissimilar contacts at terahertz frequencies: 700 V/W per absorbed watt. |
| Harzheim et al., Nano Lett. 18, 7719 (2018), doi:10.1021/acs.nanolett.8b03406 | A2 (abstract, introduction), F | In bow-tie constrictions 100 nm wide the local Seebeck coefficient changes by orders of magnitude (118 uV/K in the bulk, below 1 at the neck, per the body), attributed to the mean free path shortened by edge scattering. A constriction is a thermocouple made of one material. The authors warn that this affects photocurrent measurements. |
| Szakmany et al., Sci. Rep. 9, 9606 (2019) | F | Single-metal antenna-coupled thermocouples at 28.3 THz: a step in wire width alone gives a thermoelectric voltage that is largest for polarisation along the antenna. |
| Semkin et al., Nano Lett. 23, 5250 (2023), arXiv:2303.16782 | F | Suggests in its introduction that contact-geometry effects may have been at work in graphene geometric rectifiers and were never tested. |
| Auton et al., Nat. Commun. 7, 11670 (2016) | F | The counter-example: in an encapsulated four-terminal ballistic rectifier at low frequency the sign for electrons and holes is opposite to the Seebeck prediction. |

Established in this literature: without bias, the dc response of graphene
devices with a junction or a contact, from visible light to the
mid-infrared, is mainly thermoelectric; hot carriers cool in 1 to 2.5 ps
over 0.3 to 1 um; metal contacts dope the graphene over 0.1 to 0.3 um.

**A correction to the plan.** Section 5 of the plan said a thermoelectric
model of the funnel needs the doping by the contacts, because a uniformly
doped channel between cold contacts gives no thermoelectric voltage. The
statement about uniform Seebeck coefficient is right, but Harzheim et al.
show that a constriction with scattering edges does not have a uniform
Seebeck coefficient. A funnel can be a thermocouple by its shape.

**Size (my arithmetic).** 700 V/W per absorbed watt across 3 kilohm is
0.23 A/W. At the 9.5 nW of section 4.1 that is 2.2 nA. The measured 190 pA
is 9 % of it. A thermoelectric response with a tenth of the asymmetry of a
dissimilar-contact device would account for the whole signal, and it would
also follow the polarisation of the antenna. This shows the thermal
explanation is available, not that it is right. For the 0.55 um funnel the
same 700 V/W across 1164 ohm is 0.6 A/W, twice the photon-step figure of
section 2.1.

## 5. Numbers for the field at 28.3 THz (943 cm^-1)

| Quantity | Value | Level |
|---|---|---|
| hBN, in plane | 8.2 to 8.8, loss below 0.03 | parameters S to F, values computed by the search |
| hBN, out of plane | 1.6 to 2.1 | same |
| hBN, geometric mean | 3.6 to 4.2 | same |
| SiO2, real part | 4.1 to 4.7 | data files read by the search |
| SiO2, imaginary part | 0.085, 0.23 or 0.9 in three datasets | same; unresolved |
| Plasmon wavelength, model dielectric 3.8, local | 48 nm | recomputed here |
| same, non-local intraband response | 63 nm, phase speed 1.8 v_F | recomputed here |
| Encapsulated, full non-local response at T = 0 | 55 to 59 nm | computed by the search |
| Measured, encapsulated graphene at 116 meV | down to about 70 nm (at a density not extracted), quality about 25 | Woessner et al., Nat. Mater. 14, 421 (2015), F through a summariser |

Consequences:

- 943 cm^-1 lies between the two phonon bands of hBN (760 to 830 and 1360
  to 1614 cm^-1). The effective dielectric constant there is close to the
  3.8 the models already use. The plan's concern about substrate phonons
  applies to SiO2, whose loss at this frequency is uncertain by a factor of
  ten, and not to an encapsulated device.
- The plan's 48 nm for the plasmon wavelength was the local estimate. With
  the non-local response it is about 60 nm. The particle code contains the
  non-local intraband response, so a classical run would produce the
  longer wavelength without change.
- The local Drude conductivity is 20 to 35 % wrong for the wavelength at
  this density (Lundeberg et al., Science 357, 187 (2017): more than 10 %
  once the phase speed is below 2 v_F; F through a summariser).
- No coupling efficiency for a graphene-loaded bow-tie near 10 um was
  found. Gold bow-ties at 28 THz are quoted at about 100 ohm without a
  simulation.

## 6. What this changes in the plan

1. **Harvesting is closed** by section 2 and leaves the later stages.
2. **The detection question is open in print** and the gate of Q0 does not
   stop the study.
3. **The thermoelectric estimate moves forward.** It is cheap, it is the
   established mechanism in this frequency range, and a funnel can produce
   it by shape. If it gives a few tenths of an ampere per absorbed watt
   for the funnel, a rectified current from photon absorption could be at
   most comparable, since the photon-step figure is 0.28 A/W, and the two
   could not be told apart by polarisation.
4. **The measured device is outside the ballistic models.** With a mean
   free path of 45 nm it is diffusive. Stage Q3's run of "the 0.50 um
   device of the measurement" would not describe it and should be dropped
   unless the paper, re-read, says otherwise.
5. **A quantum model needs both bands**, because interband absorption is
   comparable to or larger than Drude absorption at 117 meV in clean
   graphene at 300 K.
6. **What the remaining stages could deliver has narrowed.** The practical
   outcomes are now a detector figure and a statement of principle. Antenna
   coupled thermoelectric graphene detectors already reach 27 mA/W and
   80 pW/Hz^1/2 in the mid-infrared.

## 7. Not read, and access

- Not readable today: Zhu et al. 2013 (full text); Zhu's thesis; Grover's
  thesis and the chapter "Optical frequency rectification" in Rectenna
  Solar Cells (Springer 2013), which is the only place the photon-step
  theory is derived for diodes that are not tunnel diodes; Yakubo, Feng and
  Hu 1996; Joshi and Moddel 2015; Cai et al. 2014 beyond its abstract.
- Blocked pages were not worked around. The fetch tool saved some PDFs it
  could not parse into the session's `tool-results` folder; they were not
  opened.
- Many journal references of section 3 were given from memory by the
  search and confirmed only by arXiv number or DOI. Check each before
  citing.
