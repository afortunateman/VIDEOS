#!/usr/bin/env python3
"""Builds the website from src/ into the btp-website folder.

    python3 src/build.py

Writes index.html, services/index.html, services/<slug>/index.html (group pages and
service pages), 404.html, sitemap.xml and robots.txt. Edit the content in
src/content_*.py and the home page in src/home.html, never the generated files.
"""
import html, json, os, re, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from content_groups import GROUPS          # noqa: E402
from content_pages_a import PAGES_A         # noqa: E402
from content_pages_b import PAGES_B         # noqa: E402

# ---------------------------------------------------------------------------
# BEFORE GOING LIVE: set this to the real domain (no trailing slash), then rebuild.
SITE = "https://www.example.in"
# ---------------------------------------------------------------------------

FIRM = "B. Thanu Pillai & Co."
TODAY = datetime.date.today().isoformat()
PAGES = {**PAGES_A, **PAGES_B}
GROUP = {g["slug"]: g for g in GROUPS}
ARROW = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M1 8h13M9 3l5 5-5 5"/></svg>'
EXT = '<svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><path d="M3 9l6-6M4 3h5v5"/></svg>'

e = lambda s: html.escape(s, quote=True)


def items_of(g):
    return [it for _, its in g["sections"] for it in its]


# ------------------------------------------------------------------ checks --
def check():
    errs = []
    for p in PAGES.values():
        if p["group"] not in GROUP:
            errs.append("page group %s" % p["group"])
    for g in GROUPS:
        for it in items_of(g):
            if it["page"] and it["page"] not in PAGES:
                errs.append("%s/%s -> missing page %s" % (g["slug"], it["id"], it["page"]))
    for s, p in PAGES.items():
        for r in p["related"]:
            if r not in PAGES and r not in GROUP:
                errs.append("%s related -> %s" % (s, r))
    clash = set(PAGES) & set(GROUP)
    if clash:
        errs.append("slug used by both a page and a group: %s" % clash)
    if errs:
        sys.exit("Content errors:\n  " + "\n  ".join(errs))


# ------------------------------------------------------------------- urls ---
def rel(depth):
    return "../" * depth


def svc_url(depth, slug, anchor=None):
    return "%sservices/%s/%s" % (rel(depth), slug, ("#" + anchor) if anchor else "")


def item_url(depth, g, it):
    return svc_url(depth, it["page"]) if it["page"] else svc_url(depth, g["slug"], it["id"])


def ref_name(slug):
    return PAGES[slug]["name"] if slug in PAGES else GROUP[slug]["name"]


