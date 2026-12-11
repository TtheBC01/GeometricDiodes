# Cold read of the twelfth draft (2026-12-10)

One independent read of the draft committed as `76b5b9a` (36 pages), by a
reader shown only the rendered paper and the section sources: no earlier
review, no results file, no plan. It was asked for clarity and
consistency, not for a judgement of the science. The paragraph on the
28 THz measurement in Sec. V D was excluded, because it was being
rewritten at the same time (see `results/INFRARED_PRIOR.md`).

I then checked every finding of group A against the source lines, the
supplement and, where needed, the run data. **[V]** marks a finding I
verified myself. Line numbers in `ballistic.tex` after line 263 are those
of the file after the 28 THz paragraph was rewritten (ten higher than in
`76b5b9a`). Except for that paragraph, nothing in the paper has been
changed.

## Summary

The numbers of the abstract and the conclusion match the body. The read
found no wrong result. It found eighteen statements that are wrong or
contradict another place as written, sixteen of which I confirmed; each
is a one-line fix. Most of them sit in the parts that the shortening
rewrote: the count of conditions, "leads seven decay lengths long", the
factor by which computing the field lowers the response, the gate
condition, and limitation 6.

The larger problem for a first reader is naming. "The 1 um funnel" is
named by its neck and is 27 um long; "the 0.55 um funnel" and "the 6 um
funnel" are named by their length; "the 175 nm funnel" of Sec. IV and
"the 6 um funnel" of Sec. V are the same device. The drive that leaves
only the shape has three names. The device labels G1 to G4 are used four
sections before they are defined, and G1 and G2 are also the names of
two expansion coefficients.

## A. Wrong or contradictory as written

1. **[V] The count of conditions.** `intro.tex:119-130` says "four
   conditions" and gives five sentences with "must", one of which (the
   field must be computed) is about the model and not the device.
   `discussion.tex:50` has a "first condition" of size and
   `discussion.tex:82` "four further conditions" (mean free path, edges,
   contacts, gate), which makes five, and a different list.
   `conclusion.tex:53` says "on those conditions". *Fix:* one list
   everywhere: short, edges specular enough, contacts that absorb oblique
   electrons, a distant gate. The computed field is stated separately as
   what the model needs. In the discussion: "Three further conditions
   follow from Sec. V E, and the mean free path is not one of them."
2. **[V] "Leads seven decay lengths long."** `discussion.tex:38`,
   `conclusion.tex:26`. In Table II the 7.5 is the length of the device;
   a 12 um lead is 3.3 decay lengths. *Fix:* "where the device is seven
   decay lengths long".
3. **[V] Limitation 6.** `discussion.tex:373`: "The lead length was
   varied for the 1 um funnel at the reference point only." Sec. IV A
   also runs the 175 nm funnel and the 1 um valve with 1 um leads
   (`plasmonic.tex:51`, `:118`, `:137`). *Fix:* "varied systematically
   for the 1 um funnel at the reference point only; the 175 nm funnel
   and the 1 um valve were run with one shorter lead."
4. **[V] "Stays at 0.35 to 0.50 uA up to 3 THz."** `ballistic.tex:351`,
   under the 30 nm gate. Ten lines on the same current is 0.89 uA at
   0.3 THz (`:361`). The runs give 0.52, 0.35 and 0.50 uA at 1, 1.8 and
   3 THz. *Fix:* "between 1 and 3 THz".
5. **[V] The gate condition in the conclusion.** `conclusion.tex:49`:
   "a gate farther away than a twentieth of the length". Only two
   distances were computed: at a twentieth the circuit wins, at half the
   length the shape wins (`ballistic.tex:369-372`). *Fix:* "a gate at
   about half the length of the device or farther; at a twentieth the
   gate connection rectifies more than the shape."
6. **[V] "Use the funnel as a matched horn."** `discussion.tex:288`, for
   a gated device of a micrometre or more. Sec. IV A shows that at 300 K
   that funnel gives 0.83 to 0.85 of a plain strip and that the funnel is
   never systematically better (`plasmonic.tex:63-69`); the horn result is
   the 175 nm funnel at 100 K at one resonance. *Fix:* "do not expect the
   funnel to act as a diode: at room temperature a plain strip with the
   same terminations does as well. A taper earns its place only as a
   matched horn at its resonance, which we find at 100 K (Sec. IV A)."
7. **[V] Eq. (19) and "half a micrometre".** `discussion.tex:58` says the
   criterion gives 0.4 um at 1 THz; `discussion.tex:296` says "make it
   short, by Eq. (19): half a micrometre". The 0.5 is the half-response
   point with the computed field. *Fix:* "make it short: 0.4 to 0.5 um
   for 1 THz, leads included".
8. **[V] The factor by which computing the field lowers the response.**
   "Five to seven" in the abstract and `intro.tex:124`; "six- to
   sevenfold" at `discussion.tex:82` and `:316`; "a sixth ... or a
   seventh" at `ballistic.tex:310`. The ratios are 5.3 and 5.6 per
   absorbed watt for the two gates and 6 to 7.4 on the 75 ohm antenna.
   *Fix:* "five- to sevenfold" in the discussion; at `ballistic.tex:310`
   say which definition gives which.
