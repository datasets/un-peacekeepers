"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
MONTH = F("month", "yearmonth", "Month of the report (the source's last reporting date is the end of the month).")
pkg = {
    "name": "un-peacekeepers",
    "title": "UN Peacekeepers by Country and Mission since 2010",
    "description": "UN peacekeeping has more than halved: uniformed personnel peaked at 108,000 in April 2015 and were 45,000 in September 2026, after a fall of 12,000 in the second half of 2025 alone. Troops, police, staff officers and experts deployed in UN missions each month since January 2010, by contributing country and mission, with the number of women, from the UN Department of Peace Operations.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "UN peacekeepers by country", "UN peacekeeping troops numbers", "peacekeeping contributions by country", "UN missions personnel",
        "women in peacekeeping", "MINUSCA UNMISS MONUSCO UNIFIL", "UN peacekeeping decline", "troop contributing countries",
        "uniformed personnel UN", "peacekeeping since 2010", "India Nepal Rwanda Bangladesh peacekeepers", "UN Department of Peace Operations data",
    ],
    "licenses": [{"name": "CC-BY-IGO-3.0", "title": "Creative Commons Attribution 3.0 IGO, as published on HDX by the UN Peace and Security Pillar; credit the United Nations",
                  "path": "https://creativecommons.org/licenses/by/3.0/igo/"}],
    "sources": [
        {"title": "UN Peace and Security Pillar (Department of Peace Operations), Historical Uniformed Personnel Contribution, on the Humanitarian Data Exchange (HDX)",
         "path": "https://data.humdata.org/dataset/76d1790e-1303-4284-a245-e9093419e357"},
        {"title": "UN Peacekeeping, troop and police contributors", "path": "https://peacekeeping.un.org/en/troop-and-police-contributors"},
    ],
    "upkeep": {"mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 100,
               "gate": {"resources": {"monthly-totals": {"key": "month", "dateField": "month", "maxKeyLoss": 0, "minRows": 200}}}},
    "resources": [
        {"path": "data/monthly-totals.csv", "name": "monthly-totals", "title": "UN uniformed peacekeeping personnel per month, by type",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [MONTH,
             F("total", "integer", "All uniformed personnel deployed in UN missions."),
             F("troops", "integer", "Troops (contingent military; before May 2017 this mostly also includes staff officers)."),
             F("staff_officers", "integer", "Staff officers, counted separately from May 2017 (0 before)."),
             F("experts_on_mission", "integer", "Experts on mission (for example military observers)."),
             F("individual_police", "integer", "Individual police officers."),
             F("formed_police_units", "integer", "Members of formed police units."),
             F("women", "integer", "Women among all uniformed personnel."),
             F("women_pct", "number", "Women as a percent of all uniformed personnel, 1 decimal."),
         ], "primaryKey": ["month"]}},
        {"path": "data/by-country.csv", "name": "by-country", "title": "UN uniformed personnel by contributing country and month",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             F("country", "string", "Contributing country as the UN names it."), F("iso3", "string", "ISO 3166-1 alpha-3 code."),
             F("m49_code", "string", "UN M49 country code."), MONTH,
             F("total", "integer", "All uniformed personnel the country contributed."),
             F("troops", "integer", "Of which troops."), F("women", "integer", "Of which women."),
         ], "primaryKey": ["iso3", "month"]}},
        {"path": "data/by-mission.csv", "name": "by-mission", "title": "UN uniformed personnel by mission and month",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             F("mission", "string", "Mission acronym (for example MINUSCA, UNMISS, MONUSCO, UNIFIL)."), MONTH,
             F("total", "integer", "All uniformed personnel in the mission."), F("women", "integer", "Of which women."),
         ], "primaryKey": ["mission", "month"]}},
    ],
    "views": [{
        "name": "peacekeepers-per-month",
        "title": "UN peacekeeping has more than halved, from 108,000 uniformed personnel in 2015 to 45,000 in 2026",
        "description": "Uniformed personnel (troops, police, staff officers and experts) deployed in UN missions each month, January 2010 to September 2026. The peak was 107,800 in April 2015; between June and December 2025 numbers fell from 61,300 to 49,300.",
        "resourceName": "monthly-totals",
        "specType": "plot",
        "spec": {
            "height": 340, "marginLeft": 55, "dateFields": ["month"],
            "x": {"label": None},
            "y": {"grid": True, "label": "Uniformed personnel", "tickFormat": "~s", "domain": [0, 115000]},
            "marks": [{"type": "areaY", "x": "month", "y": "total", "fill": "#111827"}],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