# ------------------------------------------------------------------ schema --
def firm_node(full=False):
    node = {
        "@type": "AccountingService",
        "@id": SITE + "/#firm",
        "name": FIRM,
        "foundingDate": "1977",
        "alternateName": "B Thanu Pillai and Co, Chartered Accountants",
        "description": "Firm of Chartered Accountants in Nagercoil, Kanyakumari District, Tamil Nadu, serving clients across India and NRIs abroad: audit, income tax, GST, TDS, accounting, project reports, certification and representation before tax authorities.",
        "url": SITE + "/",
        "image": SITE + "/assets/og-image.jpg",
        "telephone": "+91-4652-231306",
        "hasMap": "https://www.google.com/maps/search/?api=1&query=B.+Thanu+Pillai+%26+Co.%2C+Chartered+Accountants%2C+Nagercoil",
        "email": "akulathooran@yahoo.co.in",
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
            "opens": "10:00", "closes": "18:00"}],
        "address": {"@type": "PostalAddress",
            "streetAddress": "18 (Upstairs), Malik Mahal, North Car Street, Opp. Dr. Natesan Hospital, Near Head Post Office",
            "addressLocality": "Nagercoil", "addressRegion": "Tamil Nadu", "postalCode": "629001", "addressCountry": "IN"},
        "areaServed": [{"@type": "City", "name": "Nagercoil"}, {"@type": "AdministrativeArea", "name": "Kanyakumari District"},
            {"@type": "City", "name": "Marthandam"}, {"@type": "City", "name": "Thuckalay"}, {"@type": "City", "name": "Colachel"},
            {"@type": "City", "name": "Kuzhithurai"}, {"@type": "State", "name": "Tamil Nadu"}, {"@type": "Country", "name": "India"}],
        "employee": [
            {"@type": "Person", "name": "A. Kulathooran Pillai", "jobTitle": "Partner", "honorificPrefix": "CA.", "honorificSuffix": "FCA"},
            {"@type": "Person", "name": "Padhmanabhan Ramesh", "jobTitle": "Partner", "honorificPrefix": "CA.", "honorificSuffix": "FCA"}],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Services", "itemListElement": [
            {"@type": "OfferCatalog", "name": g["name"], "url": "%s/services/%s/" % (SITE, g["slug"]),
             "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": it["label"]}} for it in items_of(g)]}
            for g in GROUPS]},
        "knowsAbout": ["Form 26 tax audit report", "Form 168 (Form 26AS)", "Form 145 and Form 146 (15CA/15CB)",
            "Form 130 (Form 16)", "Form 149 (Form 26A)", "TDS returns Form 138 and Form 140", "GSTR-9 and GSTR-9C",
            "AOC-4 and MGT-7", "Statutory audit", "Tax audit", "Income tax return filing", "Capital gains tax",
            "F&O taxation", "NRI taxation", "DTAA", "GST compliance", "TDS returns", "Bookkeeping", "Project reports",
            "CMA data", "Income tax scrutiny assessment", "Search and seizure proceedings", "ITAT appeals", "GST appeals"],
    }
    if not full:   # the full catalogue is published once, on the home page
        node.pop("hasOfferCatalog"); node.pop("knowsAbout")
    return node


def faq_node(faqs, url):
    return {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def crumbs_node(trail):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(trail)]}


def service_node(name, desc, url):
    return {"@type": "Service", "name": name, "serviceType": name, "description": desc, "url": url,
            "provider": {"@id": SITE + "/#firm"},
            "areaServed": [{"@type": "City", "name": "Nagercoil"}, {"@type": "AdministrativeArea", "name": "Kanyakumari District"},
                           {"@type": "Country", "name": "India"}]}


def ld(nodes):
    data = json.dumps({"@context": "https://schema.org", "@graph": nodes}, ensure_ascii=False, indent=1)
    return '<script type="application/ld+json">\n%s\n</script>' % data.replace("</", "<\\/")


# ------------------------------------------------------------------ chrome --
def head(title, desc, path, depth, schema, preload_hero=False):
    r = rel(depth)
    url = SITE + path
    pre = ('<link rel="preload" as="image" href="%sassets/emblem.webp" imagesrcset="%sassets/emblem-sm.webp 420w, %sassets/emblem.webp 760w" imagesizes="(max-width: 900px) 80vw, 40vw">\n' % (r, r, r)) if preload_hero else ""
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#F7F6F2">
<meta name="color-scheme" content="light only">
<meta name="geo.region" content="IN-TN">
<meta name="geo.placename" content="Nagercoil, Kanyakumari District">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="format-detection" content="telephone=no">
<link rel="canonical" href="{e(url)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(FIRM)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(url)}">
<meta property="og:image" content="{SITE}/assets/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}favicon.svg" type="image/svg+xml">
<script>document.documentElement.classList.add('js')</script>
<link rel="preload" href="{r}assets/fonts/cormorant.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}assets/fonts/cinzel.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
{pre}<link rel="stylesheet" href="{r}assets/site.css">
{ld(schema)}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def header(depth, home=False):
    r = rel(depth)
    sec = lambda a: ("#" + a) if home else (r or "./") + "#" + a
    services = "#services" if home else r + "services/"
    top = "#top" if home else (r or "./")
    label = "back to top" if home else "home page"
    return f"""
<header class="hdr" id="top">
  <div class="wrap">
    <span class="ca-mark"><img src="{r}assets/ca-india.svg" width="52" height="40" alt="CA India logo"></span>
    <a class="brand" href="{top}" aria-label="B. Thanu Pillai &amp; Co., Chartered Accountants: {label}">
      <b>B. THANU PILLAI &amp; CO.</b>
      <small>CHARTERED ACCOUNTANTS</small>
      <i class="estd">ESTD. 1977</i>
    </a>
    <button class="menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="nav"><span></span><span></span></button>
    <nav class="nav" id="nav" aria-label="Primary">
      <a href="{sec('practice')}">The Firm</a>
      <a href="{services}">Services</a>
      <a href="{sec('representation') if home else r + 'services/tax-representation/'}">Representation</a>
      <a href="{sec('partners')}">Partners</a>
      <a href="{sec('faq')}">FAQ</a>
      <a class="cta-mini" href="#contact">Contact</a>
    </nav>
  </div>
</header>
"""


