"""Plain ASCII text of the abstract of paper/main.tex, for the abstract field of the arXiv form (limit 1920
characters, ASCII only; info.arxiv.org/help/prep.html). Prints the text and its length.
usage: .venv/bin/python tools/arxiv_abstract.py [paper/main.tex]
"""
import re, sys

MACROS = {r"\AW": " A/W", r"\THz": " THz", r"\GHz": " GHz", r"\um": " um", r"\nm": " nm", r"\vF": "v_F", r"\EF": "E_F",
          r"\ \Omega": " ohm", r"\Omega": "ohm", r"\times": "x", r"\%": "%", r"\,": " ", r"\ ": " ", r"\mu": "u"}


def plain(path="paper/main.tex"):
    t = open(path).read()
    a = t[t.index(r"\begin{abstract}") + len(r"\begin{abstract}"):t.index(r"\end{abstract}")]
    for k in sorted(MACROS, key=len, reverse=True): a = a.replace(k, MACROS[k])
    a = a.replace("~", " ").replace("$", "")
    a = re.sub(r"\^\{([^}]*)\}", r"^\1", a)
    a = re.sub(r"_\{([^}]*)\}", r"_\1", a)
    a = a.replace("Hz^1/2", "Hz^(1/2)")
    a = " ".join(a.split())
    left = re.findall(r"\\[A-Za-z]+|[{}]|[^\x00-\x7f]", a)
    return a, left


if __name__ == "__main__":
    a, left = plain(*sys.argv[1:2])
    print(a); print()
    print(len(a), "characters,", len(a.split()), "words; limit 1920")
    if left: print("NOT PLAIN:", sorted(set(left)))
