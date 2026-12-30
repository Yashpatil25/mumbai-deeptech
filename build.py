"""Builds docs/index.html from data.py. Every count quoted in the text is checked here first."""
from collections import Counter
from html import escape as e
from data import AREAS, ROWS

stage = Counter(r[6] for r in ROWS)
place = Counter(r[2] for r in ROWS)
# Claims made in template.html
assert len(ROWS) == 20 == len({r[1] for r in ROWS}) and [r[0] for r in ROWS] == [a for a in AREAS for _ in range(4)]
assert place["Pune"] == 9 and place["Mumbai"] + place["Navi Mumbai"] + place["Thane"] == 11 and sum(place.values()) == 20
assert sum(r[3] for r in ROWS) == 6 and all(r[2] == "Mumbai" for r in ROWS if r[3])
assert stage == {"Lab": 3, "Pilot": 8, "Selling": 9}
assert [r[1] for r in ROWS if "not a company" in r[8]] == ["CSIR-National Chemical Laboratory", "PQuest Lab, IIT Bombay"]

def tr(r):
    _, name, where, campus, ask, makes, st, detail, why, sources = r
    links = "".join(f'<small><a href="{e(u)}">{e(t)}</a></small>' for t, u, _ in sources)
    return (f'<tr><th scope="row">{e(name)}<small>{"IIT Bombay campus" if campus else e(where)}</small><small>Ask for {e(ask)}</small></th>'
            f'<td>{e(makes)}</td><td><b class="{st.lower()}">{st}</b><small>{e(detail)}</small></td><td>{e(why)}{links}</td></tr>')

body = "\n".join(f'<tbody><tr class="area"><th colspan="4" scope="rowgroup" id="{a.lower()}">{a}</th></tr>' + "\n".join(tr(r) for r in ROWS if r[0] == a) + "</tbody>" for a in AREAS)
page = open("template.html", encoding="utf-8").read()
assert page.count("{{ROWS}}") == 1
open("docs/index.html", "w", encoding="utf-8", newline="\n").write(page.replace("{{ROWS}}", body))
print("ok", dict(stage), dict(place))