LINKS = [("https://www.incometax.gov.in/iec/foportal/", "Income Tax e-Filing Portal"),
         ("https://www.gst.gov.in/", "GST Portal"),
         ("https://www.tdscpc.gov.in/", "TRACES (TDS)"),
         ("https://www.mca.gov.in/", "Ministry of Corporate Affairs"),
         ("https://www.icai.org/", "The Institute of Chartered Accountants of India")]


def footer(depth, home=False):
    r = rel(depth)
    base = "" if home else (r or "./")
    nav = "".join('<a href="%s#%s">%s</a>' % (base, a, n) for a, n in
                  [("practice", "The Firm"), ("services", "Services"), ("representation", "Representation"), ("forms", "Forms"),
                   ("partners", "Partners"), ("faq", "FAQ"), ("contact", "Contact")])
    svc = "".join('<li><a href="%s">%s</a></li>' % (svc_url(depth, g["slug"]), e(g["name"])) for g in GROUPS)
    links = "".join('<li><a href="%s" target="_blank" rel="noopener noreferrer">%s%s</a></li>' % (u, e(n), EXT) for u, n in LINKS)
    return f"""
<footer class="ftr">
  <div class="wrap">
    <div class="ftr-top">
      <span class="ftr-badge"><img src="{r}assets/emblem-sm.webp" width="420" height="324" alt="" loading="lazy" decoding="async"></span>
      <a class="brand" href="{'#top' if home else (r or './')}"><b>B. THANU PILLAI &amp; CO.</b><small>CHARTERED ACCOUNTANTS</small><i class="estd">ESTD. 1977</i></a>
      <nav aria-label="Footer">{nav}</nav>
    </div>
    <div class="ftr-links ftr-svc">
      <p>SERVICES</p>
      <ul>{svc}</ul>
    </div>
    <div class="ftr-links">
      <p>USEFUL LINKS</p>
      <ul>{links}</ul>
    </div>
    <div class="disclaimer">
      <p>This website is maintained for information purposes only, in keeping with the Code of Ethics and website guidelines of the Institute of Chartered Accountants of India. It is not intended to solicit clients or to advertise professional services. The content is general in nature and does not constitute professional advice; readers should seek specific advice on the facts of their case before acting.</p>
      <p>© <span data-year>2026</span> B. Thanu Pillai &amp; Co.</p>
    </div>
  </div>
</footer>
<script src="{r}assets/site.js" defer></script>
</body>
</html>
"""


HOME = open(os.path.join(HERE, "home.html"), encoding="utf-8").read()
CONTACT = HOME[HOME.index("<!-- ======================= CONTACT"):].strip()


def contact(depth):
    # the contact section is shared with the home page; only its link back to the map is absolute
    return CONTACT


def crumbs_html(trail, depth):
    out = []
    for i, (n, u) in enumerate(trail):
        if i == len(trail) - 1:
            out.append('<li aria-current="page">%s</li>' % e(n))
        else:
            out.append('<li><a href="%s%s">%s</a></li>' % (rel(depth) or "./", u.lstrip("/"), e(n)))
    return '<nav class="crumbs" aria-label="Breadcrumb"><ol>%s</ol></nav>' % "".join(out)


def blocks(bs):
    out = []
    for b in bs:
        if isinstance(b, list):
            out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % e(x) for x in b))
        else:
            out.append("<p>%s</p>" % e(b))
    return "\n".join(out)


