# Fact check: sdg-indicators

Claims to check: README lede, "What stands out", Data counts, caveats, the `description` in datapackage.json, the view (title, description, labels), and the terms statement.

Rebuild: `python3 scripts/build.py` (needs openpyxl; must leave `data/` unchanged). Recompute every number yourself from the CSVs.

Independent cross-check from the archive: open `archive/framework-2026.xlsx` and count goals, targets, indicators and repeated UNSD codes yourself; check a dozen target and indicator texts word for word (especially 13, 14.6, 17.6.1 where footnote digits were removed); check `archive/series.json` count and a few series-indicator links. Live sources: https://unstats.un.org/sdgs/indicators/indicators-list/ and https://unstats.un.org/sdgapi/v1/sdg/Series/List?allreleases=false. Terms: https://research.un.org/en/thesaurus/downloads.
