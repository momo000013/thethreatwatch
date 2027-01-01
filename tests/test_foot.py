"""Pied de page commun : « Report an error » et « Changelog » partout, une seule fois, avec le nom du bon site."""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import center  # noqa: E402

LINKS = center.report(ROOT)


def test_links_name_the_site():
    assert "mailto:contact@thethreatwatch.com?subject=The%20Threat%20Watch%20%E2%80%94%20error%20report" in LINKS


def test_added_once():
    page = "<html><body><footer>x</footer></body></html>"
    once = center.foot(page, LINKS)
    assert once.count("Report an error") == 1 and center.foot(once, LINKS) == once
    bare = center.foot("<html><body>y</body></html>", LINKS)
    assert bare.count("<footer") == 1 and center.foot(bare, LINKS) == bare
    assert center.foot(page, "") == page


def test_every_page_has_them():
    for f in ROOT.rglob("*.html"):
        if ".git" in f.parts or f.name in center.SKIP or f.name.startswith(("x-connect", "google")):
            continue
        page = f.read_text(encoding="utf-8")
        assert "error%20report" in page and "changelog.html" in page, f.name


def test_changelog_never_gives_a_date():
    page = (ROOT / "changelog.html").read_text(encoding="utf-8")
    log = re.sub(r"<[^>]+>", " ", page.split("<h2>", 1)[1])
    assert not re.search(r"\b20\d\d\b|\b(January|February|April|June|July|August|September|October|November|December)\b", log)
    v = [int(x) for x in re.findall(r"v1\.(\d+)", log)]
    assert v == list(range(len(v) - 1, -1, -1)), v
