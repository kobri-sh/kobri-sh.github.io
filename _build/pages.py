#!/usr/bin/env python3
"""Writes the website's pages, in English (top folder) and Arabic (ar/).

    python3 _build/pages.py

Change the words in texts.py, not in the generated .html files. GitHub Pages
does not publish folders that start with "_", so this one stays off the site.
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from texts import EMAIL, T  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# The site's address, with the / at the end.
SITE = "https://kobri-sh.github.io/"
# Fill these in once they exist; until then the page says "coming soon".
PLAY = ""       # https://play.google.com/store/apps/details?id=app.kobrish
# The release the download buttons point at: its tag on GitHub. Change it after
# each release (the files must be there first); empty hides the downloads.
RELEASE = "v1.0.0-beta-3"
# The Mac build can come later than the others: until then the release its button points at, else empty.
MAC_RELEASE = "v1.0.0-beta-1"
REPO = "https://github.com/kobri-sh/kobrish"


def release():
    """The release's name and its files' addresses, named as scripts/build.sh does."""
    m = re.fullmatch(r"v([0-9.]+)-(b|beta-)([0-9]+)", RELEASE)
    if not m:
        sys.exit("RELEASE is not a release tag: " + RELEASE)
    version, kind, build = m.groups()
    beta = kind == "beta-"
    pkg = version + ("-beta-" if beta else "-") + build  # of the .deb and .rpm
    files = dict(windows="kobrish-%s-windows-setup.exe" % RELEASE,
                 deb="kobrish_%s_amd64.deb" % pkg,
                 rpm="kobrish-%s.x86_64.rpm" % pkg,
                 tar="kobrish-%s-linux-amd64.tar.gz" % RELEASE,
                 macos="kobrish-%s-macos.dmg" % RELEASE)
    urls = {k: "%s/releases/download/%s/%s" % (REPO, RELEASE, f) for k, f in files.items()}
    if MAC_RELEASE:
        urls["macos"] = urls["macos"].replace(RELEASE, MAC_RELEASE)
    return version + (" Beta-" + build if beta else ""), urls

STYLE = """
    :root {
      --teal: #16998a;
      --teal-dark: #0e5f55;
      --paper: #ffffff;
      --edge: #d5e3e0;
      --ink: #22312f;
      --soft: #52635f;
      --folder: #ffd24d;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: "Noto Sans", "Segoe UI", system-ui, -apple-system, Roboto, sans-serif;
      color: var(--ink);
      background: #eef3f2 linear-gradient(#2fb5a3 0, var(--teal) 260px, var(--teal-dark) 560px, #eef3f2 560px) no-repeat;
      min-height: 100vh;
      line-height: 1.65;
    }
    body:lang(ar) { font-family: "Noto Sans Arabic", "Segoe UI", Tahoma, system-ui, sans-serif; line-height: 1.8; }
    main { max-width: 860px; margin: 0 auto; padding: 20px 16px 40px; }
    a { color: var(--teal-dark); }
    a:focus-visible { outline: 3px solid var(--folder); outline-offset: 3px; }
    nav.langs { display: flex; justify-content: center; gap: 6px; margin: 0 0 18px; }
    nav.langs a {
      padding: 4px 14px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.16);
      color: #fff;
      text-decoration: none;
      font-size: 0.95rem;
    }
    nav.langs a[aria-current] { background: #fff; color: var(--teal-dark); font-weight: bold; }
    header { text-align: center; color: #fff; }
    header img.logo { width: 120px; height: 120px; filter: drop-shadow(0 8px 14px rgba(0, 40, 35, 0.35)); }
    h1 { margin: 8px 0 0; font-size: 2.7rem; line-height: 1.2; }
    .tagline { margin: 6px 0 18px; font-size: 1.2rem; }
    .get { margin: 0 0 26px; }
    .soon {
      display: inline-block;
      padding: 9px 22px;
      border-radius: 999px;
      background: var(--folder);
      color: #2d2a12;
      font-weight: bold;
    }
    .card {
      background: var(--paper);
      border: 1px solid var(--edge);
      border-radius: 20px;
      box-shadow: 0 8px 24px rgba(10, 60, 52, 0.10);
      padding: 24px;
      margin: 0 0 22px;
    }
    .shot { display: block; width: 100%; height: auto; border: 1px solid var(--edge); border-radius: 12px; }
    .banner { margin-bottom: 18px; }
    h2 { margin: 0 0 14px; font-size: 1.35rem; }
    p { margin: 0 0 12px; }
    ul.features { list-style: none; padding: 0; margin: 0; }
    ul.features li { position: relative; padding: 0 0 10px; padding-inline-start: 30px; }
    ul.features li::before {
      content: "";
      position: absolute;
      inset-inline-start: 2px;
      top: 0.55em;
      width: 16px;
      height: 12px;
      border-radius: 3px;
      background: var(--folder);
      box-shadow: inset 0 3px 0 #efb02a;
    }
    .shots { display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; }
    .phones { max-width: 560px; margin: 0 auto; }
    .phones .shot { border-radius: 20px; }
    .links { text-align: center; }
    ul.systems { list-style: none; padding: 0; margin: 0 0 14px; }
    ul.systems li {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      padding: 12px 0;
      border-top: 1px solid var(--edge);
    }
    ul.systems strong { display: block; }
    ul.systems span { color: var(--soft); font-size: 0.95rem; }
    ul.systems .button { margin: 0; flex: none; }
    code { direction: ltr; unicode-bidi: isolate; font-family: ui-monospace, "Noto Sans Mono", Consolas, monospace; }
    .small { color: var(--soft); font-size: 0.92rem; }
    .small a { color: var(--teal-dark); }
    .button {
      display: inline-block;
      margin: 6px;
      padding: 11px 26px;
      border-radius: 999px;
      border: 2px solid var(--teal-dark);
      background: var(--teal-dark);
      color: #fff;
      font-weight: bold;
      text-decoration: none;
    }
    .button:hover { background: #0a4a42; }
    .button.light { background: #fff; color: var(--teal-dark); }
    .button.light:hover { background: #e6f4f1; }
    footer { text-align: center; color: var(--soft); font-size: 0.9rem; }
    footer p { margin: 0 0 4px; }
    @media (max-width: 600px) {
      h1 { font-size: 2.2rem; }
      .card { padding: 18px 16px; }
      .computers { grid-template-columns: 1fr; }
      .phones { gap: 10px; }
      .phones .shot { border-radius: 12px; }
    }
"""

POLICY_STYLE = """
    body {
      font-family: "Noto Sans", "Segoe UI", system-ui, -apple-system, Roboto, Arial, sans-serif;
      max-width: 800px;
      margin: 32px auto;
      padding: 0 20px;
      line-height: 1.7;
      color: #2b3836;
      background: #fff;
    }
    body:lang(ar) { font-family: "Noto Sans Arabic", "Segoe UI", Tahoma, Arial, sans-serif; line-height: 1.85; }
    h1, h2, a { color: #0e5f55; }
    h1 { line-height: 1.3; }
    h2 { margin-top: 1.8em; font-size: 1.25rem; }
    li { margin-bottom: 6px; }
    .home { display: inline-flex; align-items: center; gap: 10px; font-weight: bold; text-decoration: none; }
    .home img { width: 40px; height: 40px; }
    nav.langs { margin: 12px 0 0; display: flex; gap: 14px; font-size: 0.95rem; }
    nav.langs a[aria-current] { font-weight: bold; text-decoration: none; }
    .date { color: #52635f; }
    .note { background: #e6f4f1; border-radius: 10px; padding: 12px 16px; }
    footer { margin-top: 40px; border-top: 1px solid #d5e3e0; padding-top: 18px; color: #52635f; }
"""


def a(s):
    return html.escape(s, quote=True)


def prefix(code):
    """The way from a language's folder to the site's root."""
    return "" if code == "en" else "../"


def page_url(code, page):
    return SITE + ("" if code == "en" else code + "/") + ("" if page == "index.html" else page)


def head(code, page, title, desc, style):
    up = prefix(code)
    out = ['<!DOCTYPE html>',
           '<html lang="%s"%s>' % (code, ' dir="rtl"' if code == "ar" else ""),
           '<head>',
           '  <meta charset="UTF-8">',
           '  <meta name="viewport" content="width=device-width, initial-scale=1.0">',
           '  <title>%s</title>' % a(title)]
    if desc:
        out += ['  <meta name="description" content="%s">' % a(desc),
                '  <meta property="og:title" content="KobriSH">',
                '  <meta property="og:description" content="%s">' % a(desc),
                '  <meta property="og:image" content="%simages/%sdesktop.jpg">' % (SITE, "" if code == "en" else code + "/")]
    for c in T:
        out.append('  <link rel="alternate" hreflang="%s" href="%s">' % (c, page_url(c, page)))
    out += ['  <link rel="alternate" hreflang="x-default" href="%s">' % page_url("en", page),
            '  <link rel="icon" type="image/png" href="%simages/favicon.png">' % up,
            '  <style>' + style.rstrip(), '  </style>', '</head>', '<body>']
    return out


def langs_nav(code, page):
    out = ['<nav class="langs" aria-label="%s">' % a(T[code]["langlabel"])]
    for c in T:
        href = prefix(code) + ("" if c == "en" else c + "/") + page
        cur = ' aria-current="page"' if c == code else ""
        out.append('  <a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (href, c, c, cur, T[c]["name"]))
    return out + ['</nav>']


def index(code):
    t, up = T[code], prefix(code)
    img = up + "images/" + ("" if code == "en" else code + "/")

    def shot(name, alt, w, h, cls="shot", lazy=True):
        return '<img class="%s" src="%s%s.jpg" alt="%s" width="%d" height="%d"%s>' % (
            cls, img, name, a(alt), w, h, ' loading="lazy"' if lazy else "")

    get = ['<a class="button light" href="%s">%s</a>' % (PLAY, t["getit"]) if PLAY
           else '<span class="soon">%s</span>' % t["soon"]]
    downloads = []
    if RELEASE:
        get.append('<a class="button light" href="#download">%s</a>' % t["download"])
        name, files = release()
        downloads = ['<section class="card" id="download">',
                     '  <h2>%s</h2>' % t["dltitle"],
                     '  <p>%s</p>' % t["dlversion"] % name,
                     '  <ul class="systems">']
        for key, system, how in t["systems"]:
            downloads.append('    <li><div><strong>%s</strong> <span>%s</span></div> '
                             '<a class="button" href="%s" aria-label="%s">%s</a></li>' % (
                                 system, how, files[key], a(t["dlbutton"] + ": " + system), t["dlbutton"]))
        downloads += ['  </ul>',
                      '  <p class="small">%s</p>' % t["dlwarning"],
                      '  <p class="small"><a href="%s/releases">%s</a></p>' % (REPO, t["dlall"]),
                      '</section>', '']

    out = head(code, "index.html", t["title"], t["desc"], STYLE) + ['<main>'] + langs_nav(code, "index.html")
    out += ['<header>',
            '  <img class="logo" src="%simages/logo.png" alt="" width="256" height="256">' % up,
            '  <h1>KobriSH</h1>',
            '  <p class="tagline">%s</p>' % t["tagline"],
            '  <p class="get">%s</p>' % " ".join(get),
            '</header>', '',
            '<section class="card">',
            '  ' + shot("desktop", t["banneralt"], 1440, 900, "shot banner", False),
            '  <p>%s</p>' % t["intro"],
            '  <ul class="features">']
    out += ['    <li><strong>%s</strong> %s</li>' % f for f in t["features"]]
    out += ['  </ul>', '</section>', '',
            '<section class="card">',
            '  <h2>%s</h2>' % t["phone"],
            '  <div class="shots phones">',
            '    ' + shot("phone-files", t["phonealts"][0], 600, 1290),
            '    ' + shot("phone-terminal", t["phonealts"][1], 600, 1290),
            '  </div>', '</section>', '',
            '<section class="card">',
            '  <h2>%s</h2>' % t["computer"],
            '  <div class="shots computers">',
            '    ' + shot("home", t["computeralts"][0], 1280, 800),
            '    ' + shot("terminal", t["computeralts"][1], 1280, 800),
            '  </div>', '</section>', '']
    out += downloads
    out += ['<section class="card links">',
            '  <h2>%s</h2>' % t["knowtitle"],
            '  <p>%s</p>' % t["know"],
            '  <a class="button" href="privacy-policy.html">%s</a>' % t["privacy"],
            '  <a class="button light" href="mailto:%s">%s</a>' % (EMAIL, t["contact"]),
            '</section>', '',
            '<footer>',
            '  <p>&copy; 2026 KobriSH</p>',
            '  <p>%s</p>' % t["marks"],
            '</footer>', '</main>', '</body>', '</html>', '']
    return "\n".join(out)


def policy(code):
    t, up = T[code], prefix(code)
    p = t["policy"]
    out = head(code, "privacy-policy.html", p["title"], None, POLICY_STYLE)
    out += ['<a class="home" href="index.html"><img src="%simages/logo.png" alt="">KobriSH</a>' % up]
    out += langs_nav(code, "privacy-policy.html")
    out += ['', '<h1>%s</h1>' % p["h1"], '<p class="date">%s</p>' % p["date"], '<p class="note">%s</p>' % p["short"], '']
    for title, *blocks in p["sections"]:
        out.append('<h2>%s</h2>' % title)
        for block in blocks:
            if isinstance(block, list):
                out += ['<ul>'] + ['  <li>%s</li>' % li for li in block] + ['</ul>']
            elif block == "@contact":
                out.append('<p><strong>%s</strong> <a href="mailto:%s"><bdi>%s</bdi></a></p>' % (p["email"], EMAIL, EMAIL))
            else:
                out.append('<p>%s</p>' % block)
        out.append('')
    out += ['<footer>&copy; 2026 KobriSH</footer>', '</body>', '</html>', '']
    return "\n".join(out)


def main():
    for code in T:
        d = ROOT if code == "en" else os.path.join(ROOT, code)
        os.makedirs(d, exist_ok=True)
        for name, page in (("index.html", index), ("privacy-policy.html", policy)):
            with open(os.path.join(d, name), "w", encoding="utf-8") as f:
                f.write(page(code))
            print("wrote", os.path.relpath(os.path.join(d, name), ROOT))


if __name__ == "__main__":
    main()
