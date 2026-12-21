# -*- coding: utf-8 -*-
"""One-off: build assets/rebar.css from the draft's revision.css, flow.css and weight.css,
scoped under .rb (native CSS nesting). Global rules (html, body, :root, header, nav) are dropped;
:root variables are re-declared on .rb.  Usage: python3 scope_css.py <draft assets dir>"""
import re, sys, pathlib
SRC = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(__file__).resolve().parents[2] / "assets/rebar.css"
GLOBAL = re.compile(r"^(html|body|:root|\*|\*:before|\*:after|\.skip|\.topbar|\.nav|\.brand|\.site-header)\b")

def blocks(t):
    out, i = [], 0
    while (j := t.find("{", i)) >= 0:
        d, k = 1, j + 1
        while d:
            d += {"{": 1, "}": -1}.get(t[k], 0); k += 1
        out.append((t[i:j].strip(), t[j + 1:k - 1])); i = k
    return out

def split_sel(pre):
    parts, depth, cur = [], 0, ""
    for ch in pre:
        depth += ch in "([" ; depth -= ch in ")]"
        if ch == "," and depth == 0: parts.append(cur.strip()); cur = ""
        else: cur += ch
    return parts + [cur.strip()]

def keep(pre):
    s = [x for x in split_sel(pre) if x and not GLOBAL.match(x)]
    return ", ".join(s)

top, vars_, nested = [], [], []
for f in ("revision.css", "flow.css", "weight.css"):
    for pre, body in blocks(re.sub(r"/\*.*?\*/", "", (SRC / f).read_text(), flags=re.S)):
        if pre.startswith(("@keyframes", "@font-face")): top.append(f"{pre}{{{body}}}")
        elif pre.startswith(("@media", "@supports")):
            inner = []
            for p, b in blocks(body):
                if p == ":root": vars_.append(f"{pre}{{.rb{{{b}}}}}")
                elif (k := keep(p)): inner.append(f"{k}{{{b}}}")
            if inner: nested.append(pre + "{" + "".join(inner) + "}")
        elif pre == ":root": vars_.append(f".rb{{{body}}}")
        elif (k := keep(pre)): nested.append(f"{k}{{{body}}}")
OUT.write_text("/* Rebar takeoff page, ported from the co-founder draft. Scoped to .rb: it cannot touch the shared header, footer or other pages. Built by _build/rebar/scope_css.py */\n"
               + "\n".join(top) + "\n" + "\n".join(vars_) + "\n.rb{\n" + "\n".join(nested) + "\n}\n")
print(OUT, len(nested), "rules")
