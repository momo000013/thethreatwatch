"""Contrôle des cinq sites : ils répondent (code 200) et leurs données sont fraîches.
Une page en ligne peut montrer des données arrêtées : l'heure de génération est donc vérifiée aussi.
Écrit une ligne par problème dans le fichier donné en argument (vide = tout va bien)."""
import datetime as dt
import json
import sys
import time
import urllib.request

SITES = ("https://thethreatwatch.com/", "https://exploitwatch.net/", "https://aithreatwatch.net/", "https://swissthreatwatch.ch/", "https://cyberlabx.ch/")
# adresse, clé de la date, clés indispensables, âge maximal en heures (collecte toutes les 30 min, IA toutes les heures)
DATA = (("https://exploitwatch.net/dash.json", "now", ("inc", "rw", "kev"), 2),
        ("https://exploitwatch.net/swiss.json", "generated", ("stories", "kpi"), 2),
        ("https://aithreatwatch.net/dash.json", "now", ("ai", "cve"), 3))


def fetch(url: str, tries: int = 4, wait: int = 30) -> bytes:
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "uptime-check", "Cache-Control": "no-cache"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except Exception:  # noqa: BLE001
            if i == tries - 1:
                raise
            time.sleep(wait)
    return b""


def stale(raw: bytes, key: str, need: tuple, hours: float, now: dt.datetime) -> str:
    """Raison du problème, ou texte vide."""
    try:
        d = json.loads(raw)
        made = dt.datetime.fromisoformat(d[key].replace("Z", "+00:00"))
    except (ValueError, KeyError, TypeError, AttributeError):
        return "unreadable data or no date"
    missing = [k for k in need if not d.get(k)]
    if missing:
        return "missing: " + ", ".join(missing)
    age = (now - made).total_seconds() / 3600
    return f"data {age:.1f} h old (limit {hours} h)" if age > hours else ""


def check(get=fetch, now: dt.datetime | None = None) -> list:
    out = []
    for u in SITES:
        try:
            get(u)
        except Exception as e:  # noqa: BLE001
            out.append(f"{u} does not answer ({str(e)[:80]})")
    for u, key, need, hours in DATA:
        try:
            why = stale(get(u), key, need, hours, now or dt.datetime.now(dt.timezone.utc))
        except Exception as e:  # noqa: BLE001
            why = f"does not answer ({str(e)[:80]})"
        if why:
            out.append(f"{u} {why}")
    return out


if __name__ == "__main__":
    bad = check()
    print("\n".join(bad) or "All sites answer and their data is fresh.")
    open(sys.argv[1], "w", encoding="utf-8").write("\n".join(bad))
