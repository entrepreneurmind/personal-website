#!/usr/bin/env python3
"""Generator fuer den Blog "Vorteil mit AI" (Spec: specs/blog.md).

Liest source/blog/<lang>/*.md, schreibt nach output/site:
  blog/index.html, blog/<slug>/index.html, en/blog/..., sitemap.xml
Ein Lauf ist idempotent. Keine Abhaengigkeiten ausser der Standardbibliothek.
"""
from __future__ import annotations

import html
import json
import math
import pathlib
import re
import sys

PROJ = pathlib.Path(__file__).resolve().parents[1]


def _arg(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


# Im AgentOS: Quellen unter source/blog, Ausgabe nach output/site.
# In der GitHub Action (Branch blog-source): --src und --site zeigen auf die Arbeitskopie.
SRC = pathlib.Path(_arg("--src", PROJ / "source/blog"))
SITE = pathlib.Path(_arg("--site", PROJ / "output/site"))
PROD = "--prod" in sys.argv          # ohne DEV-ONLY-Block (noindex), fuer main
TODAY = _arg("--today")              # YYYY-MM-DD: nur Artikel mit release <= TODAY
ASSETS_FROM = _arg("--assets-from")  # Ordner mit allen Blog-Assets, kopiert nur Erschienenes
BASE = "https://yannik-hauser.com"
AUTHOR = "Yannik Hauser"

T = {
    "de": {
        "blog": "Vorteil mit AI", "home": "/", "blog_url": "/blog/", "other": "en",
        "lede": "Wie ich KI und Agenten im Alltag einsetze: was funktioniert, was nicht, und was ich daraus mitnehme. Ein Erfahrungsbericht in Artikeln.",
        "all": "Alle", "read": "Min. Lesezeit", "filter": "Nach Rubrik filtern",
        "rubrics": {"agentos": "AgentOS", "alltag": "KI im Alltag", "unternehmen": "KI im Unternehmen", "start": "Über mich"},
        "skip": "Zum Inhalt springen", "nav_home": "Startseite", "nav_offer": "Angebot", "nav_about": "Über mich",
        "talk": "Gespräch", "talk_subject": "KI-Sparring%20Gespr%C3%A4ch", "lang_label": "EN",
        "sources_h": "Ursprünglich auf LinkedIn",
        "sources_p": "Dieser Artikel ist aus diesen Beiträgen entstanden und für den Blog ausgebaut:",
        "post": "Beitrag vom", "more": "Weitere Artikel", "back": "Alle Artikel",
        "author_h": "Über den Autor",
        "author_p": "Ich bin Yannik Hauser, AI Consultant bei atrete und im erweiterten Vorstand von SwissAI. Hier schreibe ich auf, wie ich selbst mit KI und Agenten arbeite. Wenn du das für dein eigenes Business angehen willst, schau dir das KI-Sparring an.",
        "author_cta": "Zum KI-Sparring", "offer": "/#pakete",
        "theme": "Zwischen hellem und dunklem Design wechseln", "theme_t": "Design wechseln",
        "nav_aria": "Hauptnavigation", "footer_aria": "Weitere Links", "other_name": "English",
        "date_fmt": lambda d: f"{int(d[8:10])}. {['Januar','Februar','März','April','Mai','Juni','Juli','August','September','Oktober','November','Dezember'][int(d[5:7])-1]} {d[:4]}",
        "title_suffix": "Blog von Yannik Hauser", "brand_aria": "Yannik Hauser, Startseite",
        "visual_alt": "Titelvisual", "locale": "de_CH",
    },
    "en": {
        "blog": "AI Advantage", "home": "/en/", "blog_url": "/en/blog/", "other": "de",
        "lede": "How I use AI and agents day to day: what works, what doesn't, and what I take away from it. A field report in articles.",
        "all": "All", "read": "min read", "filter": "Filter by topic",
        "rubrics": {"agentos": "AgentOS", "alltag": "AI in everyday work", "unternehmen": "AI in business", "start": "About me"},
        "skip": "Skip to content", "nav_home": "Home", "nav_offer": "Offer", "nav_about": "About me",
        "talk": "Let's talk", "talk_subject": "AI%20sparring%20call", "lang_label": "DE",
        "sources_h": "Originally on LinkedIn",
        "sources_p": "This article grew out of these posts and was expanded for the blog:",
        "post": "Post from", "more": "More articles", "back": "All articles",
        "author_h": "About the author",
        "author_p": "I'm Yannik Hauser, AI consultant at atrete and member of the extended board of SwissAI. This is where I write down how I work with AI and agents myself. If you want to tackle this for your own business, have a look at the AI sparring.",
        "author_cta": "See the AI sparring", "offer": "/en/#packages",
        "theme": "Switch between light and dark design", "theme_t": "Switch design",
        "nav_aria": "Main navigation", "footer_aria": "More links", "other_name": "Deutsch",
        "date_fmt": lambda d: f"{['January','February','March','April','May','June','July','August','September','October','November','December'][int(d[5:7])-1]} {int(d[8:10])}, {d[:4]}",
        "title_suffix": "Blog by Yannik Hauser", "brand_aria": "Yannik Hauser, home",
        "visual_alt": "Title visual", "locale": "en_US",
    },
}
RUBRIC_ORDER = ["agentos", "alltag", "unternehmen"]


# ------------------------------------------------------------------ Quellen
def parse(path: pathlib.Path) -> dict:
    raw = path.read_text()
    m = re.match(r"---\n(.*?)\n---\n(.*)", raw, re.S)
    if not m:
        raise SystemExit(f"Front Matter fehlt: {path}")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.split("  #")[0].strip()
    meta["nr"] = int(meta["nr"])
    meta["body"] = m.group(2).strip()
    meta["sources"] = [s.strip().split() for s in meta.get("sources", "").split(",") if s.strip()]
    meta["words"] = len(re.findall(r"\w+", meta["body"]))
    meta["minutes"] = max(2, math.ceil(meta["words"] / 200))
    meta["file"] = path
    return meta


def load() -> dict[str, list[dict]]:
    arts = {}
    for lang in ("de", "en"):
        arts[lang] = sorted((parse(p) for p in (SRC / lang).glob("*.md")), key=lambda a: a["nr"])
    return arts


# ------------------------------------------------------------------ Markdown-Teilset
BUILT: set[str] | None = None  # im Batch-Modus: URLs der gebauten Artikel


def _link(m):
    text, url = m.group(1), m.group(2)
    if BUILT is not None and re.match(r"^/(en/)?blog/[^/]+/$", url) and url not in BUILT:
        return text  # Ziel-Artikel noch nicht veroeffentlicht: Link erst mit seinem Batch
    return f'<a href="{url}"' + (' rel="noopener" target="_blank"' if url.startswith("http") else "") + f">{text}</a>"


def inline(s: str) -> str:
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", _link, s)
    return re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", s)


def _unused_inline(s: str) -> str:
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{m.group(2)}"' + (' rel="noopener" target="_blank"' if m.group(2).startswith("http") else "") + f">{m.group(1)}</a>", s)
    s = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", s)
    return s


def md(body: str, slug: str, lang: str) -> str:
    out, para, lst, ltype = [], [], [], None
    def flush():
        nonlocal para, lst, ltype
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para = []
        if lst:
            out.append(f"<{ltype}>" + "".join(f"<li>{inline(i)}</li>" for i in lst) + f"</{ltype}>")
            lst, ltype = [], None
    for line in body.splitlines():
        s = line.rstrip()
        if not s.strip():
            flush(); continue
        img = re.match(r'!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)$', s.strip())
        if img:
            flush()
            alt, name, cap = img.groups()
            src = f"/assets/blog/{slug}/{name}-{lang}.webp"
            out.append(f'<figure class="blog-figure"><img src="{src}" alt="{html.escape(alt)}" width="1600" height="900" loading="lazy" decoding="async">'
                       + (f"<figcaption>{inline(cap)}</figcaption>" if cap else "") + "</figure>")
            continue
        if s.startswith("### "):
            flush(); out.append(f"<h3>{inline(s[4:])}</h3>"); continue
        if s.startswith("## "):
            flush(); out.append(f"<h2>{inline(s[3:])}</h2>"); continue
        if s.startswith("> "):
            flush(); out.append(f"<blockquote><p>{inline(s[2:])}</p></blockquote>"); continue
        m = re.match(r"^(-|\d+\.)\s+(.*)", s)
        if m:
            t = "ol" if m.group(1)[0].isdigit() else "ul"
            if para:
                out.append(f"<p>{inline(' '.join(para))}</p>"); para = []
            if ltype and ltype != t:
                flush()
            ltype = t
            lst.append(m.group(2)); continue
        if lst and line.startswith("  "):
            lst[-1] += " " + s.strip(); continue
        if lst:
            flush()
        para.append(s.strip())
    flush()
    return "\n".join(out)


# ------------------------------------------------------------------ Seitenbausteine
def e(s: str) -> str:
    return html.escape(s, quote=True)


def url_of(a: dict, lang: str) -> str:
    return f"{T[lang]['blog_url']}{a['slug']}/"


DEVONLY = "" if PROD else """  <!-- DEV-ONLY-START: beim Merge nach main entfernen. Grund: Entwurf auf dev.yannik-hauser.com -->
  <meta name="robots" content="noindex,nofollow">
  <!-- DEV-ONLY-END -->
"""


def head(lang, title, desc, path, alt_path, og_img, kind, jsonld):
    t = T[lang]
    other = t["other"]
    hreflang = (f'<link rel="alternate" hreflang="{lang}" href="{BASE}{path}">\n'
                f'  <link rel="alternate" hreflang="{other}" href="{BASE}{alt_path}">\n'
                f'  <link rel="alternate" hreflang="x-default" href="{BASE}{path if lang == "de" else alt_path}">')
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <link rel="canonical" href="{BASE}{path}">
  {hreflang}
{DEVONLY}  <meta property="og:type" content="{kind}">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:url" content="{BASE}{path}">
  <meta property="og:image" content="{BASE}{og_img}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:locale" content="{t['locale']}">
  <meta property="og:site_name" content="Yannik Hauser">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Space+Grotesk:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap">
  <link rel="stylesheet" href="/styles.css">
  <script>
  (function(){{var d=document.documentElement,K='yh-site-theme';
  d.classList.add('js');if(!matchMedia('(prefers-reduced-motion: reduce)').matches)d.classList.add('motion');
  try{{var t=localStorage.getItem(K);if(t==='dark'||t==='light')d.dataset.theme=t}}catch(e){{}}
  function sync(){{var dark=d.dataset.theme==='dark';document.querySelectorAll('.theme-toggle').forEach(function(b){{b.setAttribute('aria-pressed',dark)}})}}
  document.addEventListener('DOMContentLoaded',sync);
  document.addEventListener('click',function(e){{var b=e.target.closest&&e.target.closest('.theme-toggle');if(!b)return;d.dataset.theme=d.dataset.theme==='dark'?'light':'dark';try{{localStorage.setItem(K,d.dataset.theme)}}catch(err){{}}sync()}});
  }})();
  </script>
  <script src="/site.js" defer></script>
  <script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>
</head>"""


def nav(lang, alt_path):
    t = T[lang]
    return f"""<body class="blog-page">
  <a class="skip" href="#inhalt">{t['skip']}</a>
  <header class="site-nav">
    <div class="wrap nav-pill">
      <a class="brand" href="{t['home']}" aria-label="{t['brand_aria']}"><span class="mono-tile"><img src="/assets/brand/mono-white.png" alt="" width="20" height="22"></span><span class="brand-name">Yannik Hauser</span></a>
      <nav class="nav-links" aria-label="{t['nav_aria']}">
        <a href="{t['home']}">{t['nav_home']}</a><a href="{t['offer']}">{t['nav_offer']}</a><a href="{t['blog_url']}" aria-current="page">Blog</a>
      </nav>
      <div class="nav-actions">
        <a class="lang" href="{alt_path}" lang="{t['other']}" hreflang="{t['other']}">{t['lang_label']}</a>
        <button class="theme-toggle" type="button" aria-pressed="false" aria-label="{t['theme']}" title="{t['theme_t']}"><svg viewBox="0 0 20 20" width="15" height="15" aria-hidden="true" focusable="false"><circle cx="10" cy="10" r="8.2" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M10 1.8a8.2 8.2 0 0 1 0 16.4z" fill="currentColor"/></svg></button>
        <a class="button primary small nav-cta" href="mailto:kontakt@yannik-hauser.com?subject={t['talk_subject']}">{t['talk']}</a>
      </div>
    </div>
  </header>
"""


def footer(lang, alt_path):
    t = T[lang]
    return f"""  <footer class="site-footer">
    <div class="wrap footer-grid">
      <span>© 2026 Yannik Hauser</span>
      <span class="tagline">Explore. Build. Share.</span>
      <nav class="footer-links" aria-label="{t['footer_aria']}">
        <a href="{t['blog_url']}">Blog</a>
        <a href="https://www.linkedin.com/in/yannikhauser" rel="me noopener" target="_blank">LinkedIn</a>
        <a href="https://open.spotify.com/show/2ludnaOLildGs1G5aaHVor" rel="noopener" target="_blank">Podcast</a>
        <a href="{alt_path}" lang="{t['other']}" hreflang="{t['other']}">{t['other_name']}</a>
      </nav>
    </div>
  </footer>
</body>
</html>
"""


def card(a, lang, h="h2"):
    t = T[lang]
    rub = t["rubrics"][a["rubric"]]
    return f"""      <article class="post-card" data-rubric="{a['rubric']}">
        <a class="post-card-link" href="{url_of(a, lang)}">
          <span class="post-card-media"><img src="/assets/blog/{a['slug_de']}/title-{lang}.webp" alt="" width="1600" height="900" loading="lazy" decoding="async"></span>
          <span class="post-card-body">
            <span class="post-card-meta"><span class="rubric">{rub}</span><span>{a['minutes']} {t['read']}</span></span>
            <{h} class="post-card-title">{e(a['title'])}</{h}>
            <span class="post-card-desc">{e(a['description'])}</span>
          </span>
        </a>
      </article>"""


# ------------------------------------------------------------------ Seiten
def build_index(lang, arts):
    t = T[lang]
    path, alt = t["blog_url"], T[t["other"]]["blog_url"]
    title = f"{t['blog']} | {t['title_suffix']}"
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": t["blog"], "url": BASE + path, "inLanguage": lang,
          "author": {"@type": "Person", "name": AUTHOR, "url": BASE + t["home"]},
          "blogPost": [{"@type": "BlogPosting", "headline": a["title"], "url": BASE + url_of(a, lang)} for a in arts]}
    start = [a for a in arts if a["rubric"] == "start"]
    rest = sorted((a for a in arts if a["rubric"] != "start"), key=lambda a: a["date"], reverse=True)
    chips = "".join(f'<button type="button" class="filter-chip" data-filter="{r}" aria-pressed="false">{t["rubrics"][r]}</button>' for r in RUBRIC_ORDER)
    cards = "\n".join(card(a, lang) for a in start + rest)
    page = head(lang, title, t["lede"], path, alt, f"/assets/blog/uebersicht/og-{lang}.jpg", "website", ld) + nav(lang, alt) + f"""
  <main id="inhalt" class="blog-main">
    <section class="blog-hero">
      <div class="wrap">
        <p class="eyebrow">Blog</p>
        <h1 class="display blog-title">{t['blog']}</h1>
        <p class="lede">{t['lede']}</p>
        <div class="blog-filter" role="group" aria-label="{t['filter']}">
          <button type="button" class="filter-chip" data-filter="all" aria-pressed="true">{t['all']}</button>{chips}
        </div>
      </div>
    </section>
    <section class="wrap post-grid" aria-live="polite">
{cards}
    </section>
  </main>
""" + footer(lang, alt)
    out = SITE / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page)


def build_article(a, lang, arts, pair):
    t = T[lang]
    path = url_of(a, lang)
    alt = url_of(pair, t["other"])
    slug = a["slug_de"]
    rub = t["rubrics"][a["rubric"]]
    title = f"{a['title']} | {t['blog']}"
    ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["title"], "description": a["description"],
          "inLanguage": lang, "datePublished": a["date"], "dateModified": a["date"],
          "image": BASE + f"/assets/blog/{slug}/og-{lang}.jpg", "url": BASE + path, "mainEntityOfPage": BASE + path,
          "author": {"@type": "Person", "name": AUTHOR, "url": BASE + t["home"], "sameAs": ["https://www.linkedin.com/in/yannikhauser"]},
          "isPartOf": {"@type": "Blog", "name": t["blog"], "url": BASE + t["blog_url"]},
          "articleSection": rub, "wordCount": a["words"]}
    sources = "".join(
        f'<li><a href="https://www.linkedin.com/feed/update/urn:li:activity:{aid}/" rel="noopener" target="_blank">{t["post"]} {t["date_fmt"](d)}</a></li>'
        for d, aid in a["sources"])
    same = [x for x in arts if x["rubric"] == a["rubric"] and x["nr"] != a["nr"]]
    others = [x for x in arts if x["rubric"] != a["rubric"] and x["nr"] != a["nr"]]
    idx = [x["nr"] for x in arts].index(a["nr"])
    more = (same[idx % max(1, len(same)):] + same[:idx % max(1, len(same))])[:2] + others[idx % len(others):][:1]
    if len(more) < 3:
        more += [x for x in others if x not in more][: 3 - len(more)]
    more_html = "\n".join(card(x, lang, "h3") for x in more[:3])
    body = md(a["body"], slug, lang)
    page = head(lang, title, a["description"], path, alt, f"/assets/blog/{slug}/og-{lang}.jpg", "article", ld) + nav(lang, alt) + f"""
  <main id="inhalt" class="blog-main">
    <article class="post">
      <header class="wrap post-head">
        <a class="post-back" href="{t['blog_url']}">← {t['back']}</a>
        <p class="eyebrow">{rub}</p>
        <h1 class="post-title">{e(a['title'])}</h1>
        <p class="lede">{e(a['description'])}</p>
        <p class="post-meta"><span>{AUTHOR}</span><span><time datetime="{a['date']}">{t['date_fmt'](a['date'])}</time></span><span>{a['minutes']} {t['read']}</span></p>
      </header>
      <figure class="wrap blog-figure post-visual"><img src="/assets/blog/{slug}/title-{lang}.webp" alt="{t['visual_alt']}: {e(a['title'])}" width="1600" height="900" fetchpriority="high"></figure>
      <div class="wrap post-body">
{body}
      </div>
      <footer class="wrap post-foot">
        <section class="post-sources">
          <h2>{t['sources_h']}</h2>
          <p>{t['sources_p']}</p>
          <ul>{sources}</ul>
        </section>
        <section class="post-author">
          <img src="/assets/portrait-card.jpg" alt="" width="96" height="120" loading="lazy">
          <div>
            <h2>{t['author_h']}</h2>
            <p>{t['author_p']}</p>
            <a class="button primary small" href="{t['offer']}">{t['author_cta']} <span class="arrow" aria-hidden="true">↗</span></a>
          </div>
        </section>
      </footer>
    </article>
    <section class="wrap post-more">
      <h2 class="post-more-title">{t['more']}</h2>
      <div class="post-grid">
{more_html}
      </div>
    </section>
  </main>
""" + footer(lang, alt)
    out = SITE / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page)


def build_sitemap(arts):
    urls = [("/", "/en/"), ("/blog/", "/en/blog/")]
    by_nr = {a["nr"]: a for a in arts["en"]}
    for a in arts["de"]:
        urls.append((url_of(a, "de"), url_of(by_nr[a["nr"]], "en")))
    rows = []
    for de, en in urls:
        for loc in (de, en):
            rows.append(f"""  <url>
    <loc>{BASE}{loc}</loc>
    <xhtml:link rel="alternate" hreflang="de" href="{BASE}{de}"/>
    <xhtml:link rel="alternate" hreflang="en" href="{BASE}{en}"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}{de}"/>
  </url>""")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")


def main():
    arts = load()
    de_by = {a["nr"]: a for a in arts["de"]}
    en_by = {a["nr"]: a for a in arts["en"]}
    missing = sorted(set(de_by) ^ set(en_by))
    if missing:
        print(f"Nicht gebaut, Pendant fehlt noch: {missing}")
    both = set(de_by) & set(en_by)
    # Batch-Auswahl: --upto N baut nur Artikel bis Nummer N (plus "Über mich"), fuer Pushes in Fuenferschritten
    if "--upto" in sys.argv:
        upto = int(sys.argv[sys.argv.index("--upto") + 1])
        both = {n for n in both if n <= upto or de_by[n]["rubric"] == "start"}
    if TODAY:
        both = {n for n in both if de_by[n]["release"] <= TODAY}
    arts = {l: [a for a in arts[l] if a["nr"] in both] for l in arts}
    de_by = {n: a for n, a in de_by.items() if n in both}
    en_by = {n: a for n, a in en_by.items() if n in both}
    if ASSETS_FROM:
        import shutil
        for slug in ["uebersicht"] + [de_by[n]["slug"] for n in both]:
            src = pathlib.Path(ASSETS_FROM) / slug
            dst = SITE / "assets/blog" / slug
            if src.is_dir():
                shutil.copytree(src, dst, dirs_exist_ok=True)
    for lang in ("de", "en"):
        for a in arts[lang]:
            a["slug_de"] = de_by[a["nr"]]["slug"]
            if not (SITE / f"assets/blog/{a['slug_de']}/title-{lang}.webp").exists():
                raise SystemExit(f"Titelvisual fehlt: {a['slug_de']} [{lang}]")
    global BUILT
    if "--upto" in sys.argv or TODAY:
        BUILT = {url_of(a, l) for l in ("de", "en") for a in arts[l]}
    # Generierte Artikelordner, die nicht (mehr) gebaut werden, entfernen
    import shutil
    keep = {url_of(a, l).strip("/") for l in ("de", "en") for a in arts[l]}
    for base in (SITE / "blog", SITE / "en/blog"):
        if base.is_dir():
            for d in base.iterdir():
                rel = str(d.relative_to(SITE))
                if d.is_dir() and rel not in keep and (d / "index.html").exists():
                    shutil.rmtree(d)
    for lang in ("de", "en"):
        build_index(lang, arts[lang])
        other = en_by if lang == "de" else de_by
        for a in arts[lang]:
            build_article(a, lang, arts[lang], other[a["nr"]])
    build_sitemap(arts)
    print(f"Gebaut: {len(arts['de'])} Artikel je Sprache")


if __name__ == "__main__":
    main()
