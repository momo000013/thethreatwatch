"""Rubrique des alertes de l'accueil : section, menu, et lecture des deux sources."""
import pathlib

t = (pathlib.Path(__file__).resolve().parents[1] / "index.html").read_text(encoding="utf-8")
assert t.count('id="alerts"') == 1 and t.count('id="alert-count"') == 1 and 'href="#alerts"' in t
assert "https://exploitwatch.net/alerts.json" in t and "https://aithreatwatch.net/alerts.json" in t
assert t.index('src="alerts.js') < t.index("showAlerts(")
print("alertes : OK")
