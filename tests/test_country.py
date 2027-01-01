"""Page d'un pays : accès unique sous la carte, liste détaillée branchée sans toucher au tableau de bord commun."""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
read = lambda n: (ROOT / n).read_text(encoding="utf-8")


def test_one_country_choice_below_the_map():
    h = read("index.html")
    assert h.count('id="c-pick"') == 1 and h.count("Explore threats by country") == 1
    assert h.index('id="tlist"') < h.index('id="explore"') < h.index('id="attacks"')


def test_list_file_loads_before_the_dashboard():
    h = read("country.html")
    assert h.index("country.js?v=") < h.index("dash.js?v=")   # lit #attacks avant que dash.js réécrive l'adresse
    assert "country.css?v=" in h
    csp = re.search(r"connect-src ([^;]+);", h)[1]
    assert "https://exploitwatch.net" in csp


def test_hooks_still_exist_in_the_dashboard():
    d, c = read("dash.js"), read("country.js")
    assert """'Latest attacks'""" in d and '<div id="list"></div>' in d and "$('#kpis').innerHTML=kpi('Attacks reported'" in d
    assert "grid.prepend(p)" in c and ".tv #grid>#attacks{display:none}" in read("country.css")   # liste en haut, plein écran inchangé
    assert "if(!total())" not in c and "failed" in c   # une panne garde la liste simple
