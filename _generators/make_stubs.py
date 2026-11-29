#!/usr/bin/env python3
"""Generate the six tool-repo gh-pages stub trees (issue #57; round 2, docs links round 7;
the AMČR pilot's route and the release chip, 2026-11-28).

Each tree becomes the ROOT of that repository's `gh-pages` branch. The branch is
an orphan: it shares no history with test/master/main/vit and carries no source.

Design note: the cards render the README badge information as LOCAL chips rather
than as img.shields.io images. A landing card whose only job is to point somewhere
should not depend on a third-party image host being up, and shields.io images are
the slowest thing on any GitHub README.
"""

from __future__ import annotations

import datetime
import html
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from repos import HUB_SITE, ORG, REPOS  # noqa: E402

OUT = pathlib.Path(__file__).parent.parent / "stubs"
CSS = (pathlib.Path(__file__).parent / "style.css").read_text()

# The date a card was generated: today, or ATRIUM_STUBS_DATE (YYYY-MM-DD) to reproduce a run.
GENERATED = os.environ.get("ATRIUM_STUBS_DATE") or datetime.date.today().isoformat()


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def chips_html(repo: dict) -> str:
    rows = []
    release = repo.get("release")
    chips = list(repo["chips"])
    if release:
        chips.insert(0, ("release", release, f"{ORG}/{repo['slug']}/releases/tag/{release}", "rel"))
    for k, v, url, _kind in chips:
        rows.append(
            f'      <li><a class="chip" href="{esc(url)}" rel="noopener">'
            f'<span class="k">{esc(k)}</span><span class="v">{esc(v)}</span></a></li>'
        )
    return "\n".join(rows)


def _stage(repo: dict, current: dict) -> str:
    label = esc(repo["short"])
    if repo["slug"] == current["slug"]:
        return f'<span class="here">{label}</span>'
    return f'<a href="https://ufal.github.io/{repo["slug"]}/">{label}</a>'


def pipeline_html(current: dict) -> str:
    """The route of the AMČR pilot (the hub's Pipelines page). Each tool links to ITS OWN page.

    digital-convert gives every page a verdict; a document with a page that needs it goes through
    the ATR (ARÚP's aiscr-atr, not one of these six, so it is drawn and not linked), with
    page-classification beside it; ocr-postprocess builds the record from the docproc, and
    nlp-enrich and keyword-extract add to it. The translator is not on this chain: it is a
    record-level job, run when AMČR archives a record (`apart_html`). Until 2026-11-28 the strip
    chained all six in REPOS order, the translator included.
    """
    chain = sorted((r for r in REPOS if r.get("lane", "chain") == "chain"), key=lambda r: r["stage"])
    items = []
    for i, r in enumerate(chain):
        if i:
            items.append('      <li class="arrow">&rarr;</li>')
        if r.get("beside_atr"):
            items.append(
                '      <li><span class="ext" title="ARÚP&#39;s ATR (aiscr-atr), on the pages that need it">ATR</span>'
                f'<span class="par">&#8214;</span>{_stage(r, current)}</li>'
            )
        else:
            items.append(f"      <li>{_stage(r, current)}</li>")
    return "\n".join(items)


def apart_html(current: dict) -> str:
    """The record-level jobs, outside the chain: the translator's metadata-en."""
    jobs = [r for r in REPOS if r.get("lane") == "record"]
    if not jobs:
        return ""
    links = " ".join(_stage(r, current) for r in jobs)
    return f'      <p class="apart">Apart from the chain, when AMČR archives a record: {links}</p>'


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_tag}</title>
<meta name="description" content="{description}">
<link rel="stylesheet" href="{css_href}assets/style.css">
<link rel="canonical" href="{canonical}">
</head>
<body>
<div class="wrap">

  <div class="eyebrow">
    <a href="{hub_site}/">ATRIUM</a>
    <span class="sep">/</span>
    <span>{short}</span>
  </div>

  <main class="card">
{lead}
    <p class="tagline">{tagline}</p>
    <p class="role">{role}</p>

    <ul class="chips">
{chips}
    </ul>

    <div class="actions">
      <a class="btn btn-primary" href="{docs_url}">Documentation &rarr;</a>
      <a class="btn" href="{org}/{slug}">Source on GitHub</a>
      <a class="btn" href="{hub_site}/{docs_path}">In the ATRIUM workflow</a>
    </div>

    <div class="pipeline">
      <h2>Where this sits in the AMČR pilot</h2>
      <ul class="stages">
{pipeline}
      </ul>
{apart}
    </div>
  </main>

  <footer>
    <p>This page is a published stub. The documentation lives in the repository,
       <a href="{docs_url}"><code>README.md</code> and <code>docs/</code></a>, on the
       <a href="{org}/{slug}/tree/{default_branch}"><code>{default_branch}</code></a> branch; the
       <a href="{hub_site}/">ATRIUM hub site</a> shows how the tools work together.</p>
    <p>Developed by <a href="https://ufal.mff.cuni.cz">UFAL</a>, Charles University &middot;
       funded by <a href="https://atrium-research.eu/">ATRIUM</a> &middot;
       MIT licensed &middot; generated {generated}</p>
  </footer>

