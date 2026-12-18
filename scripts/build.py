"""Build data/*.csv from the UN uniformed personnel contributions in archive/dpo-uchistorical.csv.gz.

- monthly-totals.csv: all uniformed personnel per month, by type, with women and their share.
- by-country.csv: personnel per contributing country and month.
- by-mission.csv: personnel per mission and month.
Rows with no personnel figures (a handful) count as zero.

    python3 scripts/build.py
"""
import collections, csv, gzip, io, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TYPES = {"Troops": "troops", "Staff Officer": "staff_officers", "Experts on Mission": "experts_on_mission",
         "Individual Police": "individual_police", "Formed Police Units": "formed_police_units"}


def n(v):
    return int(float(v)) if v.strip() else 0


def write(name, rows):
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(name, len(rows))


def main():
    text = gzip.decompress((ROOT / "archive" / "dpo-uchistorical.csv.gz").read_bytes()).decode("utf-8")
    src = list(csv.DictReader(io.StringIO(text)))
    tot = collections.defaultdict(lambda: collections.Counter())
    country = collections.defaultdict(lambda: collections.Counter())
    mission = collections.defaultdict(lambda: collections.Counter())
    names = {}
    for r in src:
        month = r["last_reporting_date"][:7]
        m, f = n(r["male_personnel"]), n(r["female_personnel"])
        t = TYPES[r["personnel_type"]]
        tot[month][t] += m + f
        tot[month]["women"] += f
        tot[month]["total"] += m + f
        key = (r["isocode3"], month)
        names[r["isocode3"]] = (r["contributing_country"], r["m49_code"])
        country[key]["total"] += m + f
        country[key]["women"] += f
        country[key]["troops"] += (m + f) if t == "troops" else 0
        mission[(r["mission_acronym"], month)]["total"] += m + f
        mission[(r["mission_acronym"], month)]["women"] += f
    monthly = []
    for month in sorted(tot):
        c = tot[month]
        monthly.append({"month": month, "total": c["total"], **{v: c[v] for v in TYPES.values()},
                        "women": c["women"], "women_pct": round(100 * c["women"] / c["total"], 1)})
    (ROOT / "data").mkdir(exist_ok=True)
    write("monthly-totals.csv", monthly)
    write("by-country.csv", [{"country": names[iso][0], "iso3": iso, "m49_code": names[iso][1], "month": month,
                              "total": c["total"], "troops": c["troops"], "women": c["women"]}
                             for (iso, month), c in sorted(country.items(), key=lambda kv: (names[kv[0][0]][0], kv[0][1]))])
    write("by-mission.csv", [{"mission": ms, "month": month, "total": c["total"], "women": c["women"]}
                             for (ms, month), c in sorted(mission.items())])


if __name__ == "__main__":
    main()
