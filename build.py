#!/usr/bin/env python3
"""Build the Tee Room Journal static site into ./public.

Sources:
  src/pages/<slug>.html   page bodies (HTML) with a front-matter block
  src/guides/<slug>.md    articles (Markdown) with a front-matter block
  static/                 copied as-is (css, favicon, robots.txt, _redirects)

Front matter: lines of "key: value" between two "---" lines at the top.
Pages:  title, description, [path]  (index -> /, 404 -> /404.html, others -> /<slug>/)
Guides: title, description, hub (launch-monitors|simulators|room-setup|software),
        type (Buying guide|Comparison|How-to|Deals|Review), date, updated, minutes, [draft: true]

Placeholders usable in page bodies: {{guides:<hub>}} (cards for that hub, or "all"), {{latest:N}}.
Run: python3 build.py
"""
import html, json, re, shutil, datetime
from pathlib import Path
import markdown

ROOT = Path(__file__).parent
OUT = ROOT / "public"
SITE = "https://teeroomjournal.com"
GA_ID = (ROOT / "ga_id.txt").read_text().strip() if (ROOT / "ga_id.txt").exists() else ""
TEMPLATE = (ROOT / "templates" / "base.html").read_text().replace("{{ga_id}}", GA_ID)
HUB_NAMES = {"launch-monitors": "Launch monitors", "simulators": "Simulator packages", "room-setup": "Room and garage setup", "software": "Software and courses"}


def parse(path):
    text = path.read_text()
    meta = {}
    if text.startswith("---"):
        _, head, body = text.split("---", 2)
        for line in head.strip().splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
        text = body.lstrip("\n")
    return meta, text


def nice_date(s):
    try:
        return datetime.date.fromisoformat(s).strftime("%B %-d, %Y")
    except Exception:
        return s


def load_guides():
    guides = []
    for p in sorted((ROOT / "src" / "guides").glob("*.md")):
        meta, body = parse(p)
        if meta.get("draft", "").lower() == "true":
            continue
        meta["slug"] = p.stem
        meta["url"] = f"/guides/{p.stem}/"
        meta["body"] = body
        guides.append(meta)
    guides.sort(key=lambda g: g.get("updated") or g.get("date", ""), reverse=True)
    return guides


def guide_cards(items):
    if not items:
        return ('<div class="empty">Our first guides are being written now and start publishing this week. '
                'New guides arrive every day.</div>')
    out = ['<div class="row">']
    for g in items:
        mins = f'{g.get("minutes", "")} min read · ' if g.get("minutes") else ""
        out.append(
            f'<a class="guide-card" href="{g["url"]}"><p class="tag">{html.escape(g.get("type", "Guide"))}</p>'
            f'<h3>{html.escape(g["title"])}</h3><p class="meta">{mins}Updated {nice_date(g.get("updated") or g.get("date", ""))}</p></a>')
    out.append("</div>")
    return "\n".join(out)


def fill_placeholders(body, guides):
    def rep(m):
        kind, arg = m.group(1), m.group(2)
        if kind == "guides":
            items = guides if arg == "all" else [g for g in guides if g.get("hub") == arg]
            return guide_cards(items)
        if kind == "latest":
            return guide_cards(guides[: int(arg)])
        return m.group(0)
    return re.sub(r"\{\{(guides|latest):([\w-]+)\}\}", rep, body)


def render(title, description, url_path, content, og_type="website", schema=""):
    page = TEMPLATE
    for k, v in {
        "{{title}}": html.escape(title), "{{description}}": html.escape(description),
        "{{canonical}}": SITE + url_path, "{{og_type}}": og_type, "{{schema}}": schema,
        "{{year}}": str(datetime.date.today().year), "{{content}}": content,
    }.items():
        page = page.replace(k, v)
    return page


def write(url_path, text):
    if url_path.endswith(".html"):
        dest = OUT / url_path.lstrip("/")
    else:
        dest = OUT / url_path.strip("/") / "index.html" if url_path != "/" else OUT / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text)


def article_html(g):
    hub = g.get("hub", "")
    body = markdown.markdown(g["body"], extensions=["tables", "toc", "attr_list"])
    updated = nice_date(g.get("updated") or g.get("date", ""))
    crumbs = f'<a href="/">Home</a> / <a href="/{hub}/">{HUB_NAMES.get(hub, "Guides")}</a> / {html.escape(g["title"])}'
    mins = f' · {g["minutes"]} min read' if g.get("minutes") else ""
    return f"""<div class="wrap"><div class="layout"><article>
<div class="page-head" style="padding-bottom:0"><p class="crumbs">{crumbs}</p>
<h1>{html.escape(g["title"])}</h1>
<p style="margin:20px 0 0;font-size:18px;color:var(--muted)">{html.escape(g.get("description", ""))}</p></div>
<div class="byline"><span><strong>By Raheel</strong> · Updated {updated}{mins}</span><a class="link-arrow" style="font-size:13px" href="/how-we-review/">How we review</a></div>
<p class="note">We may earn a commission when you buy through links on this page, at no extra cost to you. It never decides what we recommend.</p>
<div class="prose">{body}</div>
</article>
<aside><div class="side-box"><p class="eyebrow" style="font-size:12px">Explore</p>
<p style="margin:0 0 8px"><a href="/{hub}/">More {HUB_NAMES.get(hub, "guides").lower()} guides</a></p>
<p style="margin:0 0 8px"><a href="/deals/">Current deals and codes</a></p>
<p style="margin:0"><a href="/how-we-review/">How we review</a></p></div></aside>
</div></div>"""


def article_schema(g):
    data = {"@context": "https://schema.org", "@type": "Article", "headline": g["title"],
            "description": g.get("description", ""), "author": {"@type": "Person", "name": "Raheel"},
            "publisher": {"@type": "Organization", "name": "Tee Room Journal", "url": SITE},
            "datePublished": g.get("date", ""), "dateModified": g.get("updated") or g.get("date", ""),
            "mainEntityOfPage": SITE + g["url"]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>'


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "static", OUT)
    guides = load_guides()
    urls = []
    for p in sorted((ROOT / "src" / "pages").glob("*.html")):
        meta, body = parse(p)
        slug = p.stem
        url = "/" if slug == "index" else ("/404.html" if slug == "404" else f"/{slug}/")
        content = fill_placeholders(body, guides)
        write(url, render(meta.get("title", "Tee Room Journal"), meta.get("description", ""), url, content))
        if slug != "404":
            urls.append(url)
    for g in guides:
        write(g["url"], render(f'{g["title"]} | Tee Room Journal', g.get("description", ""), g["url"],
                               article_html(g), "article", article_schema(g)))
        urls.append(g["url"])
    today = datetime.date.today().isoformat()
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"<url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>" for u in urls]
    sm.append("</urlset>")
    (OUT / "sitemap.xml").write_text("\n".join(sm))
    print(f"Built {len(urls)} pages ({len(guides)} guides) into public/")


if __name__ == "__main__":
    main()
