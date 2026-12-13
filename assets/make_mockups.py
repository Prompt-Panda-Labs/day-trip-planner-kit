#!/usr/bin/env python3
"""Render the mock-up screenshots in assets/screenshots/ from examples/output/.

Every image is built from the FICTIONAL sample trip, never from a real app window.
Needs: pip install playwright && playwright install chromium (or a local Chrome).

  python3 scripts/build_itinerary.py examples/sample-trip.yaml --out examples/output
  python3 assets/make_mockups.py
"""
from __future__ import annotations

import html
import os
import pathlib
import subprocess

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "screenshots"
EX = ROOT / "examples" / "output"

NOTES_CSS = """
body{margin:0;background:#1e1e1e;font:13px -apple-system,'Helvetica Neue',Arial,sans-serif;color:#e8e8e8}
.win{width:760px;border-radius:10px;overflow:hidden;background:#1e1e1e;border:1px solid #3a3a3a}
.bar{height:38px;background:#2b2b2b;display:flex;align-items:center;padding:0 12px;gap:7px}
.dot{width:12px;height:12px;border-radius:50%}.r{background:#ff5f57}.y{background:#febc2e}.g{background:#28c840}
.app{margin-left:14px;color:#aaa;font-size:12px}
.note{padding:16px 26px 24px}.stamp{text-align:center;color:#8a8a8a;font-size:11px;margin-bottom:12px}
h1{font-size:20px;margin:0 0 4px}.sub{font-weight:600;margin:0 0 14px;color:#ddd}
table{border-collapse:collapse;width:100%}td{border:1px solid #4a4a4a;padding:6px 8px;vertical-align:top}
tr:first-child td{font-weight:600;background:#262626}tr.total td{font-weight:700;background:#262626}
.paid{color:#7fd48a}.est{color:#f2c46d}.mock{color:#777;font-size:10px;text-align:right;padding:4px 10px}
"""

WA_CSS = """
body{margin:0;background:#0b141a;font:14px -apple-system,'Helvetica Neue',Arial,sans-serif;color:#e9edef}
.win{width:520px;border-radius:10px;overflow:hidden;border:1px solid #2a3942}
.head{background:#202c33;padding:10px 14px;display:flex;gap:10px;align-items:center}
.av{width:34px;height:34px;border-radius:50%;background:#3b4a54;display:flex;align-items:center;justify-content:center;font-size:16px}
.name{font-weight:600}.mem{color:#8696a0;font-size:12px}
.body{background:#0b141a;padding:18px 16px 22px;min-height:120px}
.check{background:#182229;color:#8696a0;font-size:12px;padding:6px 10px;border-radius:6px;margin:0 auto 14px;width:fit-content}
.bub{background:#005c4b;margin-left:auto;max-width:400px;padding:8px 10px 6px;border-radius:8px;white-space:pre-wrap;line-height:1.45}
.time{text-align:right;color:#a6d1c7;font-size:11px;margin-top:4px}
.mock{color:#55636b;font-size:10px;text-align:right;padding:4px 10px;background:#0b141a}
"""

TERM_CSS = """
body{margin:0;background:#111}
.win{width:860px;border-radius:10px;overflow:hidden;border:1px solid #333;background:#16181d}
.bar{height:30px;background:#2a2d34;display:flex;align-items:center;padding:0 12px;gap:7px;color:#999;font:12px sans-serif}
.dot{width:11px;height:11px;border-radius:50%}.r{background:#ff5f57}.y{background:#febc2e}.g{background:#28c840}
pre{margin:0;padding:14px 16px;color:#d6dde6;font:12px/1.5 'DejaVu Sans Mono',Menlo,monospace;white-space:pre-wrap}
.p{color:#7fd48a}.e{color:#ff7b72}.c{color:#79c0ff}
"""


def cost_class(label: str) -> str:
    return "paid" if label.startswith("PAID") else "est" if label.startswith("EST") else ""


def notes_page(tsv: str, title: str, sub: str) -> str:
    rows = [r.split("\t") for r in tsv.strip().splitlines()]
    body = []
    for i, r in enumerate(rows):
        cls = "total" if "TOTAL" in r else ""
        cells = "".join(
            f'<td class="{cost_class(c) if j == len(r) - 1 and i else ""}">{html.escape(c)}</td>'
            for j, c in enumerate(r))
        body.append(f'<tr class="{cls}">{cells}</tr>')
    return f"""<html><head><style>{NOTES_CSS}</style></head><body><div class="win">
<div class="bar"><span class="dot r"></span><span class="dot y"></span><span class="dot g"></span><span class="app">Notes</span></div>
<div class="note"><div class="stamp">Mock-up, fictional data</div><h1>{html.escape(title)}</h1>
<p class="sub">{html.escape(sub)}</p><table>{''.join(body)}</table></div></div></body></html>"""


