"""Écrit les derniers chiffres dans index.html : visibles sans JavaScript (le script de la page les remplace ensuite)."""
import datetime as dt
import html
import json
import re
import urllib.request


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "static-figures"})
    return json.load(urllib.request.urlopen(req, timeout=60))


def fill(page, key, cells, cls):
    body = "".join(cls.format(label=html.escape(str(a)), value=html.escape(f"{b:,}" if isinstance(b, int) else str(b))) for a, b in cells)
    return re.sub(rf"(<!--kpi:{key}-->).*?(<!--/kpi:{key}-->)", lambda m: m.group(1) + body + m.group(2), page, flags=re.S)


def main():
    page = open("index.html", encoding="utf-8").read()
    old = page
    cell = '<div class="k"><b>{value}</b><span>{label}</span></div>'
    ew, ai = get("https://exploitwatch.net/summary.json"), get("https://aithreatwatch.net/summary.json")
    for key, d in (("ew", ew), ("ai", ai)):
        cells = [(x["label"], x["value"]) for x in d.get("kpis", []) if x.get("value") is not None][:4]
        if cells:
            page = fill(page, key, cells, cell)
    t = (ew.get("threat") or {}).get("ch") or {}
    cells = [(a, b) for a, b in (("Swiss incident reports · 7 d", t.get("incidents_7d")), ("Ransomware claims · 7 d", t.get("ransomware"))) if b is not None]
    if cells:
        page = fill(page, "ch", cells, cell)
    if page != old:
        open("index.html", "w", encoding="utf-8").write(page)


main()
