In 2015 the UN's members adopted the Sustainable Development Goals, an agenda for 2030: 17 goals and 169 targets, measured since 2017 by a framework that now has 234 indicators. 24 of those targets had deadlines that have already passed: 21 were due by 2020, among them halving road deaths and ending overfishing. This dataset puts the whole framework, as refined in 2026, into tables you can join, with the 713 data series the UN's SDG Global Database uses to measure progress, so you can go from a goal to the series codes that hold its numbers.

## What stands out

- **One target in seven was due before 2026.** 21 targets were due by 2020, one by 2017 (a technology bank for the least developed countries) and two by 2025 (cutting marine pollution, ending child labour). Nine of the 2020 targets are about oceans, forests and biodiversity (goals 14 and 15), including ending overfishing and halting deforestation. 59 targets are due by 2030 (one of them, on child malnutrition, with a 2025 milestone), and 86 set no year.
- **Goal 17, on partnerships and finance, is the largest**: 19 targets and 90 data series. Goal 7, on energy, is the smallest: 5 targets, 6 indicators and 6 series.
- **Some indicators count for more than one goal.** The framework lists 251 indicators, but only 234 are different: 13 are listed under two or three targets. Deaths and people affected by disasters per 100,000 people, for example, are indicator 1.5.1, 11.5.1 and 13.1.1.
- **Goal 3, on health, has the most indicators (28); goal 16, on peace and institutions, has the second-most series (81).**

## Data

- `data/sdg-goals.csv`: the 17 goals, with how many targets, indicators and data series each has.
- `data/sdg-targets.csv`: the 169 targets, with the deadline year their text sets and any earlier milestone year.
- `data/sdg-indicators.csv`: the 251 indicator listings (234 unique), with the UN Statistics Division code and the other numbers under which the same indicator is listed.
- `data/sdg-series.csv`: the 713 data series in the SDG Global Database (release 2026.Q4), with what each measures and the indicators it tracks. Use the series code to get the numbers from the [SDG Global Database](https://unstats.un.org/sdgs/dataportal) or its API.
- `data/sdg-series-indicators.csv`: one row per series and indicator pair (779), for joins.
- `data/sdg-target-deadlines.csv`: targets counted by deadline year.

## Caveats

- **The deadline is read from the target text**: the latest year after "by" or "through". A target whose date is only implied counts as no date.
- **Series are not data.** This dataset says which series exist; the values by country and year are in the SDG Global Database.

## Source and licence

Goals, targets and indicators: UN Statistics Division, [Global indicator framework for the Sustainable Development Goals and targets of the 2030 Agenda](https://unstats.un.org/sdgs/indicators/indicators-list/), the annex of General Assembly resolution A/RES/71/313 as refined by the UN Statistical Commission in 2026 ([English xlsx](https://unstats.un.org/sdgs/indicators/Global-Indicator-Framework-after-2026-refinement-English.xlsx)). Series: UN DESA, [SDG Global Database](https://unstats.un.org/sdgs/dataportal), series list from its API (`https://unstats.un.org/sdgapi/v1/sdg/Series/List?allreleases=false`, release 2026.Q4.G.01). Retrieved 13 December 2026 (framework) and 26 December 2026 (series) and archived in `archive/`.

Terms. The goal, target and indicator texts are those of UN General Assembly resolutions A/RES/70/1 (2015) and A/RES/71/313 (2017), as refined by the Statistical Commission. The UN publishes the same framework in machine-readable form as the SDG Knowledge Organization System, which, in the UN's [words](https://research.un.org/en/thesaurus/downloads), "is made available free of charge and may be copied freely, duplicated and further distributed with the following citation: © United Nations, 2023, http://metadata.un.org/sdg/". The indicator workbook and the SDG API state no terms of their own beyond the UN website's general terms; the series list used here is reference metadata (codes and short descriptions), credited to UN DESA, SDG Global Database.

Changes made here: one table per level, footnote markers removed from three texts, deadline years and counts added, series linked to indicators. The UN has not endorsed these changes.

## Upkeep

Frozen snapshot: the framework after the 2026 refinement, retrieved on 13 December 2026, and the series list, retrieved on 26 December 2026, of SDG Global Database release 2026.Q4. `scripts/build.py` rebuilds every CSV from `archive/`.
