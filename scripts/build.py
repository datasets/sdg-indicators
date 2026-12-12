#!/usr/bin/env python3
"""Build the SDG goals, targets, indicators and data series tables.

Inputs (in archive/):
- framework-2026.xlsx: UN Statistics Division, Global indicator framework after the
  2026 refinement (English), https://unstats.un.org/sdgs/indicators/Global-Indicator-Framework-after-2026-refinement-English.xlsx
- series.json: UN SDG API series list for the current release,
  https://unstats.un.org/sdgapi/v1/sdg/Series/List?allreleases=false
"""
import csv, json, os, re, warnings
from collections import defaultdict

import openpyxl

warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "archive")
OUT = os.path.join(ROOT, "data")


def clean(s):
    s = (s or "").replace("\xa0", " ").replace("\n", " ")
    s = re.sub(r"\s+", " ", s).strip()
    # footnote markers glued to the last word (goal 13, target 14.6, indicator 17.6.1)
    return re.sub(r"(?<=[a-z])[1-9]$", "", s)


def write(name, header, rows):
    with open(os.path.join(OUT, name), "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def main():
    ws = openpyxl.load_workbook(os.path.join(A, "framework-2026.xlsx"), read_only=True).worksheets[0]
    goals, targets, indicators = [], [], []
    goal = target = None
    for row in ws.iter_rows(values_only=True):
        b, c, d = (clean(str(x)) if x is not None else "" for x in row[1:4])
        m = re.match(r"Goal (\d+)\. (.+)", b)
        if m:
            goal = int(m.group(1))
            goals.append([goal, m.group(2)])
            continue
        m = re.match(r"(\d+\.[0-9a-z]+) (.+)", b)
        if m and goal and m.group(1).split(".")[0] == str(goal):
            target = m.group(1)
            # Deadline: the latest "by YEAR" or "through YEAR"; an earlier one is a milestone (e.g. 2.2)
            years = sorted({int(y) for y in re.findall(r"\b(?:[Bb]y|through) (20\d\d)\b", m.group(2))})
            targets.append([target, goal, m.group(2), years[-1] if years else "",
                            years[0] if len(years) > 1 else ""])
        m = re.match(r"(\d+\.[0-9a-z]+\.\d+) (.+)", c)
        if m and goal:
            assert m.group(1).rsplit(".", 1)[0] == target, (m.group(1), target)
            indicators.append([m.group(1), target, goal, m.group(2), d])
    assert len(goals) == 17, len(goals)

    # Indicators repeated under more than one target share a UNSD code. The UN also counts
    # 13.2.1 and 13.b.1 as one indicator ("with a slight amendment") although their codes differ.
    by_code = defaultdict(list)
    for r in indicators:
        by_code[r[4]].append(r[0])
    group = {r[0]: by_code[r[4]] for r in indicators}
    group["13.2.1"] = group["13.2.1"] + ["13.b.1"]
    group["13.b.1"] = group["13.b.1"] + ["13.2.1"]
    for r in indicators:
        r.append("; ".join(x for x in group[r[0]] if x != r[0]))
    unique = len(by_code) - 1

    # Series in the current SDG Global Database release
    series = json.load(open(os.path.join(A, "series.json")))
    known = {r[0] for r in indicators}
    series_rows, links = [], []
    for s in series:
        inds = sorted(set(s["indicator"]), key=lambda x: [(0, int(p), "") if p.isdigit() else (1, 0, p) for p in x.split(".")])
        series_rows.append([s["code"], clean(s["description"]), "; ".join(inds), s["release"]])
        for i in inds:
            links.append([s["code"], i, "yes" if i in known else "no"])
    series_rows.sort()
    links.sort()

    n_series = defaultdict(set)
    for code, ind, _ in links:
        n_series[ind].add(code)

    goal_rows = []
    for g, title in goals:
        t = [r for r in targets if r[1] == g]
        i = [r for r in indicators if r[2] == g]
        s = {code for r in i for code in n_series[r[0]]}
        goal_rows.append([g, title, len(t), len(i), len(s)])

    os.makedirs(OUT, exist_ok=True)
    write("sdg-goals.csv", ["goal", "title", "targets", "indicators", "data_series"], goal_rows)
    write("sdg-targets.csv", ["target", "goal", "description", "deadline_year", "milestone_year"], targets)
    due = defaultdict(int)
    for r in targets:
        due[str(r[3]) if r[3] else "no date"] += 1
    write("sdg-target-deadlines.csv", ["deadline", "targets"], [[k, due[k]] for k in sorted(due)])
    write("sdg-indicators.csv", ["indicator", "target", "goal", "description", "unsd_code", "same_indicator_as"],
          [r[:5] + [r[5]] for r in indicators])
    write("sdg-series.csv", ["series", "description", "indicators", "release"], series_rows)
    write("sdg-series-indicators.csv", ["series", "indicator", "in_current_framework"], links)
    print(len(goals), "goals;", len(targets), "targets;", len(indicators), "indicator listings;",
          unique, "unique indicators;", len(series_rows), "series;", len(links), "links;",
          sum(1 for l in links if l[2] == "no"), "links to indicators not in framework")


if __name__ == "__main__":
    main()
