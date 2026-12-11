"""SEO and AI-answer extras shared by the review sites.

Called from build.py. Everything here is optional at run time: if Pillow or a font
is missing, existing images in static/og/ are kept and the build still succeeds.

- Social card images (1200x630) per guide, cached in static/og/ (committed).
- "Keep reading" related-guide links at the end of every guide.
- Sitemap with real last-modified dates (guide "updated" date, page git date).
- RSS feed (/feed.xml) and /llms.txt (a plain list of guides for AI assistants).
- WebSite + Organization schema on the home page, Person schema on the author page.
"""
import datetime
import html
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).parent


def css_vars():
    css = (ROOT / "static" / "style.css").read_text()
    return dict(re.findall(r"--([a-z-]+):\s*(#[0-9A-Fa-f]{6})", css))


def _font(names, size):
    from PIL import ImageFont
    for n in names:
        for p in (ROOT / "fonts" / n, Path("/usr/share/fonts/opentype/inter") / n):
            if p.exists():
                return ImageFont.truetype(str(p), size)
    return None


def _wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def og_image(slug, title, eyebrow, site_name, domain):
    """Return the site path of the card image, creating it if missing or stale."""
    if slug != "default":
        social_images(slug, title, eyebrow, site_name, domain)
    folder = ROOT / "static" / "og"
    index_f = folder / "index.json"
    index = json.loads(index_f.read_text()) if index_f.exists() else {}
    dest = folder / f"{slug}.png"
    key = f"{title}|{eyebrow}"
    if dest.exists() and index.get(slug) == key:
        return f"/og/{slug}.png"
    try:
        from PIL import Image, ImageDraw
        v = css_vars()
        bold = _font(["Inter-Bold.otf"], 64)
        semi = _font(["Inter-SemiBold.otf", "Inter-Bold.otf"], 26)
        if not bold or not semi:
            raise RuntimeError("font missing")
        W, H, pad = 1200, 630, 80
        img = Image.new("RGB", (W, H), v.get("ground", "#F4F1EC"))
        d = ImageDraw.Draw(img)
        accent, ink, muted = v.get("eucalyptus", "#4F6F68"), v.get("ink", "#1F2A2B"), v.get("muted", "#4A5452")
        d.rectangle([0, 0, 18, H], fill=accent)
        d.text((pad, 78), eyebrow.upper(), font=semi, fill=accent)
        size = 64
        while True:
            f = _font(["Inter-Bold.otf"], size)
            lines = _wrap(d, title, f, W - 2 * pad)
            if len(lines) <= 4 or size <= 40:
                break
            size -= 4
        lines = lines[:4]
        y = 140
        for ln in lines:
            d.text((pad, y), ln, font=f, fill=ink)
            y += int(size * 1.2)
        d.line([pad, H - 120, pad + 90, H - 120], fill=accent, width=5)
        d.text((pad, H - 95), site_name, font=semi, fill=ink)
        d.text((W - pad - d.textlength(domain, font=semi), H - 95), domain, font=semi, fill=muted)
        folder.mkdir(parents=True, exist_ok=True)
        img.save(dest)
        index[slug] = key
        index_f.write_text(json.dumps(index, indent=1, sort_keys=True))
    except Exception as e:  # keep building without a new image
        print(f"  og image skipped for {slug}: {e}")
    return f"/og/{slug}.png" if dest.exists() else ""


