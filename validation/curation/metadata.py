"""
Crossref metadata (title, journal, year) and OpenAlex open-access status for every DOI in
out/entries.csv; writes out/papers.csv. Only DOIs are sent to the two public APIs.

    python metadata.py
"""
import json
import os
import subprocess
import time

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))


def get(url):
    for _ in range(3):
        r = subprocess.run(["curl", "-s", "-m", "30", url], capture_output=True, text=True)
        try:
            return json.loads(r.stdout)
        except Exception:
            time.sleep(2)
    return {}


def main():
    e = pd.read_csv(os.path.join(HERE, "out", "entries.csv"))
    rows = []
    for doi in sorted(e.doi.dropna().unique()):
        c = get(f"https://api.crossref.org/works/{doi}").get("message", {})
        o = get(f"https://api.openalex.org/works/doi:{doi}")
        oa = o.get("open_access", {}) if isinstance(o, dict) else {}
        rows.append({"doi": doi, "title": " ".join((c.get("title") or [""])[0].split()),
                     "journal": (c.get("container-title") or [""])[0],
                     "year": (c.get("issued", {}).get("date-parts") or [[None]])[0][0],
                     "is_oa": oa.get("is_oa"), "oa_url": oa.get("oa_url")})
        time.sleep(0.3)
    pd.DataFrame(rows).to_csv(os.path.join(HERE, "out", "papers.csv"), index=False)
    print(len(rows), "papers")


if __name__ == "__main__":
    main()