def faq_html(faqs, title="Frequently asked questions"):
    det = "\n".join("<details><summary>%s</summary><p>%s</p></details>" % (e(q), e(a)) for q, a in faqs)
    return f'<section class="page-faq" aria-labelledby="faq-h"><h2 id="faq-h">{title}</h2><div class="faq-list">{det}</div></section>'


def aside(depth, related):
    rl = "".join('<li><a href="%s">%s %s</a></li>' % (svc_url(depth, s), e(ref_name(s)), ARROW) for s in related)
    return f"""<aside class="page-aside">
  <div class="aside-card">
    <p class="aside-k">B. THANU PILLAI &amp; CO.</p>
    <p class="aside-t">Chartered Accountants, Nagercoil</p>
    <dl>
      <div><dt>Office</dt><dd>18 (Upstairs), Malik Mahal, North Car Street, Nagercoil 629 001</dd></div>
      <div><dt>Telephone</dt><dd><a href="tel:+914652231306">04652 231306</a> · <a href="tel:+914652227820">04652 227820</a></dd></div>
      <div><dt>Mobile</dt><dd><a href="tel:+918870641203">+91 88706 41203</a></dd></div>
      <div><dt>Email</dt><dd><a href="mailto:akulathooran@yahoo.co.in">akulathooran@yahoo.co.in</a></dd></div>
      <div><dt>Hours</dt><dd>Monday to Saturday, 10:00 am – 6:00 pm</dd></div>
    </dl>
    <a class="btn" href="#contact">Contact details {ARROW}</a>
  </div>
  <div class="aside-rel">
    <p class="aside-k">RELATED SERVICES</p>
    <ul>{rl}</ul>
  </div>
</aside>"""


def page_hero(trail, depth, eyebrow, h1, lead, buttons):
    return f"""<section class="page-hero" aria-labelledby="page-title">
  <svg class="gl page-gl" data-guilloche="big" viewBox="0 0 600 600" aria-hidden="true"></svg>
  <div class="wrap">
    {crumbs_html(trail, depth)}
    <p class="eyebrow fade">{e(eyebrow)}</p>
    <h1 class="page-h1 fade" id="page-title">{e(h1)}</h1>
    <p class="page-lead fade">{e(lead)}</p>
    <div class="btns fade">{buttons}</div>
  </div>
</section>"""


def write(path, text):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


# ------------------------------------------------------------- page types ---
def build_service(slug, p):
    depth, g = 2, GROUP[p["group"]]
    path = "/services/%s/" % slug
    trail = [("Home", "/"), ("Services", "/services/"), (g["name"], "/services/%s/" % g["slug"]), (p["name"], path)]
    url = SITE + path
    schema = [firm_node(), service_node(p["name"], p["desc"], url), crumbs_node(trail), faq_node(p["faqs"], url)]
    secs = "\n".join('<section class="prose-sec"><h2>%s</h2>\n%s</section>' % (e(h), blocks(b)) for h, b in p["sections"])
    buttons = '<a class="btn" href="#contact">Contact us %s</a><a class="btn ghost" href="%s">%s</a>' % (
        ARROW, svc_url(depth, g["slug"]), "Related services")
    body = f"""<main id="main" class="subpage">
{page_hero(trail, depth, g['kicker'] + ' · Nagercoil', p['h1'], p['lead'], buttons)}
<section class="section page-body">
  <div class="wrap page-grid">
    <article class="prose">
{secs}
{faq_html(p['faqs'])}
      <p class="prose-note">The information on this page is general in nature and reflects the law as we understand it at the time of writing. As every matter depends on its facts, please consult us before acting.</p>
    </article>
{aside(depth, p['related'])}
  </div>
</section>
{contact(depth)}
</main>"""
    title = "%s | %s" % (p["title"], FIRM)
    write("services/%s/index.html" % slug, head(title, p["desc"], path, depth, schema) + header(depth) + body + footer(depth))
    return path


