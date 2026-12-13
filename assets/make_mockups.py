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
        b.close()


if __name__ == "__main__":
    main()
