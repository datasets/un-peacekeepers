"""Download the UN Peace and Security Pillar's historical uniformed personnel contributions from HDX into archive/
(gzipped, since the CSV is about 14 MB). peacekeeping.un.org refuses scripted requests, so the HDX copy is used.
Rewrites nothing when unchanged.

    python3 scripts/fetch.py
"""
import gzip, hashlib, json, pathlib, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
URL = ("https://data.humdata.org/dataset/76d1790e-1303-4284-a245-e9093419e357/resource/"
       "ee990c5a-f9c0-418c-bc1c-de4d90b60544/download/dpo-uchistorical.csv")
HEADER = b"id,contribution_id,contributing_country,m49_code,isocode3,mission_acronym,personnel_type,male_personnel,female_personnel,last_reporting_date"


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "datahub.io data bot"})
    with urllib.request.urlopen(req, timeout=300) as r:
        body = r.read()
    if not body.startswith(HEADER) or body.count(b"\n") < 150_000:
        raise SystemExit("unexpected response")
    sha = hashlib.sha256(body).hexdigest()
    src = ROOT / "archive" / "source.json"
    if src.exists() and json.loads(src.read_text())["sha256"] == sha:
        print("unchanged")
        return
    (ROOT / "archive" / "dpo-uchistorical.csv.gz").write_bytes(gzip.compress(body, mtime=0))
    src.write_text(json.dumps({"url": URL, "sha256": sha, "note": "sha256 of the uncompressed CSV"}, indent=2) + "\n")
    print("fetched", len(body), "bytes")


if __name__ == "__main__":
    main()