</div>
</body>
</html>
"""

LEAD_INDEX = """    <h1>{title}</h1>
    <p class="sub">{subtitle}</p>"""

LEAD_404 = """    <p class="notfound-code">404 &middot; page not found</p>
    <h1>{title}</h1>
    <p class="sub">That page is not on this stub &mdash; try the documentation site.</p>"""

README = """# `gh-pages` &mdash; published stub for `{slug}`

**This branch is not source.** It is an orphan branch holding one static landing
card, published by GitHub Pages at <{pages_url}>.

* The **code** lives on [`{default_branch}`]({org}/{slug}/tree/{default_branch}).
* The **documentation** lives in the repository, from its `README.md`
  (<{docs_url}>) into `docs/` (atrium-project#79). The ATRIUM hub site shows the
  tool's place in the workflow at <{hub_site}/{docs_path}>. Nothing is copied here &mdash; see
  [`atrium-project` issue #57]({org}/atrium-project/issues/57).

## What is in here

| Path               | Purpose                                                         |
|--------------------|-----------------------------------------------------------------|
| `index.html`       | the landing card                                                |
| `404.html`         | the same card, framed as a not-found page                       |
| `assets/style.css` | self-contained styles; no webfont, no CDN, no script            |
| `.nojekyll`        | tell Pages to serve these files as-is instead of running Jekyll |
| `README.md`        | this file                                                       |

## Maintaining it

A static card does not need regenerating &mdash; that is the point of putting it on a
branch rather than building it in CI. It is regenerated with the hub's
`_generators/make_stubs.py` when the repository's name, one-line description, release or
place in the pipeline changes.

The card deliberately renders the README's badges as **local chips** rather than
`img.shields.io` images, so the page has zero external requests and cannot be left
half-drawn by a slow third-party image host.

## Enabling Pages for this repository

One-time, needs repository admin: **Settings &rarr; Pages &rarr; Build and deployment
&rarr; Source: Deploy from a branch &rarr; Branch: `gh-pages` / `/ (root)`**.
See `PAGES_SETUP.md` in the hub repository for the full note.

_Generated {generated} by the hub's `_generators/make_stubs.py` (issue #57)._
"""


def write(path: pathlib.Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def main() -> int:
    count = 0
    for repo in REPOS:
        root = OUT / repo["slug"]
        short, slug = repo["short"], repo["slug"]
        pages_url = f"https://ufal.github.io/{slug}/"
        common = dict(
            title=esc(repo["title"]),
            subtitle=esc(repo["subtitle"]),
            tagline=esc(repo["tagline"]),
            role=esc(repo["role"]),
            chips=chips_html(repo),
            pipeline=pipeline_html(repo),
            apart=apart_html(repo),
            docs_url=f"{ORG}/{slug}/blob/{repo['default_branch']}/README.md#documentation",
            hub_site=HUB_SITE,
            org=ORG,
            slug=slug,
            short=short,
            docs_path=repo["docs_path"],
            default_branch=repo["default_branch"],
            generated=GENERATED,
            description=esc(repo["tagline"]),
            canonical=pages_url,
            css_href="",
        )

        write(
            root / "index.html",
            PAGE.format(
                title_tag=esc(f"{repo['title']} — ATRIUM"),
                lead=LEAD_INDEX.format(title=esc(repo["title"]), subtitle=esc(repo["subtitle"])),
                **common,
            ),
        )
        write(
            root / "404.html",
            PAGE.format(
                title_tag=esc(f"Page not found — {short} — ATRIUM"),
                lead=LEAD_404.format(title=esc(repo["title"])),
                **common,
            ),
        )
        write(root / "assets" / "style.css", CSS)
        write(root / ".nojekyll", "")
        write(
            root / "README.md",
            README.format(
                slug=slug,
                short=short,
                docs_path=repo["docs_path"],
                org=ORG,
                hub_site=HUB_SITE,
                default_branch=repo["default_branch"],
                pages_url=pages_url,
                generated=GENERATED,
                docs_url=f"{ORG}/{slug}/blob/{repo['default_branch']}/README.md#documentation",
            ),
        )
        count += 5
        print(f"  {slug}/  -> 5 files")
    print(f"total: {count} files in {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