def wa_page(text: str) -> str:
    return f"""<html><head><style>{WA_CSS}</style></head><body><div class="win">
<div class="head"><div class="av">👪</div><div><div class="name">Family</div><div class="mem">Mum, Dad, You</div></div></div>
<div class="body"><div class="check">Claude checked: chat header = "Family" ✓</div>
<div class="bub">{html.escape(text.strip())}<div class="time">9:02 PM ✓✓</div></div></div>
<div class="mock">Mock-up, fictional data</div></div></body></html>"""


def term_page(title: str, lines: str) -> str:
    return f"""<html><head><style>{TERM_CSS}</style></head><body><div class="win">
<div class="bar"><span class="dot r"></span><span class="dot y"></span><span class="dot g"></span>&nbsp;&nbsp;{html.escape(title)}</div>
<pre>{lines}</pre></div></body></html>"""


INTAKE_CSS = """
body{margin:0;background:#f5f4ef;font:14px -apple-system,'Helvetica Neue',Arial,sans-serif;color:#222}
.win{width:640px;background:#fff;border:1px solid #ddd;border-radius:14px;overflow:hidden}
.top{padding:14px 18px;border-bottom:1px solid #eee;font-weight:600}
.msg{padding:14px 18px;line-height:1.5;color:#333}
.q{margin:0 18px 14px;border:1px solid #e6e3da;border-radius:10px;padding:12px 14px}
.qh{font-weight:600;margin-bottom:8px}.chip{display:inline-block;border:1px solid #cfcabb;border-radius:16px;padding:5px 11px;margin:3px 4px 3px 0;font-size:13px}
.chip.on{background:#d97757;border-color:#d97757;color:#fff}.tag{font-size:11px;color:#8a8577;margin-bottom:6px;text-transform:uppercase;letter-spacing:.04em}
.mock{color:#999;font-size:10px;text-align:right;padding:6px 12px}
"""

TABLE_CSS = """
body{margin:0;background:#1e1e1e;font:12px -apple-system,'Helvetica Neue',Arial,sans-serif;color:#e8e8e8}
.win{width:1180px;border-radius:10px;overflow:hidden;background:#1e1e1e;border:1px solid #3a3a3a}
.bar{height:34px;background:#2b2b2b;display:flex;align-items:center;padding:0 12px;gap:7px;color:#aaa}
.dot{width:12px;height:12px;border-radius:50%}.r{background:#ff5f57}.y{background:#febc2e}.g{background:#28c840}
.note{padding:14px 22px 20px}h1{font-size:18px;margin:0 0 4px}.sub{margin:0 0 12px;color:#ccc}
table{border-collapse:collapse;width:100%}td{border:1px solid #4a4a4a;padding:5px 7px;vertical-align:top}
tr:first-child td{font-weight:600;background:#262626}tr.total td{font-weight:700;background:#262626}
.paid{color:#7fd48a}.est{color:#f2c46d}.lnk{color:#6cb6ff;text-decoration:underline}
"""


def intake_page() -> str:
    def chips(opts, on=()):
        return "".join(f'<span class="chip{" on" if o in on else ""}">{html.escape(o)}</span>' for o in opts)
    qs = [
        ("1 · Dates", "Start and end date? Day trip or staying over?",
         ["Day trip (morning to night)", "1 night", "2 nights"], ["Day trip (morning to night)"]),
        ("2 · Main reason (pick any)", "Why are you heading across the Causeway?",
         ["Groceries", "Mall shopping / outlets", "Food & cafes", "An appointment", "Attractions", "Just a relaxing day"],
         ["Groceries", "Food & cafes"]),
        ("3 · Who's going", "Who's coming along? Any young kids or elderly?",
         ["Solo", "Couple", "Friends", "Family with kids", "Family with elderly"], ["Family with kids", "Family with elderly"]),
        ("4 · Pace", "What kind of day do you want?",
         ["Chill & relaxed", "Balanced", "Fast-paced, high adrenaline"], ["Chill & relaxed"]),
    ]
    body = "".join(f'<div class="q"><div class="tag">{html.escape(t)}</div><div class="qh">{html.escape(q)}</div>{chips(o, on)}</div>'
                   for t, q, o, on in qs)
    return f"""<html><head><style>{INTAKE_CSS}</style></head><body><div class="win">
<div class="top">Claude · JB trip planner</div>
<div class="msg">Happy to plan your JB trip. A few quick questions first so I don't assume anything. Round 1 of 3:</div>
{body}<div class="mock">Mock-up, fictional answers</div></div></body></html>"""