def build_group(g):
    depth = 2
    path = "/services/%s/" % g["slug"]
    trail = [("Home", "/"), ("Services", "/services/"), (g["name"], path)]
    url = SITE + path
    schema = [firm_node(), service_node(g["name"], g["desc"], url), crumbs_node(trail)]
    parts = []
    for heading, its in g["sections"]:
        lis = []
        for it in its:
            more = ""
            if it["page"]:
                more = '<a class="more" href="%s">%s %s</a>' % (svc_url(depth, it["page"]), e("Read more: " + PAGES[it["page"]]["name"]), ARROW)
            lis.append('<li id="%s" data-reveal><h3>%s</h3><p>%s</p>%s</li>' % (it["id"], e(it["label"]), e(it["text"]), more))
        h = '<h2 class="hub-h">%s</h2>' % e(heading) if heading else ""
        parts.append('%s<ul class="hub-list">%s</ul>' % (h, "\n".join(lis)))
    others = "".join('<li><a href="%s"><span class="num">%s</span><b>%s</b>%s</a></li>' % (
        svc_url(depth, o["slug"]), o["num"], e(o["name"]), ARROW) for o in GROUPS if o is not g)
    buttons = '<a class="btn" href="#contact">Contact us %s</a><a class="btn ghost" href="%s">All services</a>' % (ARROW, rel(depth) + "services/")
    body = f"""<main id="main" class="subpage">
{page_hero(trail, depth, g['kicker'] + ' · Chartered Accountants in Nagercoil', g['h1'], g['intro'][0], buttons)}
<section class="section page-body hub-body">
  <div class="wrap">
    <div class="hub-intro">{''.join('<p>%s</p>' % e(x) for x in g['intro'][1:])}</div>
    {''.join(parts)}
  </div>
</section>
<section class="section other-svc" aria-labelledby="other-h">
  <div class="wrap">
    <p class="eyebrow">More services</p>
    <h2 class="h2" id="other-h">Other areas of <em>our practice.</em></h2>
    <ul class="other-grid">{others}</ul>
  </div>
</section>
{contact(depth)}
</main>"""
    title = "%s | %s" % (g["title"], FIRM)
    write("services/%s/index.html" % g["slug"], head(title, g["desc"], path, depth, schema) + header(depth) + body + footer(depth))
    return path


def build_index():
    depth, path = 1, "/services/"
    trail = [("Home", "/"), ("Services", path)]
    schema = [firm_node(), crumbs_node(trail)]
    blocks_ = []
    for g in GROUPS:
        lis = "".join('<li><a href="%s">%s</a></li>' % (item_url(depth, g, it), e(it["label"])) for it in items_of(g))
        blocks_.append(f"""<div class="idx-group" data-reveal>
  <a class="idx-head" href="{svc_url(depth, g['slug'])}"><span class="num">{g['num']}</span><h2>{e(g['name'])}</h2>{ARROW}</a>
  <ul>{lis}</ul>
</div>""")
    desc = "The services of B. Thanu Pillai & Co., Chartered Accountants, Nagercoil: audit, income tax, capital gains, NRI taxation, GST, TDS, accounting, project reports, certification, company and LLP, trusts, and representation in tax proceedings."
    lead = "Our firm provides the full range of services associated with a chartered accountancy practice, for clients in Kanyakumari District, across India and overseas. Select a service to read more about it."
    buttons = '<a class="btn" href="#contact">Contact us %s</a>' % ARROW
    body = f"""<main id="main" class="subpage">
{page_hero(trail, depth, 'Chartered Accountants in Nagercoil', 'Our services', lead, buttons)}
<section class="section page-body">
  <div class="wrap idx">{''.join(blocks_)}</div>
</section>
{contact(depth)}
</main>"""
    title = "Services of Chartered Accountants in Nagercoil | %s" % FIRM
    write("services/index.html", head(title, desc, path, depth, schema) + header(depth) + body + footer(depth))
    return path