9. **[V] Heating at 100 K.** `models.tex:354-357`: "With the measured
   cooling times ... 20 to 28 % on the average at 100 K." The
   supplement's table gives 105 to 108 K (5 to 8 %) with the measured
   2.5 ps; 120 to 128 K is the row for an assumed 10 ps, and the
   supplement says no value is known for 100 K. *Fix:* "at 100 K, 5 to
   8 % with the room-temperature cooling time of 2.5 ps and 20 to 28 % if
   cooling is four times slower, as it may be below 200 K."
10. **[V] Fig. 12(c) cited for what it does not show.**
    `ballistic.tex:511-516` cites it for the static conductance and
    asymmetry; the panel is the potential on the axis. *Fix:* "The
    static runs show the same departure from a series connection: ...
    Figure 12(c) shows the potential on the axis: the drops at the
    contact planes grow as T falls."
11. **[V] "About two fifths."** `intro.tex:114` gives the median of the
    share with 1 um leads as if it were the result; everywhere else it is
    4 to 54 % with a median of 39 %. *Fix:* "between 4 and 54 % (median
    two fifths)".
12. **[V] "Validated against analytic limits only."**
    `discussion.tex:312`, against "analytic limits and benchmarks" in
    `intro.tex:98` and the list of benchmarks in Sec. II. *Fix:*
    "against analytic limits and published benchmarks, not against a
    measurement on these devices."
13. **[V] Fig. 1(d) is never cited.** Only (a), (b), (c) and the whole
    figure are. *Fix:* cite it at `dc.tex:295-299`.
14. **[V] Two ranges for the strip with 1 um leads.**
    `discussion.tex:40` gives 0.07 to 0.19 A/W; `discussion.tex:112`
    "the terminations of the same device, or of a strip, 0.10 to
    0.18 A/W". *Fix:* give the strip its own range at `:112`.
15. **[V] A null result listed as a value.** Table VII has
    "R_I = 0.05 A/W (uniform field)" for the 6 um funnel at 1 THz; the
    body has 0.05 +- 0.04 and concludes that the device is not a
    terahertz rectifier. The read suspected a slip at `ballistic.tex:74`
    ("0.05 +- 0.04 ..., i.e. 0.05 A/W"); it is not one, since
    `results/BALLISTIC_THZ.md` gives R_I = 0.05 +- 0.04 A/W, but the
    error should be carried. *Fix:* "0.05 +- 0.04 A/W, consistent with
    zero" in both places.
16. **[V] The control points.** `ballistic.tex:156-158`: mirror versions
    of "G1 to G4 ... at 0.1, 1 and 10 THz and for both field profiles
    all 22 control points". Four devices, three frequencies and two
    profiles would be 24. `results/bshort/S4.csv` has 22 rows: G1 at 0.1
    and 1 THz only, G2 to G4 at all three. The supplement's test T20
    names G2 to G4 only. *Fix:* "(G1 at 0.1 and 1 THz only)".
17. **Da and the widths (not verified).** `models.tex:207-213` defines
    Da with "the lead width W"; `dc.tex:168-170` evaluates it "in a 1 um
    channel", and the slip length of 0.4 um in the same paragraph matches
    a legend entry of 0.1 W only for W = 4 um. Which width enters Da for
    the scaled valve has to be checked against the run before the text
    is changed.
18. **[V] A claim about the valve that the body does not make.**
    `discussion.tex:17`: "neither a wider channel, shorter leads nor a
    matched antenna brings its shape above 0.02 A/W". The body and the
    supplement give the matched antenna only as an efficiency (at most
    2.2e-6 for the shape, 4.0e-5 with the DS termination). *Fix:*
    "neither a wider channel nor shorter leads brings its shape above
    0.02 A/W, and a matched antenna does not bring its efficiency at the
    drift limit above 4e-5."

## B. Unclear on first reading

Not verified line by line; I have read each and agree unless noted.

1. **Devices named by different dimensions, and one device with two
   names** (see the summary). *Fix, small version:* say at first use in
   each section which dimension is meant ("the funnel with a 1 um neck"),
   and state in Secs. IV A and V that "the 175 nm funnel" and "the 6 um
   funnel" are device D. *Large version:* a device table in Sec. II A
   with one label per device and both dimensions, used throughout.
2. **G1 and G2 are expansion coefficients (`models.tex:66`,
   `ballistic.tex:6`) and device names.** Rename the coefficients.
3. **The shape-only drive has three names:** "symmetric termination" or
   "symmetric drive" (Secs. II and IV), "antisymmetric shape-only drive"
   (`ballistic.tex:349`), "the drive that leaves only the shape". Use
   "shape-only drive" and "DS termination" everywhere.
4. **Labels and floats out of place.** G3 appears at `models.tex:96` and
   G2 at `dc.tex:13`; they are defined in Sec. V C and Table V. Figures
   10 to 12 are printed three to five pages after they are discussed,
   inside the Discussion. *Fix:* move the device table to Sec. II A and
   the three figure environments to their first citations.
