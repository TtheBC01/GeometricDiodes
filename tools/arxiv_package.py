"""Build the arXiv submission package of the paper (info.arxiv.org/help/submit_tex.html, ancillary_files.html).

  paper/build/arxiv/                    the package as a directory
  paper/build/arxiv_submission.tar.gz   the same, for the "Add Files" step

Contents: main.tex and the section files it inputs, and the .bib files, all with full-line comments removed
(arXiv makes the source public); only the figure files that are included; main.bbl; the supplement as the
ancillary file anc/supplement.pdf. The package is then compiled in a scratch copy with tectonic and the page
count compared with paper/main.pdf.

usage: .venv/bin/python tools/arxiv_package.py          (run from the repository root; needs tectonic)
"""
import os, re, shutil, subprocess, sys, tarfile, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER = os.path.join(ROOT, "paper")
OUT = os.path.join(PAPER, "build", "arxiv")
TAR = os.path.join(PAPER, "build", "arxiv_submission.tar.gz")


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if r.returncode: sys.exit(f"FAILED: {' '.join(cmd)}\n{r.stdout[-2000:]}\n{r.stderr[-2000:]}")


def strip_comments(text):
    """Remove lines that are only a comment. A comment at the end of a line of text is kept."""
    return "".join(l for l in text.splitlines(keepends=True) if not l.lstrip().startswith("%"))


def pages(log):
    m = re.search(r"Output written on \S+ \((\d+) pages", open(log, errors="replace").read())
    return int(m.group(1)) if m else None


def main():
    # 1. fresh builds of the paper and the supplement in paper/build
    run(["tectonic", "--keep-intermediates", "--keep-logs", "-o", "build", "main.tex"], PAPER)
    run(["tectonic", "--keep-logs", "-o", "build", "supplement.tex"], PAPER)
    n_ref = pages(os.path.join(PAPER, "build", "main.log"))

    # 2. the package
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(os.path.join(OUT, "sections")); os.makedirs(os.path.join(OUT, "figs")); os.makedirs(os.path.join(OUT, "anc"))
    main_tex = open(os.path.join(PAPER, "main.tex")).read()
    tex = {"main.tex": main_tex}
    for name in re.findall(r"\\input\{(sections/[^}]+)\}", strip_comments(main_tex)):
        tex[name + ".tex"] = open(os.path.join(PAPER, name + ".tex")).read()
    figs = set()
    for name, text in tex.items():
        text = strip_comments(text)
        open(os.path.join(OUT, name), "w").write(text)
        figs |= set(re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{\\figpath/([^}]+)\}", text))
    for f in sorted(figs): shutil.copy(os.path.join(PAPER, "figs", f), os.path.join(OUT, "figs", f))
    bibs = re.search(r"\\bibliography\{([^}]+)\}", strip_comments(main_tex)).group(1).split(",")
    bib = {}
    for b in bibs:                      # working notes between the records are comments too; blank runs closed up
        name = b.strip() + ".bib"
        bib[name] = re.sub(r"\n{3,}", "\n\n", strip_comments(open(os.path.join(PAPER, name)).read())).lstrip("\n")
        open(os.path.join(OUT, name), "w").write(bib[name])
    shutil.copy(os.path.join(PAPER, "build", "main.bbl"), OUT)
    shutil.copy(os.path.join(PAPER, "build", "supplement.pdf"), os.path.join(OUT, "anc", "supplement.pdf"))

    # 3. checks on the contents
    problems = []
    for dp, _, fs in os.walk(OUT):
        for f in fs:
            p = os.path.join(dp, f); data = open(p, "rb").read()
            if f.endswith((".tex", ".bib", ".bbl")):
                bad = sorted(set(re.findall(rb"[^\x00-\x7f]", data)))
                if bad and f.endswith(".tex"): problems.append(f"{os.path.relpath(p, OUT)}: non-ASCII bytes {bad[:5]}")
            if f.endswith(".pdf") and (b"/JavaScript" in data or b"/JS " in data): problems.append(f"{os.path.relpath(p, OUT)}: contains JavaScript")
    left = [l for n in list(tex) + list(bib) for l in open(os.path.join(OUT, n)).read().splitlines() if l.lstrip().startswith("%")]
    for name, text in bib.items():      # the same records as in the source file
        keys = lambda t: re.findall(r"^@\w+\{([^,\s]+),", t, re.M)
        if keys(text) != keys(open(os.path.join(PAPER, name)).read()): problems.append(f"{name}: records differ from the source")
    if left: problems.append(f"{len(left)} comment lines left")

    # 4. compile a scratch copy of the package, as arXiv would from its root
    with tempfile.TemporaryDirectory() as tmp:
        work = os.path.join(tmp, "pkg"); shutil.copytree(OUT, work)
        run(["tectonic", "--keep-logs", "--keep-intermediates", "main.tex"], work)
        log = open(os.path.join(work, "main.log"), errors="replace").read()
        n_pkg = pages(os.path.join(work, "main.log"))
        if re.search(r"undefined", log, re.I): problems.append("undefined references or citations in the package build")
        same_bbl = open(os.path.join(work, "main.bbl")).read() == open(os.path.join(OUT, "main.bbl")).read()
    if n_pkg != n_ref: problems.append(f"package builds to {n_pkg} pages, the paper to {n_ref}")

    # 5. the archive
    with tarfile.open(TAR, "w:gz") as t:
        for dp, _, fs in sorted(os.walk(OUT)):
            for f in sorted(fs):
                p = os.path.join(dp, f); t.add(p, arcname=os.path.relpath(p, OUT))

    total = 0
    print("package:", os.path.relpath(OUT, ROOT))
    for dp, _, fs in sorted(os.walk(OUT)):
        for f in sorted(fs):
            p = os.path.join(dp, f); s = os.path.getsize(p); total += s
            print(f"  {os.path.relpath(p, OUT):44s} {s / 1024:8.1f} kB")
    print(f"  {len(figs)} figure files, {len(tex)} TeX files; {total / 1e6:.2f} MB unpacked, archive {os.path.getsize(TAR) / 1e6:.2f} MB")
    print(f"test build of the package: {n_pkg} pages (paper/build: {n_ref}); bibliography regenerated identically: {same_bbl}")
    print("problems:", len(problems))
    for p in problems: print("  -", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
