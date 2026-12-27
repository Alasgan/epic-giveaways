#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Сборка истории раздач Epic из списка PC Gamer (кэш) + наш epic_free_history.json (ссылки).

Результат: history.json — [{"d": "YYYY-MM-DD", "t": "название", "u": "ссылка"|"", "y": год}]
"""
import json
import os
import re

SRC_MD = "/data/.hermes/cache/web/www.pcgamer.com-7485680ca1.md"
OWN_JSON = "/data/.hermes/cron/output/epic_free_history.json"
OUT = "/data/.hermes/work/epic-history/history.json"

MONTHS = {m: i for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july", "august",
     "september", "october", "november", "december"], 1)}
MONTHS.update({"jan": 1, "feb": 2, "mar": 3, "apr": 4, "jun": 6, "jul": 7, "aug": 8,
               "sep": 9, "sept": 9, "oct": 10, "nov": 11, "dec": 12})


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def _mon(name):
    s = (name or "").lower().strip(".")
    if not s:
        return None
    if s in MONTHS:
        return MONTHS[s]
    if s[:3] in MONTHS:
        return MONTHS[s[:3]]
    # опечатки pcgamer: "Oc", "Ma", "Aug"…
    cands = sorted({v for k, v in MONTHS.items() if k.startswith(s)})
    if len(cands) == 1:
        return cands[0]
    full = [i for i, m in enumerate(
        ["january", "february", "march", "april", "may", "june", "july", "august",
         "september", "october", "november", "december"], 1) if m.startswith(s)]
    return full[0] if full else None


def _iso(y, m, d):
    return "%d-%02d-%02d" % (y, m, d)


def parse_date(txt, year):
    """'December 10 - December 17' / 'December 31' / 'Jan 23 - 30' / 'August 1 - August 8, 2024'
    / 'December 28, 2018 - January 10, 2019' → (start|None, end|None)."""
    t = txt.replace("*", "").strip().rstrip(":").strip()
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"([A-Za-z]+),\s+(\d)", r"\1 \2", t)  # "December, 20, 2020" → "December 20,2020"
    # A: с явными годами по обе стороны
    m = re.match(r"([A-Za-z]+)\.?\s*(\d{1,2}),?\s*(\d{4})\s*[-–]\s*([A-Za-z]+)\.?\s*(\d{1,2}),?\s*(\d{4})", t)
    if m:
        m1, m2 = _mon(m.group(1)), _mon(m.group(4))
        if m1 and m2:
            return _iso(int(m.group(3)), m1, int(m.group(2))), _iso(int(m.group(6)), m2, int(m.group(5)))
    # B: диапазон, год берём из раздела (или из хвоста «, 2024»)
    y = year
    mtail = re.search(r",\s*(\d{4})\s*$", t)
    if mtail:
        y = int(mtail.group(1))
    m = re.match(r"([A-Za-z]+)\.?\s*(\d{1,2})\s*[-–]\s*(?:([A-Za-z]+)\.?\s*)?(\d{1,2})", t)
    if m:
        m1 = _mon(m.group(1))
        if m1:
            m2 = _mon(m.group(3)) if m.group(3) else m1
            d1, d2 = int(m.group(2)), int(m.group(4))
            s = _iso(y, m1, d1)
            e = _iso(y + (1 if m2 < m1 else 0), m2, d2)
            return s, e
    # C: одна дата
    m = re.match(r"([A-Za-z]+)\.?\s*(\d{1,2})", t)
    if m:
        m1 = _mon(m.group(1))
        if m1:
            return _iso(y, m1, int(m.group(2))), None
    return None, None


def main():
    md = open(SRC_MD, encoding="utf-8").read().splitlines()
    year, rows = None, []
    for ln in md:
        s = ln.strip()
        m = re.match(r"Epic Store free games in (\d{4})", s) or re.match(r"###\s+Epic free games [Ll]ist (\d{4})", s)
        if m:
            year = int(m.group(1))
            continue
        game, date = None, None
        if s.startswith("|") and s.count("|") >= 3:
            cells = [c.strip() for c in s.strip("|").split("|")]
            if len(cells) >= 2 and re.search(r"\d", cells[0]) and "Date" not in cells[0]:
                date = cells[0]
                game = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cells[1]).replace("*", "").strip()
        elif s.startswith("- **"):
            mm = re.match(r"-\s+\*\*(.+?)\*\*\s*:?\s*(.*)", s)
            if mm:
                date = mm.group(1)
                game = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", mm.group(2)).replace("*", "").strip().lstrip(":").strip()
        if not (game and date and year):
            continue
        d1, d2 = parse_date(date, year)
        if not d1:
            print("не разобрал дату:", repr(date), "|", game)
            continue
        rows.append({"d": d1, "e": d2, "t": game, "y": year, "u": ""})

    # ссылки из нашего json (по совпадению названий)
    try:
        own = json.load(open(OWN_JSON, encoding="utf-8"))
    except Exception:
        own = []
    by_name = {}
    for x in own:
        n = norm(x.get("gameTitle"))
        if n and n not in by_name:
            lnk = x.get("epicStoreLink") or ""
            if not lnk and x.get("productSlug"):
                lnk = "https://store.epicgames.com/ru/p/" + x["productSlug"].split("/")[0]
            by_name[n] = lnk
    linked = 0
    for r in rows:
        n = norm(r["t"])
        if n in by_name and by_name[n]:
            r["u"] = by_name[n]
            linked += 1
    # слить дубли (одна игра, одна дата)
    seen, out = set(), []
    for r in rows:
        k = (norm(r["t"]), r["d"])
        if k in seen:
            continue
        seen.add(k)
        out.append(r)
    out.sort(key=lambda r: r["d"], reverse=True)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False)
    years = {}
    for r in out:
        years[r["y"]] = years.get(r["y"], 0) + 1
    print("всего строк:", len(out), "| со ссылкой:", linked, "| по годам:", dict(sorted(years.items())))
    print("примеры:", out[:3])


if __name__ == "__main__":
    main()
