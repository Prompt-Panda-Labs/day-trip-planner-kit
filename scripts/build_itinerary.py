#!/usr/bin/env python3
"""Turn a trip YAML file into ready-to-paste itineraries.

Outputs (written next to each other in --out):
  full.md          Itinerary with a cost beside every item, plus totals
  share.md         Short, time-first version for family/friends (no costs)
  whatsapp.txt     Plain-text version of share.md for chat apps
  notes-full.tsv   Tab-separated rows: paste into Apple Notes, select, Format > Table
  notes-share.tsv  Same, for the share version
  summary.json     Machine-readable totals

Usage:
  python3 scripts/build_itinerary.py trips/my-trip.yaml --out trips/output
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

import yaml


def money(x: float) -> str:
    return f"{x:,.0f}" if float(x).is_integer() else f"{x:,.2f}"


def rng(lo: float, hi: float) -> str:
    return money(lo) if lo == hi else f"{money(lo)}-{money(hi)}"


def parse_cost(cost, fx: dict) -> dict:
    """Normalise a stop's cost into {'kind', 'lo', 'hi', 'label'} in home currency."""
    if cost in (None, 0, "0"):
        return {"kind": "free", "lo": 0, "hi": 0, "label": "0"}
    if isinstance(cost, (int, float)):
        return {"kind": "est", "lo": cost, "hi": cost, "label": f"EST {money(cost)}"}
    if not isinstance(cost, dict):
        raise ValueError(f"Unrecognised cost: {cost!r}")
    if "note" in cost:
        return {"kind": "note", "lo": 0, "hi": 0, "label": cost["note"]}
    if "paid" in cost:
        v = float(cost["paid"])
        return {"kind": "paid", "lo": v, "hi": v, "label": f"PAID {money(v)}"}
    # Estimates, optionally in a foreign currency, e.g. est_MYR: [120, 165]
    for key, val in cost.items():
        if not key.startswith("est"):
            continue
        lo, hi = (val, val) if isinstance(val, (int, float)) else val
        cur = key.split("_", 1)[1].upper() if "_" in key else None
        if cur:
            rate = fx.get(cur)
            if not rate:
                raise ValueError(f"No fx rate for {cur}; add trip.fx.{cur}")
            lo, hi = lo / rate, hi / rate
            label = f"EST {rng(round(lo), round(hi))} ({cur} {rng(val[0], val[1]) if not isinstance(val, (int, float)) else money(val)})"
            lo, hi = round(lo), round(hi)
        else:
            label = f"EST {rng(lo, hi)}"
        return {"kind": "est", "lo": float(lo), "hi": float(hi), "label": label}
    raise ValueError(f"Unrecognised cost: {cost!r}")


def build(trip_file: pathlib.Path) -> dict:
    data = yaml.safe_load(trip_file.read_text())
    trip = data["trip"]
    fx = {k.upper(): float(v) for k, v in (trip.get("fx") or {}).items()}
    cur = trip.get("currency", "SGD")
    people = int(trip.get("travellers", 1))

    rows, paid, est_lo, est_hi, excluded = [], 0.0, 0.0, 0.0, []
    for s in data["stops"]:
        c = parse_cost(s.get("cost"), fx)
        rows.append({**s, "_cost": c})
        if c["kind"] == "paid":
            paid += c["lo"]
        elif c["kind"] == "est":
            est_lo += c["lo"]
            est_hi += c["hi"]
        elif c["kind"] == "note":
            excluded.append(f"{s['item']}: {c['label']}")

    total_lo, total_hi = paid + est_lo, paid + est_hi
    return {
        "trip": trip,
        "currency": cur,
        "people": people,
        "rows": rows,
        "paid": paid,
        "est": (est_lo, est_hi),
        "total": (total_lo, total_hi),
        "per_person": (total_lo / people, total_hi / people),
        "excluded": excluded,
    }


def render(r: dict) -> dict[str, str]:
    t, cur = r["trip"], r["currency"]
    title = f"{t['title']} - {t['date']}"
    fx_note = ", ".join(f"{v:g} {k} = 1 {cur}" for k, v in (t.get("fx") or {}).items())

    # Full, costed version
    full = [f"# {title}", "", f"{r['people']} travellers. PAID = already paid. EST = planning estimate"
            + (f" ({fx_note})." if fx_note else "."), "",
            f"| Time | Item | Cost ({cur}) |", "|---|---|---|"]
    tsv_full = [f"Time\tItem\tCost ({cur})"]
    for row in r["rows"]:
        full.append(f"| {row.get('time', '')} | {row['item']} | {row['_cost']['label']} |")
        tsv_full.append(f"{row.get('time', '')}\t{row['item']}\t{row['_cost']['label']}")
    tot = (f"Paid {money(r['paid'])} + estimated {rng(*map(round, r['est']))} = "
           f"about {cur} {rng(*map(round, r['total']))} "
           f"({rng(*map(round, r['per_person']))} per person)")
    full += [f"| | **Total** | **{rng(*map(round, r['total']))}** |", "", f"**{tot}**"]
    tsv_full.append(f"\tTOTAL\t{rng(*map(round, r['total']))} ({rng(*map(round, r['per_person']))} pp)")
    if r["excluded"]:
        full += ["", "Not included: " + "; ".join(r["excluded"])]

    # Share version: time first, short labels, no costs, hidden rows dropped
    share_rows = [row for row in r["rows"] if row.get("share", True) is not False]
    label = lambda row: row["share"] if isinstance(row.get("share"), str) else row["item"]
    share_title = t.get("share_title", title)
    share = [f"# {share_title}", ""]
    if t.get("share_note"):
        share += [t["share_note"], ""]
    share += ["| Time | What |", "|---|---|"] + [f"| {row.get('time', '')} | {label(row)} |" for row in share_rows]
    tsv_share = ["Time\tWhat"] + [f"{row.get('time', '')}\t{label(row)}" for row in share_rows]
    wa = [share_title + (f" ({t['share_note']})" if t.get("share_note") else "")]
    wa += [f"{row.get('time', '')} {label(row)}".strip() for row in share_rows]

    summary = {k: r[k] for k in ("currency", "people", "paid", "excluded")}
    summary.update({k: [round(v, 2) for v in r[k]] for k in ("est", "total", "per_person")})
    return {
        "full.md": "\n".join(full) + "\n",
        "share.md": "\n".join(share) + "\n",
        "whatsapp.txt": "\n".join(wa) + "\n",
        "notes-full.tsv": "\n".join(tsv_full) + "\n",
        "notes-share.tsv": "\n".join(tsv_share) + "\n",
        "summary.json": json.dumps(summary, indent=2) + "\n",
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("trip", type=pathlib.Path)
    ap.add_argument("--out", type=pathlib.Path, default=pathlib.Path("trips/output"))
    a = ap.parse_args()
    files = render(build(a.trip))
    a.out.mkdir(parents=True, exist_ok=True)
    for name, text in files.items():
        (a.out / name).write_text(text)
    print(files["full.md"])
    print(f"Wrote {len(files)} files to {a.out}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