def table_page(tsv: str, title: str, sub: str) -> str:
    rows = [r.split("\t") for r in tsv.strip().splitlines()]
    out = []
    for i, r in enumerate(rows):
        cls = "total" if "TOTAL" in r else ""
        cells = []
        for j, c in enumerate(r):
            if i and j == 3:
                cells.append(f'<td class="{cost_class(c)}">{html.escape(c)}</td>')
            elif i and j == 4 and c:
                n = len(c.split())
                cells.append(f'<td><span class="lnk">{"Map" if "google.com/maps" in c else "Link"}</span>'
                             + (f' +{n - 1}' if n > 1 else '') + '</td>')
            else:
                cells.append(f"<td>{html.escape(c)}</td>")
        out.append(f'<tr class="{cls}">{"".join(cells)}</tr>')
    return f"""<html><head><style>{TABLE_CSS}</style></head><body><div class="win">
<div class="bar"><span class="dot r"></span><span class="dot y"></span><span class="dot g"></span>&nbsp;&nbsp;Notes · mock-up, sample data</div>
<div class="note"><h1>{html.escape(title)}</h1><p class="sub">{html.escape(sub)}</p><table>{''.join(out)}</table></div></div></body></html>"""


def shoot(page, markup: str, name: str) -> None:
    page.set_content(markup)
    page.locator(".win").screenshot(path=str(OUT / name))
    print("wrote", OUT / name)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    builder = subprocess.run(
        ["python3", "scripts/build_itinerary.py", "examples/sample-trip.yaml", "--out", "examples/output"],
        cwd=ROOT, capture_output=True, text=True).stdout
    term_builder = ('<span class="p">$</span> python3 scripts/build_itinerary.py examples/sample-trip.yaml '
                    '--out examples/output\n' + html.escape(builder))
    term_privacy = (
        '<span class="p">$</span> python3 scripts/privacy_check.py --history\n'
        'Checked 41 files against 12 private terms and full git history.\n\n'
        '<span class="e">FOUND POSSIBLE PERSONAL DETAILS:</span>\n'
        "  - docs/notes.md: private term 'Maple Grove Estate'\n"
        "  - examples/my-trip.yaml: phone-like number '+00 " "1234 5678'\n\n"
        '<span class="c"># remove them, then run again</span>\n'
        '<span class="p">$</span> python3 scripts/privacy_check.py --history\n'
        'Checked 40 files against 12 private terms and full git history.\n'
        '<span class="p">No personal details found.</span>')

    launch = {"executable_path": os.environ.get("CHROME", "/usr/bin/google-chrome")} \
        if pathlib.Path(os.environ.get("CHROME", "/usr/bin/google-chrome")).exists() else {}
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--no-sandbox"], **launch)
        page = b.new_page(device_scale_factor=2, viewport={"width": 900, "height": 900})
        shoot(page, notes_page((EX / "notes-full.tsv").read_text(), "Day trip to Harbour City - Sat 16 Jan 2027",
                               "3 travellers. PAID = already paid. EST = planning estimate (3.2 MYR = 1 SGD)."),
              "notes-full.png")
        shoot(page, notes_page((EX / "notes-share.tsv").read_text(), "Harbour City trip, Sat 16 Jan",
                               "Bring passports! Times are approximate."), "notes-share.png")
        shoot(page, wa_page((EX / "whatsapp.txt").read_text()), "whatsapp.png")
        shoot(page, term_page("Terminal: build_itinerary.py", term_builder), "builder-terminal.png")
        shoot(page, term_page("Terminal: privacy_check.py", term_privacy), "privacy-check.png")
        shoot(page, intake_page(), "jb-intake.png")
        jb = ROOT / "examples" / "jb" / "output" / "friends-fast-bus"
        shoot(page, table_page((jb / "notes-full.tsv").read_text(),
                               "JB with friends: city, KSL, Skudai, Mount Austin - Sat 23 Jan 2027",
                               "4 travellers. EST = planning estimate (RM3.2 = S$1). Group total unless marked pp."),
              "jb-itinerary.png")
        b.close()


if __name__ == "__main__":
    main()
