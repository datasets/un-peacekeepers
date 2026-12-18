UN peacekeeping has more than halved. Uniformed personnel peaked at 108,000 in April 2015 and were 45,000 in September 2026, after a fall of 12,000 in the second half of 2025 alone. This dataset has the UN Department of Peace Operations' monthly count of troops, police, staff officers and experts in UN missions since January 2010, by contributing country and by mission, with the number of women.

## What stands out

- **Down 59% from the peak.** 107,800 uniformed personnel served in UN missions in April 2015, 61,200 at the end of 2024 and 44,700 in September 2026. Between June and December 2025 numbers fell from 61,300 to 49,300.
- **Four countries supply more than a third.** In September 2026 India (4,300), Nepal (4,100), Rwanda (4,000) and Bangladesh (4,000) were the largest contributors.
- **Three missions hold 70%.** The Central African Republic (MINUSCA, 12,400), South Sudan (UNMISS, 10,200) and the DR Congo (MONUSCO, 8,800) together have 70% of all uniformed personnel; Lebanon (UNIFIL) has 7,500.
- **More women, still few.** Women were 9.7% of uniformed personnel in September 2026 (about 10% through 2025), against 3.0% in January 2010.

## Data

- `data/monthly-totals.csv`: all uniformed personnel per month since January 2010, by type (troops, staff officers, experts on mission, individual police, formed police units), with the number and share of women.
- `data/by-country.csv`: personnel per contributing country and month (151 countries), with troops and women.
- `data/by-mission.csv`: personnel per mission and month, with women.

## Caveats

- **Uniformed personnel only.** Civilian staff of the missions are not included.
- **Staff officers are counted separately only from May 2017;** before that they are mostly included with troops (experts on mission also fell slightly that month).
- **Missions open and close.** Some missions ended in the period (for example MINUSMA in Mali, which withdrew in 2023; a few personnel remained until 2024), so totals by mission are not a like-for-like series.

## Source and licence

UN Peace and Security Pillar (Department of Peace Operations), [Historical Uniformed Personnel Contribution](https://data.humdata.org/dataset/76d1790e-1303-4284-a245-e9093419e357) on the Humanitarian Data Exchange, last updated 11 December 2026 and covering to September 2026, retrieved 19 December 2026 (peacekeeping.un.org refuses scripted downloads); the file is archived, gzipped, in `archive/`.

Creative Commons Attribution 3.0 IGO, as stated on HDX. Credit: "Source: United Nations Department of Peace Operations, via the Humanitarian Data Exchange."

Changes made here: male and female personnel added together, and the monthly reports summed by type, country and mission.

## Upkeep

Living, updated monthly. A GitHub Action (`.github/workflows/update.yml`) runs on the 14th of each month, re-downloads the HDX file, rebuilds `data/`, runs the data gate and commits, and opens an issue so the figures quoted here and in the chart are updated.