def social_images(slug, title, eyebrow, site_name, domain):
    """Vertical images for Pinterest (1000x1500, static/pins/) and Instagram (1080x1350, static/ig/), JPEG."""
    for folder, (W, H) in (("pins", (1000, 1500)), ("ig", (1080, 1350))):
        dest = ROOT / "static" / folder / f"{slug}.jpg"
        meta = ROOT / "static" / folder / "index.json"
        index = json.loads(meta.read_text()) if meta.exists() else {}
        key = f"{title}|{eyebrow}"
        if dest.exists() and index.get(slug) == key:
            continue
        try:
            from PIL import Image, ImageDraw
            v = css_vars()
            accent, ink, muted = v.get("eucalyptus", "#4F6F68"), v.get("ink", "#1F2A2B"), v.get("muted", "#4A5452")
            ground, dark = v.get("ground", "#F4F1EC"), v.get("eucalyptus-dark", v.get("eucalyptus", "#3E5D56"))
            img = Image.new("RGB", (W, H), ground)
            d = ImageDraw.Draw(img)
            pad = 80
            semi = _font(["Inter-SemiBold.otf", "Inter-Bold.otf"], 34)
            small = _font(["Inter-SemiBold.otf", "Inter-Bold.otf"], 30)
            if not semi:
                raise RuntimeError("font missing")
            d.rectangle([0, 0, W, 22], fill=accent)
            band = 190
            size = 112
            while True:
                f = _font(["Inter-Bold.otf"], size)
                lines = _wrap(d, title, f, W - 2 * pad)
                if len(lines) * size * 1.16 <= (H - band) * 0.62 or size <= 52:
                    break
                size -= 4
            lines = lines[:8]
            block = 60 + len(lines) * int(size * 1.16) + 175
            y = max(90, (H - band - block) // 2)
            d.text((pad, y), eyebrow.upper(), font=semi, fill=accent)
            y += 70
            for ln in lines:
                d.text((pad, y), ln, font=f, fill=ink)
                y += int(size * 1.16)
            d.line([pad, y + 30, pad + 120, y + 30], fill=accent, width=6)
            d.text((pad, y + 70), "Sourced prices and specs", font=small, fill=muted)
            d.text((pad, y + 115), "Independent comparison", font=small, fill=muted)
            d.rectangle([0, H - band, W, H], fill=dark)
            d.text((pad, H - band + 52), site_name, font=semi, fill="#FFFFFF")
            d.text((pad, H - band + 102), domain, font=small, fill="#FFFFFF")
            dest.parent.mkdir(parents=True, exist_ok=True)
            img.save(dest, "JPEG", quality=88)
            index[slug] = key
            meta.write_text(json.dumps(index, indent=1, sort_keys=True))
        except Exception as e:
            print(f"  {folder} image skipped for {slug}: {e}")


def related(g, guides, hub_names, n=3):
    same = [x for x in guides if x["slug"] != g["slug"] and x.get("hub") == g.get("hub")]
    other = [x for x in guides if x["slug"] != g["slug"] and x.get("hub") != g.get("hub")]
    picks = (same + other)[:n]
    if not picks:
        return ""
    cards = "".join(
        f'<a class="guide-card" href="{x["url"]}"><p class="tag">{html.escape(hub_names.get(x.get("hub", ""), x.get("type", "Guide")))}</p>'
        f'<h3>{html.escape(x["title"])}</h3></a>' for x in picks)
    return (f'<section class="keep-reading" style="margin:48px 0 0;padding-top:28px;border-top:1px solid var(--line)">'
            f'<p class="eyebrow" style="font-size:12px">Keep reading</p><div class="row">{cards}</div></section>')


def git_date(path):
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", str(path)], cwd=ROOT,
                             capture_output=True, text=True, timeout=10).stdout.strip()
        return out or datetime.date.today().isoformat()
    except Exception:
        return datetime.date.today().isoformat()


def write_sitemap(out, site, entries):
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"<url><loc>{site}{u}</loc><lastmod>{d}</lastmod></url>" for u, d in entries]
    sm.append("</urlset>")
    (out / "sitemap.xml").write_text("\n".join(sm))


def write_rss(out, site, name, desc, guides):
    def rfc(d):
        try:
            return datetime.datetime.combine(datetime.date.fromisoformat(d), datetime.time(12)).strftime("%a, %d %b %Y %H:%M:%S -0600")
        except Exception:
            return ""
    items = "".join(
        f"<item><title>{html.escape(g['title'])}</title><link>{site}{g['url']}</link><guid>{site}{g['url']}</guid>"
        f"<pubDate>{rfc(g.get('date', ''))}</pubDate><description>{html.escape(g.get('description', ''))}</description></item>"
        for g in guides[:30])
    (out / "feed.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{html.escape(name)}</title>'
        f"<link>{site}/</link><description>{html.escape(desc)}</description><language>en-us</language>{items}</channel></rss>")


def write_llms(out, site, name, desc, guides, pages, hub_names):
    lines = [f"# {name}", "", f"> {desc}", "",
             "Independent buying guides by Raheel, researched from maker specifications, prices checked on the date shown, "
             "and owner feedback. Products are not tested in person unless a guide says so. Every guide links its sources.", ""]
    for hub, label in hub_names.items():
        hg = [g for g in guides if g.get("hub") == hub]
        if hg:
            lines.append(f"## {label}")
            lines += [f"- [{g['title']}]({site}{g['url']}): {g.get('description', '')}" for g in hg]
            lines.append("")
    if pages:
        lines.append("## Tools and site pages")
        lines += [f"- [{t}]({site}{u})" + (f": {d}" if d else "") for u, t, d in pages]
    (out / "llms.txt").write_text("\n".join(lines) + "\n")


def site_schema(site, name, desc):
    blocks = [
        {"@context": "https://schema.org", "@type": "WebSite", "name": name, "url": site + "/", "description": desc,
         "publisher": {"@type": "Organization", "name": name, "url": site + "/"}},
        {"@context": "https://schema.org", "@type": "Organization", "name": name, "url": site + "/",
         "logo": site + "/favicon.svg", "email": "hello@" + site.split("//")[1],
         "founder": {"@type": "Person", "name": "Raheel", "url": site + "/author-raheel/"}},
    ]
    return "".join(f'<script type="application/ld+json">{json.dumps(b)}</script>' for b in blocks)


def person_schema(site, name):
    b = {"@context": "https://schema.org", "@type": "ProfilePage",
         "mainEntity": {"@type": "Person", "name": "Raheel", "url": site + "/author-raheel/",
                        "worksFor": {"@type": "Organization", "name": name, "url": site + "/"}}}
    return f'<script type="application/ld+json">{json.dumps(b)}</script>'
