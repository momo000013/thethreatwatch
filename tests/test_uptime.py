"""Contrôle de disponibilité : code 200 avec des données anciennes, panne, retour normal."""
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".github" / "scripts"))
import uptime  # noqa: E402

NOW = dt.datetime(2026, 12, 30, 18, 0, tzinfo=dt.timezone.utc)


def fake(age_h=0.5, dead=(), drop=()):
    def get(u):
        if u in dead:
            raise OSError("timeout")
        d = {"now": (NOW - dt.timedelta(hours=age_h)).strftime("%Y-%m-%dT%H:%M:%SZ"), "inc": [1], "rw": [1], "kev": [1], "ai": [1], "cve": [1], "stories": [1], "kpi": {"a": 1}}
        d["generated"] = d["now"]
        return json.dumps({k: v for k, v in d.items() if k not in drop}).encode()
    return get


assert uptime.check(fake(), NOW) == []
assert len(uptime.check(fake(2.5), NOW)) == 2, "ExploitWatch et Suisse en retard, IA encore dans son délai de 3 h"
assert len(uptime.check(fake(30), NOW)) == 3, "code 200 mais données anciennes : signalé"
assert "does not answer" in uptime.check(fake(dead=("https://cyberlabx.ch/",)), NOW)[0]
assert "missing: inc" in uptime.check(fake(drop=("inc",)), NOW)[0]
assert uptime.stale(b"<html>", "now", (), 2, NOW)
print("fail=0")