5. `ballistic.tex:362`: "more than twice" beside 0.20 and 0.13 A/W. The
   factor is for the currents (1.15 against 0.48 uA). Say so.
6. `ballistic.tex:93-96`: three transfers, two "corresponding"
   responsivities. Name the two drops they belong to.
7. `plasmonic.tex:439`: "the seven points followed in time" cannot be
   identified. Name them: the reference point at two temperatures and
   the five thin-gate points of Table IV.
8. Sec. IV C gives efficiencies up to 5e-4 and a "design rule", and the
   next paragraph withdraws the top of the range. Signpost the first
   paragraph as the small-signal law and move the design rule after the
   check.
9. Table III mixes factors, percentages and absolute values under a
   caption that says the entries are factors, and has two empty cells
   without a note.
10. `ballistic.tex:67-69`, the explanation of the slow roll-off, is
    opaque. A rewording is in the read's report.
11. `ballistic.tex:543-550`: three unrelated caveats in one sentence.
12. "Diodicity" and "asymmetry" mean both the ratio and its excess over
    one ("at most three per cent", "is 1e-3 to 3e-2", against "1.07" and
    "about 40"). Write D - 1 for the small numbers.
13. `dc.tex:295`: "The steady-flow asymmetries are also slow. The
    inertial one is ..." and nothing about the other.
14. The plain channel is compared as funnel over channel in the body and
    Table II and as channel over funnel in `conclusion.tex:27`.
15. "The element" and "the plasmonic element" are never defined.
16. `ballistic.tex:553-557`: the headline 0.12 A/W is the value at
    0.1 V; the small-signal fit gives 0.10. Say in one sentence that the
    small-signal response is 0.10 to 0.12 A/W.

## C. Minor

Eighteen items in the read's report: a width called a lead (Fig. 1
caption), "decay length" used without a definition, "gate swing" beside
"gate overdrive", symbols with two meanings (h, S, Phi, T), a "share" of
up to 5, a caption that says 0.91 THz where another says 1 THz, three
pointers to the Supplemental Material that are only partly met, and two
supplement headings that mention drafts.

## The hardest places, in the read's order

1. `models.tex:267-312`, the paragraph on the momentum equation.
2. `plasmonic.tex:58-88`, the plain-channel control.
3. `plasmonic.tex:276-306` with `:411-442`, the two solvers and two
   viscosity laws.
4. Sec. V E, `ballistic.tex:287-584`: paragraphs of 30 to 50 lines with
   every number given for two gates.
5. `discussion.tex:72-103` and Table VII.

## What the read did not cover

No number was recomputed from data. The reference list was not checked.
The supplement was opened only to check pointers. Findings A17 and the
whole of groups B and C are not verified by me line by line.

## Applied (2026-12-10, thirteenth draft)

Applied after Todd's "Apply all". No result was changed. The paper is
still 36 pages; the main text grew from 25 559 to 26 118 words, because
most fixes add a clause. A comparison of every number in the sources
before and after shows one new number (the 800 of A17) and none removed.
The paper and the supplement build without undefined references and
`check_tex.py` reports no problem.

- **Group A:** all eighteen. A17 was checked against `results/CLASSIC.md`
  and is a real inconsistency: the damping number of the scaled valve is
  formed with its 4 um leads, so at room temperature it is 800, and the
  50 of the text is the value formed with the 1 um channel. The text now
  gives both and names the curves of Fig. 4(b), which are at 8 and 32.
  The conclusion it supports is unchanged, and stronger.
- **Group B:** all sixteen, with the small version of B1 and of B4.
  - **The read was wrong on one point of B1.** The gated "175 nm funnel"
    of Secs. III B and IV is not device D: it has the taper and neck of
    device D with straight leads of 6 um on each side and is 13.6 um
    long (`meshes/h_funnel.poly`), while device D is 6 um from contact
    to contact. The paper never said so, which is how the reader came to
    equate them. Sec. II A now has a paragraph that names every device,
    says which dimension each name refers to and gives both lengths.
  - B2: the expansion coefficients are now g_1 and g_2.
  - B3: "shape-only drive" everywhere, in the supplement as well.
  - B4: the labels G1 to G4 are introduced in Sec. II A; Table V stays in
    Sec. V C, because it holds results, and is no longer cited before
    Tables I to IV. Figures 10 to 12 were moved to their first citations
    and now fall on pages 21, 23 and 25 in place of 24 to 26.
- **Group C:** all but C4. The symbols h, S, Phi and T keep their two
  meanings each; changing them would touch equations, two tables and the
  legends of drawn figures, and each use is clear from its context. The
  unused symbol S_B is removed.
- **Hardest places:** the paragraph on the momentum equation is split in
  three and the plain-channel control in three. Sec. IV C has a signpost.
  The long paragraphs of Sec. V E were left as they are.
- **Not done:** the full relabelling of the devices, and moving Table V
  to Sec. II.

