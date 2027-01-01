"""Outils partagés : ces fichiers doivent être identiques dans les quatre dépôts. Une correction faite dans un seul est signalée.
   python tools/shared.py          compare les versions en ligne (GitHub)
   python tools/shared.py <dossier>  compare les copies locales des dépôts"""
import hashlib
import sys
import urllib.request
from pathlib import Path

ROOT = {"exploitwatch": "site/", "aithreatwatch": "site/", "swissthreatwatch": "", "thethreatwatch": ""}   # où se trouvent les pages
PAGES = ["dash.css", "dash.js", "fonts/fonts.css", "xmas.js"]
COUNTRY = ["country.js", "country.css", "country-brief.js", "country-brief.css"]   # pages pays et cantons : tous sauf ExploitWatch
TOOLS = [".github/scripts/private_names.py", ".github/workflows/private-names.yml", "tests/run_all.py", "tools/center.py"]


def read(repo: str, path: str) -> bytes:
    if len(sys.argv) > 1:
        return (Path(sys.argv[1]) / repo / path).read_bytes().replace(b"\r\n", b"\n")
    with urllib.request.urlopen(f"https://raw.githubusercontent.com/momo000013/{repo}/main/{path}", timeout=30) as r:
        return r.read().replace(b"\r\n", b"\n")


def main() -> int:
    bad = 0
    for f in PAGES + COUNTRY + TOOLS:
        seen: dict = {}
        for repo, base in ROOT.items():
            if f in COUNTRY and repo == "exploitwatch":
                continue
            try:
                h = hashlib.sha256(read(repo, (base if f in PAGES + COUNTRY else "") + f)).hexdigest()[:8]
            except OSError as e:
                h = f"illisible ({str(e)[:60]})"
            seen.setdefault(h, []).append(repo)
        bad += len(seen) > 1
        print(f"- {'⚠️ différent' if len(seen) > 1 else 'identique'} : `{f}`" + (" · " + " / ".join(f"{h} {', '.join(r)}" for h, r in seen.items()) if len(seen) > 1 else ""))
    print(f"\nOutils partagés : {len(PAGES + COUNTRY + TOOLS) - bad} identiques sur {len(PAGES + COUNTRY + TOOLS)}")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
