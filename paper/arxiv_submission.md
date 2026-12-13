# arXiv submission (prepared 2026-12-10, author block added 2026-12-11)

The package is built by `tools/arxiv_package.py` and is not kept in git
(`paper/build/` is ignored). Rebuild it after any change to the paper:

    .venv/bin/python tools/arxiv_package.py

It writes `paper/build/arxiv/` and `paper/build/arxiv_submission.tar.gz`.
Upload the archive at the "Add Files" step.

## What is in the package

- `main.tex` and the eight section files, with full-line comments
  removed, because arXiv makes the source public.
- The 13 figure files that the paper includes, as PDF.
- `main.bbl` and the three `.bib` files, the latter also with their
  comment lines removed.
- `anc/supplement.pdf`: the Supplemental Material (12 pages) as an
  ancillary file.

0.87 MB as an archive.

## Checks made

- A clean copy of the package compiles to 36 pages, the same as the
  paper, with no undefined reference, and regenerates the bibliography
  byte for byte.
- The TeX sources are ASCII. No PDF contains JavaScript.
- The abstract is 1914 characters as plain ASCII text
  (`tools/arxiv_abstract.py`); the limit is 1920.

## Not checked

- **The compile was made with tectonic, not with arXiv's pdfLaTeX.** The
  class and packages are standard (revtex4-2, graphicx, amsmath, bm,
  array, hyperref), but look at the PDF that arXiv produces before you
  confirm the submission: page count 36, 13 figures, 8 tables, 91
  references cited.
- arXiv prints its own compile date in place of the date on our PDF.

## Fields of the form

**Title**

    Shape versus circuit: graphene geometric diodes and Tesla valves as terahertz rectifiers

**Authors**

    Todd Chapman

**Abstract** (plain ASCII, one paragraph)

    Geometric diodes, asymmetric channels meant to rectify by their shape, and
    electronic Tesla valves have been proposed as junction-free rectifiers for
    graphene terahertz rectennas. We compute the rectification of one set of
    funnels and Tesla valves in the ballistic, viscous and plasmonic transport
    limits and separate what the shape contributes from what the circuit
    contributes. The Tesla valve does not rectify usefully in any case computed;
    as a ballistic device it was computed at dc only. In the gated electron
    fluid the funnel rectifies mainly through its terminations: on a 75 ohm
    antenna with the Dyakonov-Shur termination it responds at 0.05 to 0.07 A/W
    with room-temperature parameters and at 0.14 to 0.26 A/W with those of 100
    K, at the edge of the fluid regime, where it exceeds 0.18 A/W only if the
    viscosity falls with frequency. At room temperature its shape gives 2 to 4%
    of that response in a device seven plasmon decay lengths long and 4 to 54%
    in one about a single decay length long. At the largest drift speed to which
    we trust the model it converts 10^-5 to 1.2x10^-4 of the available power in
    the time domain. The ballistic funnel rectifies by its shape. In a uniform
    imposed field its response depends on fL/v_F alone and is halved near 0.4,
    which would limit the 6 um funnel with the best documented dc asymmetry to
    tens of gigahertz; its terahertz response with a computed field remains
    open. For a 0.55 um funnel, with the field computed in a particle simulation
    without collisions between electrons, we find 0.12 A per absorbed watt at 1
    THz, five to seven times less than with imposed fields, and only with edges
    specular enough, contacts that absorb electrons arriving obliquely and a
    distant gate. A matched array of such funnels would be a square-law detector
    with a Johnson-limited noise-equivalent power of order 100 pW/Hz^(1/2) at
    room temperature; it is not an energy harvester.

**Comments**

    36 pages, 13 figures, 8 tables. Supplemental Material (12 pages) as an ancillary file

**Categories** (a suggestion): primary `cond-mat.mes-hall`, cross-list
`physics.app-ph`.

**Licence:** the author's choice.

## For the author, before submitting

1. Check whether your arXiv account needs an endorsement for
   `cond-mat.mes-hall`.
2. Read arXiv's current policy on the use of AI tools against the
   statement in the acknowledgments.
3. Read the whole paper once.

Done on 2026-12-11: the author block (independent researcher, Palo Alto,
with a contact address), the merge to `main`, and the check that the
repository named in the acknowledgments is public.

Done on 2026-12-12: the repository carries the MIT licence (`LICENSE` at
its root). That licence is separate from the one chosen for the paper on
arXiv's form.