def build_home():
    depth = 0
    acc = []
    for g in GROUPS:
        if g["slug"] == "tax-representation":
            continue
        n = int(g["num"])
        lis = "\n".join('          <li><a href="%s">%s</a></li>' % (item_url(depth, g, it), e(it["label"])) for it in items_of(g))
        op = ""   # all collapsed: details of exclusive (attest) services are shown only on request ("pull")
        acc.append(f"""      <article class="svc{op}" id="{g['slug']}">
        <h3><button class="svc-btn" aria-expanded="{'true' if op else 'false'}" aria-controls="svc-{n}"><span class="num">{g['num']}</span><span class="svc-title">{e(g['name'])}</span><span class="svc-sum">{e(g['summary'])}</span><span class="plus" aria-hidden="true"></span></button></h3>
        <div class="svc-body" id="svc-{n}" role="region"><div><ul>
{lis}
        </ul><a class="svc-more" href="{svc_url(depth, g['slug'])}">{e(g['name'])}: all services {ARROW}</a></div></div>
      </article>""")
    rep = GROUP["tax-representation"]
    forums = []
    tags = {"Income Tax": "DIRECT TAX", "GST": "INDIRECT TAX"}
    for i, (heading, its) in enumerate(rep["sections"]):
        lis = "\n".join('          <li><a href="%s">%s</a></li>' % (item_url(depth, rep, it), e(it["label"])) for it in its)
        d = ' style="--d:.12s"' if i else ""
        forums.append(f"""      <div class="forum" data-reveal{d}>
        <h3>{e(heading)} <small>{tags.get(heading, '')}</small></h3>
        <ul>
{lis}
        </ul>
      </div>""")
    main = HOME
    main = re.sub(r"<!-- SERVICES:START -->.*?<!-- SERVICES:END -->",
                  lambda m: "<!-- SERVICES:START -->\n" + "\n\n".join(acc) + "\n<!-- SERVICES:END -->", main, flags=re.S)
    main = re.sub(r"<!-- FORUMS:START -->.*?<!-- FORUMS:END -->",
                  lambda m: '<!-- FORUMS:START -->\n    <div class="forums">\n' + "\n".join(forums) + "\n    </div>\n<!-- FORUMS:END -->", main, flags=re.S)
    faqs = [(html.unescape(re.sub("<.*?>", "", q)), html.unescape(re.sub("<.*?>", "", a)))
            for q, a in re.findall(r"<details><summary>(.*?)</summary><p>(.*?)</p></details>", main, re.S)]
    schema = [firm_node(full=True), faq_node(faqs, SITE + "/")]
    title = "Chartered Accountants in Nagercoil | B. Thanu Pillai & Co. | Audit, Income Tax & GST"
    desc = "B. Thanu Pillai & Co., Chartered Accountants, Nagercoil, serving clients across India and NRIs abroad. Statutory and tax audits, income tax and GST compliance, TDS, accounting, project reports, certification, and representation before income-tax and GST authorities, CIT(A) and ITAT."
    page = head(title, desc, "/", depth, schema, preload_hero=True) + header(depth, home=True) + '\n<main id="main">\n\n' + main + "\n</main>\n" + footer(depth, home=True)
    write("index.html", page)
    return "/"


def build_404():
    body = """<main id="main" class="subpage">
<section class="page-hero nf">
  <div class="wrap">
    <p class="eyebrow">Page not found</p>
    <h1 class="page-h1">This page could not be found.</h1>
    <p class="page-lead">The page may have moved. You can return to the home page or browse our services.</p>
    <div class="btns"><a class="btn" href="/">Home page</a><a class="btn ghost" href="/services/">Our services</a></div>
  </div>
</section>
</main>"""
    h = head("Page not found | " + FIRM, "Page not found.", "/404.html", 0, [firm_node()]).replace(
        '<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')
    # served at any depth: use absolute paths
    h = re.sub(r'(href|src)="(?!https?:|/|#)', r'\1="/', h)
    f = re.sub(r'(href|src)="(?!https?:|/|#|tel:|mailto:)', r'\1="/', header(0) + body + footer(0))
    write("404.html", h + f)


def build_sitemap(paths):
    urls = "\n".join("  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>" % (SITE, p, TODAY) for p in paths)
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n' % urls)
    write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE)


def main():
    check()
    paths = [build_home(), build_index()]
    paths += [build_group(g) for g in GROUPS]
    paths += [build_service(s, p) for s, p in PAGES.items()]
    build_404()
    build_sitemap(paths)
    print("Built %d pages (%d groups, %d service pages) for %s" % (len(paths), len(GROUPS), len(PAGES), SITE))


if __name__ == "__main__":
    main()
