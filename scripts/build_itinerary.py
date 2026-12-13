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


def parse_cost(cost, fx: dict, people: int = 1, home: str = "SGD") -> dict:
    """Normalise a stop's cost into {'kind', 'lo', 'hi', 'label'}.

    lo/hi are GROUP totals in the home currency. Add `pp: true` to a cost to enter it
    per person; it is multiplied by the number of travellers for the totals.
    """
    sym = {"SGD": "S$", "MYR": "RM"}
    if cost in (None, 0, "0"):
        return {"kind": "free", "lo": 0, "hi": 0, "label": "Free"}
    if isinstance(cost, (int, float)):
        cost = {"est": cost}
    if not isinstance(cost, dict):
        raise ValueError(f"Unrecognised cost: {cost!r}")
    pp = bool(cost.get("pp"))
    mult = people if pp else 1
    suffix = " pp" if pp else ""
    if "note" in cost:
        return {"kind": "note", "lo": 0, "hi": 0, "label": cost["note"]}
    if "paid" in cost:
        v = float(cost["paid"])
        return {"kind": "paid", "lo": v * mult, "hi": v * mult,
                "label": f"PAID {sym.get(home, home + ' ')}{money(v)}{suffix}"}
    for key, val in cost.items():
        if not key.startswith("est"):
            continue
        lo, hi = (val, val) if isinstance(val, (int, float)) else val
        cur = key.split("_", 1)[1].upper() if "_" in key else None
        if cur and cur != home:
            rate = fx.get(cur)
            if not rate:
                raise ValueError(f"No fx rate for {cur}; add trip.fx.{cur}")
            hlo, hhi = round(lo / rate), round(hi / rate)
            label = (f"EST {sym.get(cur, cur + ' ')}{rng(lo, hi)} "
                     f"({sym.get(home, home + ' ')}{rng(max(hlo, 1) if lo else 0, max(hhi, 1))}){suffix}")
        else:
            hlo, hhi = lo, hi
            label = f"EST {sym.get(home, home + ' ')}{rng(lo, hi)}{suffix}"
        return {"kind": "est", "lo": float(hlo) * mult, "hi": float(hhi) * mult, "label": label}
    raise ValueError(f"Unrecognised cost: {cost!r}")


def build(trip_file: pathlib.Path) -> dict:
    data = yaml.safe_load(trip_file.read_text())
    trip = data["trip"]
    fx = {k.upper(): float(v) for k, v in (trip.get("fx") or {}).items()}
    cur = trip.get("currency", "SGD")
    people = int(trip.get("travellers", 1))

    rows, paid, est_lo, est_hi, excluded = [], 0.0, 0.0, 0.0, []
    for s in data["stops"]:
        s.setdefault("item", s.get("activity", ""))
        c = parse_cost(s.get("cost"), fx, people, cur)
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


def r_rows(r: dict) -> list:
    return r["rows"]


def links_of(row: dict) -> list[tuple[str, str]]:
    """links: may be a list of {label: url} dicts, [label, url] pairs, or bare urls."""
    out = []
    for l in row.get("links") or []:
        if isinstance(l, dict):
            out += list(l.items())
        elif isinstance(l, (list, tuple)):
            out.append((l[0], l[1]))
        else:
            out.append(("Link", l))
    return out


def render(r: dict) -> dict[str, str]:
    t, cur = r["trip"], r["currency"]
    title = f"{t['title']} - {t['date']}"
    fx_note = ", ".join(f"{v:g} {k} = 1 {cur}" for k, v in (t.get("fx") or {}).items())

    # Full, costed version
    rich = any(r.get("desc") or r.get("links") for r in r_rows(r))
    basis = t.get("cost_basis", "group total unless marked pp (per person)")
    full = [f"# {title}", "", f"{r['people']} travellers. PAID = already paid. EST = planning estimate"
            + (f" ({fx_note})" if fx_note else "") + f". Prices: {basis}.", ""]
    if rich:
        full += [f"| Time | Activity | Description | Est. price ({cur}) | Links |", "|---|---|---|---|---|"]
        tsv_full = [f"Time\tActivity\tDescription\tEst. price ({cur})\tLinks"]
    else:
        full += [f"| Time | Item | Cost ({cur}) |", "|---|---|---|"]
        tsv_full = [f"Time\tItem\tCost ({cur})"]
    for row in r["rows"]:
        cost = row["_cost"]["label"]
        if rich:
            links = links_of(row)
            md_links = " · ".join(f"[{lab}]({url})" for lab, url in links)
            raw_links = " ".join(url for _, url in links)
            full.append(f"| {row.get('time', '')} | {row['item']} | {row.get('desc', '')} | {cost} | {md_links} |")
            tsv_full.append(f"{row.get('time', '')}\t{row['item']}\t{row.get('desc', '')}\t{cost}\t{raw_links}")
        else:
            full.append(f"| {row.get('time', '')} | {row['item']} | {cost} |")
            tsv_full.append(f"{row.get('time', '')}\t{row['item']}\t{cost}")
    tot = ((f"Paid {money(r['paid'])} + estimated {rng(*map(round, r['est']))} = " if r["paid"] else "Estimated total: ")
           + f"about {cur} {rng(*map(round, r['total']))} for the group "
           f"({rng(*map(round, r['per_person']))} per person)")
    if rich:
        full.append(f"| | **Total** | | **{rng(*map(round, r['total']))}** ({rng(*map(round, r['per_person']))} pp) | |")
        tsv_full.append(f"\tTOTAL\t\t{rng(*map(round, r['total']))} ({rng(*map(round, r['per_person']))} pp)\t")
    else:
        full.append(f"| | **Total** | **{rng(*map(round, r['total']))}** |")
        tsv_full.append(f"\tTOTAL\t{rng(*map(round, r['total']))} ({rng(*map(round, r['per_person']))} pp)")
    full += ["", f"**{tot}**"]
    if r["excluded"]:
        full += ["", "Not included: " + "; ".join(r["excluded"])]
    if t.get("notes"):
        full += ["", "Notes:"] + [f"- {n}" for n in t["notes"]]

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
