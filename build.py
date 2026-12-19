"""Builds the Busy Beaver Handyman site into dist/.

Shared parts live in src/partials, page content in src/pages and src/content.py.
Run:  python3 build.py
Netlify runs the same command (see netlify.toml) and publishes dist/.
"""
import html
import json
import re
import shutil
from pathlib import Path

import datetime
import math

from src.content import SERVICES, TOWNS
from src.blog import POSTS
from src.service_stories import STORIES
from src.reviews import RATING, REVIEWS
from src.pm_services import PM_SERVICES
from src.subservices import SUBSERVICES, MOUNT_TEXT, WALLS, WALLS_NOTE
from src.seo_towns import NEW_TOWNS, TOWN_EXTRA, NEW_ZIPS
from src.seo_services import EXTRA_SERVICES
from src.seo_local import CITY_SERVICES
from src.seo_projects import PROJECTS
from src.guides import GUIDES
from src.seo_meta import SEO_META, FAQ_GROUPS
from src.seo_more import MORE_SERVICES, MORE_PM, MORE_CITY
from src.seo_final import FINAL_SERVICES, FINAL_CITY
from src.seo_city_more import CITY_MORE
from src.service_rich import RICH
from src.town_photos import TOWN_PHOTOS

# Every main service page gets the full layout (job types, why us, steps, reading); TV Mounting keeps its own data
for _s in SERVICES:
    for _k, _v in RICH.get(_s["slug"], {}).items():
        _s.setdefault(_k, _v)

# Towns: the original seven plus the newer ones; extra local copy and FAQs per town
TOWNS = TOWNS + NEW_TOWNS
for _t in TOWNS:
    _x = TOWN_EXTRA.get(_t["slug"], {})
    _t["local"] = list(_t["local"]) + _x.get("more", [])
    _t["faqs"] = list(_t.get("faqs", [])) + _x.get("faqs", [])
POSTS = POSTS + GUIDES
EXTRA_SERVICES = EXTRA_SERVICES + MORE_SERVICES + FINAL_SERVICES
CITY_SERVICES = CITY_SERVICES + MORE_CITY + FINAL_CITY + CITY_MORE
PM_SERVICES = PM_SERVICES + MORE_PM

# Towns we're not taking work in right now: their pages, links and ZIP codes stay out of the build
# (the content is kept in src/ so a town can come back by removing it from this set).
PAUSED_TOWNS = {"louisville-ky"}
TOWNS = [t for t in TOWNS if t["slug"] not in PAUSED_TOWNS]
for _t in TOWNS:
    _t["nearby"] = [n for n in _t.get("nearby", []) if n not in PAUSED_TOWNS]
CITY_SERVICES = [x for x in CITY_SERVICES if x["town"] not in PAUSED_TOWNS]
NEW_ZIPS = {k: v for k, v in NEW_ZIPS.items() if f"{k.lower().replace(' ', '-')}-ky" not in PAUSED_TOWNS}


def _paused_path(p):
    return any(f"service-areas/{slug}" in p for slug in PAUSED_TOWNS)

ROOT = Path(__file__).parent
SRC = ROOT / "src"
DIST = ROOT / "dist"
DOMAIN = "busybeaverky.com"
PHONE_DISPLAY = "(859) 800-5955"
PHONE_TEL = "+18598005955"
EMAIL = "busybeaverky@gmail.com"

SERVICE_BY_SLUG = {s["slug"]: s for s in SERVICES}
TOWN_BY_SLUG = {t["slug"]: t for t in TOWNS}


def part(name):
    return (SRC / "partials" / name).read_text()


def esc(text):
    return html.escape(text, quote=True)


def icon(sym, cls=""):
    if not cls and sym.startswith("i-check"):
        cls = "ic-check"   # check marks are green everywhere
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c} aria-hidden="true"><use href="#{sym}"/></svg>'


# ---------- shared blocks ----------

def footer_services(root):
    """Footer: every service from the menu, in the same groups, across the full width."""
    groups = "\n".join(
        f'          <div class="fsvc-group"><p class="fsvc-head">{esc(name)}</p><ul>'
        + "".join(f'<li><a href="{root}services/{x}.html">{esc(label)}</a></li>' for label, x in items)
        + "</ul></div>" for name, items in NAV_SERVICE_GROUPS)
    return (f'<nav class="footer-services" aria-label="Services">\n        <h3><a href="{root}services.html">Services</a></h3>\n'
            f'        <div class="fsvc-grid">\n{groups}\n        </div>\n      </nav>')


def nav_links(root, items):
    """Dropdown links: (href, title, note)."""
    return "\n".join(f'          <a class="drop-link" href="{root}{h}"><strong>{esc(t)}</strong>' + (f'<span>{esc(n)}</span>' if n else "") + "</a>" for h, t, n in items)


# Services menu (desktop dropdown and phone menu): (group, [(label, service slug), ...])
NAV_SERVICE_GROUPS = [
    ("Handyman & Repairs", [("General Home Repairs", "general-repairs"), ("Caulking & Sealing", "caulking-weatherproofing"),
                            ("Flooring & Tile", "flooring-installation-repair"), ("Home Maintenance", "home-maintenance"), ("Honey-Do Lists", "honey-do-list")]),
    ("Drywall & Painting", [("Drywall Repair", "drywall-repair"), ("Interior Painting", "painting"),
                            ("Drywall Installation", "drywall-installation"), ("Ceiling & Water Damage", "ceiling-water-damage-repair")]),
    ("Carpentry & Doors", [("Carpentry & Trim", "finish-carpentry"), ("Doors & Locks", "doors-and-locks"),
                           ("Windows & Screens", "window-screen-repair"), ("Cabinet Repair", "cabinet-repair"), ("Shelf Installation", "shelf-installation")]),
    ("Fixtures & Lighting", [("Faucets & Toilets", "faucet-toilet-repair"), ("Bathroom Accessories", "bathroom-accessory-installation"),
                             ("Lights & Fixtures", "lights-and-fixtures"), ("Ceiling Fans", "ceiling-fan-installation"), ("Smart Home Devices", "smart-home-installation")]),
    ("Installation & Mounting", [("TV Mounting", "tv-mounting"), ("Furniture Assembly", "furniture-assembly"),
                                 ("Mirrors & Wall Hanging", "mirror-installation"), ("Curtain Rods & Blinds", "curtain-rod-installation")]),
    ("Outdoor & Garage", [("Deck & Porch Repair", "deck-porch-repair"), ("Fence & Gate Repair", "fence-repair"), ("Gutter Cleaning", "gutter-cleaning"),
                          ("Garage Door Repair", "garage-door-repair"), ("Junk Removal", "junk-removal")]),
]


def nav_icon(slug):
    s = SERVICE_BY_SLUG.get(slug) or next(e for e in EXTRA_SERVICES if e["slug"] == slug)
    return s["icon"]


def mobile_services(root):
    """Phone menu: Services opens a list grouped like the desktop dropdown."""
    chev = '<svg class="nav-chev" viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    groups = "\n".join(
        f'        <p class="mnav-head">{esc(name)}</p>\n'
        + "\n".join(f'        <a class="mnav-link" href="{root}services/{x}.html">{icon(nav_icon(x))}{esc(label)}</a>' for label, x in items)
        for name, items in NAV_SERVICE_GROUPS)
    return (f'<details class="mnav-svc">\n      <summary>Services{chev}</summary>\n      <div class="mnav-groups">\n{groups}\n'
            f'        <a class="mnav-all" href="{root}services.html">All services{icon("i-arrow")}</a>\n      </div>\n    </details>')


def main_nav(root):
    """Desktop navigation; each item opens a panel with its sections on hover or keyboard focus."""
    chev = '<svg class="nav-chev" viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    def item(href, label, panel, wide=False):
        return (f'      <div class="nav-item">\n        <a class="nav-top" href="{root}{href}">{label}{chev}</a>\n'
                f'        <div class="nav-drop{" nav-drop-wide" if wide else ""}"><div class="drop-panel">\n{panel}\n        </div></div>\n      </div>')
    cols = "\n".join(
        f'          <div class="drop-col"><p class="drop-head">{esc(name)}</p>\n'
        + "\n".join(f'            <a class="drop-plain drop-ic" href="{root}services/{x}.html">{icon(nav_icon(x))}{esc(label)}</a>' for label, x in items)
        + "\n          </div>" for name, items in NAV_SERVICE_GROUPS)
    biz = (f'          <div class="drop-col"><p class="drop-head">For businesses</p>\n'
           f'            <a class="drop-plain" href="{root}property-managers.html">Property Managers</a>\n'
           f'            <a class="drop-plain" href="{root}property-managers.html#pm-services">What we handle</a>\n'
           f'            <a class="drop-plain" href="{root}request-estimate.html">Send a work order</a>\n          </div>')
    services = (f'          <div class="drop-cols drop-cols-4">\n{cols}\n{biz}\n          </div>\n'
                f'          <a class="drop-all" href="{root}services.html">See all services</a>')
    plain = lambda items: "\n".join(f'          <a class="drop-plain" href="{root}{h}">{esc(t)}</a>' for h, t in items)
    def link(href, label, cls="nav-top"):
        return f'      <div class="nav-item nav-item-plain"><a class="{cls}" href="{root}{href}">{label}</a></div>'
    return "\n".join([
        '<nav class="nav" aria-label="Main">',
        item("services.html", "Services", services, wide=True),
        link("our-work.html", "Our Work"),
        link("service-areas.html", "Service Areas"),
        item("about.html", "About", plain([
            ("about.html", "About us"),
            ("about.html#approach-title", "Our approach"),
            ("index.html#reviews", "Reviews"),
            ("faq.html", "FAQ"),
            ("contact.html", "Contact"),
        ])),
        link("blog.html", "Blog"),
        '      <div class="nav-item nav-item-plain"><a class="nav-top nav-estimate" href="#quote">Get a Free Estimate</a></div>',
        "    </nav>",
    ])


def footer_areas(root):
    items = "\n".join(f'          <li><a href="{root}service-areas/{t["slug"]}.html">{esc(t["name"])}, KY</a></li>' for t in TOWNS)
    return f'<nav class="footer-col" aria-label="Service areas">\n        <h3>Service Areas</h3>\n        <ul>\n{items}\n        </ul>\n      </nav>'


def service_cards(root, slugs=None):
    items = []
    for s in (SERVICE_BY_SLUG[x] for x in slugs) if slugs else SERVICES:
        has_img = (ROOT / "images" / "services" / f"{s['slug']}.webp").exists()
        photo = (f'<img class="card-photo" src="{root}images/services/{s["slug"]}.webp" width="1320" height="812" loading="lazy" alt="">' if has_img
                 else f'<span class="card-photo card-photo-empty">{icon(s["icon"])}</span>')
        items.append(
            f'        <li><a class="service-card has-photo" href="{root}services/{s["slug"]}.html">{photo}'
            f'<span class="service-icon">{icon(s["icon"])}</span>'
            f'<h3>{esc(s["name"])}</h3><p>{esc(s["card"])}</p>'
            f'<span class="card-more">Learn more{icon("i-arrow")}</span></a></li>'
        )
    return '      <ul class="services-grid">\n' + "\n".join(items) + "\n      </ul>"


# Extra homepage tiles for jobs that have no service page yet: (name, icon, link, photo or None)
HOME_EXTRA_TILES = [
    ("Faucets & Toilets", "s-drop", "services/faucet-toilet-repair.html", None),
    ("Garage Doors", "s-garage", "services/garage-door-repair.html", None),
    ("Something Else", "i-plus", "request-estimate.html?service=other", None),
]


def service_tiles(root):
    """Compact homepage service tiles: photo on top, dark bar with icon, name and arrow."""
    rows = []
    for s in SERVICES:
        img = f"images/services/{s['slug']}.webp"
        rows.append((s["name"], s["icon"], f"{root}services/{s['slug']}.html", img if (ROOT / img).exists() else None))
    for n, ic, href, ph in HOME_EXTRA_TILES:
        auto = "images/services/" + re.sub(r"[^a-z]+", "-", n.lower()).strip("-") + ".webp"   # e.g. garage-doors.webp
        rows.append((n, ic, f"{root}{href}", ph or (auto if (ROOT / auto).exists() else None)))
    items = []
    for name, ic, href, ph in rows:
        photo = (f'<img class="svc-tile-photo" src="{root}{ph}" width="1320" height="812" loading="lazy" decoding="async" alt="">' if ph
                 else f'<span class="svc-tile-photo svc-tile-empty">{icon(ic)}</span>')
        items.append(f'        <li><a class="svc-tile" href="{href}">{photo}'
                     f'<span class="svc-tile-bar"><span class="svc-tile-icon">{icon(ic)}</span>'
                     f'<span class="svc-tile-name">{esc(name)}</span><span class="svc-tile-go">{icon("i-arrow")}</span></span></a></li>')
    return '      <ul class="svc-tiles">\n' + "\n".join(items) + "\n      </ul>"


def town_links(root, slugs=None, current=None):
    items = []
    for t in (TOWN_BY_SLUG[x] for x in slugs) if slugs else TOWNS:
        cls = ' class="home"' if t["slug"] == "lexington-ky" and not slugs else ""
        cur = ' aria-current="page"' if t["slug"] == current else ""
        items.append(f'          <li{cls}><a href="{root}service-areas/{t["slug"]}.html"{cur}>{icon("i-pin")}{esc(t["name"])}</a></li>')
    return '        <ul class="town-list">\n' + "\n".join(items) + "\n        </ul>"


ESTIMATE_PAGE = "request-estimate.html"


def band(root, title, text, href="#quote", section_id="quote"):
    """Orange closing call to action, the same on every page: headline, short line, estimate + phone buttons."""
    sid = f' id="{section_id}"' if section_id else ""
    return f"""  <section class="cta-band"{sid} aria-labelledby="{section_id or 'cta'}-title">
    <div class="wrap">
      <div class="cta-copy">
        <h2 id="{section_id or 'cta'}-title">{esc(title)}</h2>
        <p>{esc(text)}</p>
      </div>
      <div class="cta-actions">
        <a class="btn btn-white btn-lg" href="{href}">Get a Free Estimate</a>
        <a class="btn btn-band-ghost btn-lg" data-tel href="#">{icon("i-phone")}<span data-phone></span></a>
      </div>
    </div>
  </section>"""


BAND_TEXT = "Free estimates across Lexington and Central Kentucky. We usually reply the same day."


def quote_block(root, title="Ready to get your project done?", page_name="Home", town=None, query=""):
    """Closing call to action that sends people to the dedicated estimate page."""
    if town and not query:
        query = f"?city={town}"
    return band(root, title, BAND_TEXT, f"{root}{ESTIMATE_PAGE}{esc(query)}")


def contact_form(root):
    """The Contact page keeps its own message form (Netlify form "contact")."""
    q = part("quote.html")
    q = q.replace("{{quote_title}}", "Send us a message").replace("{{page_name}}", "Contact")
    q = q.replace('name="estimate" method="POST"', 'name="contact" method="POST"')
    q = q.replace('<input type="hidden" name="form-name" value="estimate">', '<input type="hidden" name="form-name" value="contact">')
    q = q.replace('id="quote" aria-labelledby="quote-title"', 'id="message" aria-labelledby="quote-title"')
    return q


def faq_block(faqs, heading="Questions we hear a lot"):
    items = "\n".join(
        f'        <details>\n          <summary>{esc(q)}{icon("i-plus")}</summary>\n          <p>{esc(a)}</p>\n        </details>'
        for q, a in faqs
    )
    return (
        '  <section class="alt" aria-labelledby="faq-title">\n    <div class="wrap">\n'
        f'      <div class="section-head center"><h2 id="faq-title">{esc(heading)}</h2></div>\n'
        f'      <div class="faq">\n{items}\n      </div>\n    </div>\n  </section>'
    )


def steps_block():
    return """  <section aria-labelledby="how-title">
    <div class="wrap">
      <div class="section-head center"><h2 id="how-title">How it works</h2><p>Three steps from "I should fix that" to done.</p></div>
      <ol class="steps">
        <li><h3>Request an estimate</h3><p>Fill out the form or send photos of the job. A short description is plenty.</p></li>
        <li><h3>Get a clear price</h3><p>We look it over and send you a price before any work starts. No guesswork.</p></li>
        <li><h3>We do the job and clean up</h3><p>We show up, get it done right and leave your place as tidy as we found it.</p></li>
      </ol>
    </div>
  </section>"""


CALL_NOW = ("Call Now", "tel")
ESTIMATE = ("Get a Free Estimate", "#quote")


HERO_FALLBACK = "Free estimates across Lexington and Central Kentucky."


def short_line(text, limit=150):
    """Hero line: the whole lede when it is short, else its first sentence. Returns (line or None, rest)."""
    text = " ".join(text.split())
    if len(text) <= limit:
        return text, ""
    m = re.match(r"(.+?[.!?])\s+(.*)", text, re.S)
    if m and len(m.group(1)) <= limit:
        return m.group(1), m.group(2)
    return None, text


def crumb_trail(root, crumbs):
    trail = [f'<a href="{root}index.html">Home</a>']
    for label, href in crumbs[:-1]:
        trail.append(f'<a href="{href}">{esc(label)}</a>')
    trail.append(f'<span aria-current="page">{esc(crumbs[-1][0])}</span>')
    return ' <span aria-hidden="true">/</span> '.join(trail)


def hero(root, h1, line, crumbs=None, trail=None, photo=None, alt="", pos="50% 50%", button=ESTIMATE, h1_html=None):
    """Top of every page: one big headline, one short line, one clear button. Breadcrumbs sit under it;
    any longer intro text from the old header moves into a short paragraph below."""
    first, rest = short_line(line)
    first = first or HERO_FALLBACK
    if rest and first != HERO_FALLBACK and len(rest) < 70 and len(first) + len(rest) < 180:
        first, rest = f"{first} {rest}", ""   # a short leftover sentence stays with the line
    has_photo = bool(photo) and (ROOT / photo).exists()
    media = ""
    if has_photo:
        w, h = _img_size(photo, (1200, 800))
        media = (f'\n      <figure class="hero-media"><img src="{root}{photo}" width="{w}" height="{h}" fetchpriority="high" '
                 f'style="object-position:{pos}" alt="{esc(alt)}"></figure>')
    label, href = button
    btn = f'<a class="btn btn-primary btn-lg" href="{href}">{esc(label)}</a>'
    if trail is None and crumbs:
        trail = crumb_trail(root, crumbs)
    crumbs_html = (f'\n  <div class="crumbs"><div class="wrap"><nav class="breadcrumb" aria-label="Breadcrumb">{trail}</nav></div></div>'
                   if trail else "")
    intro = f'\n  <div class="hero-intro"><div class="wrap"><p>{esc(rest)}</p></div></div>' if rest else ""
    return f"""  <div class="hero{' has-media' if has_photo else ''}">
    <div class="wrap hero-grid">
      <div class="hero-copy">
        <h1>{h1_html or esc(h1)}</h1>
        <p class="hero-line">{esc(first)}</p>
        {btn}
      </div>{media}
    </div>
  </div>{crumbs_html}{intro}"""


def page_hero(root, crumbs, h1, lede, eyebrow=None, bg=None, pos="50% 50%", overlay=None,
              size="md", actions=(ESTIMATE, CALL_NOW), side="", h1_html=None):
    """Interior page header: the same blue full-width photo hero as the service and town pages."""
    photo = bg if bg and (ROOT / bg).exists() else "images/pages/services.webp"
    return svc_hero(root, h1, lede, crumb_trail(root, crumbs), eyebrow or "", photo, h1_html=h1_html,
                    primary=actions[0] if actions else ("Get a Free Estimate", "#quote"))


def aside_card(root):
    return f"""      <aside class="side-card" aria-label="Get a quote">
        <h2>Get a clear price</h2>
        <ul>
          <li>{icon("i-camera")}Send a few photos</li>
          <li>{icon("i-tag")}Free, no obligation</li>
          <li>{icon("i-check")}Upfront pricing</li>
        </ul>
        <a class="btn btn-yellow" href="#quote">Get a Free Estimate</a>
        <p class="side-offer" data-offer-only>New customer? <a href="#offer" data-open-offer>$50 off your first job</a></p>
      </aside>"""


# ---------- before / after gallery ----------

WORK = [
    ("slat-wall-tv", 1283, 753, "TV mounting", "Framed TV on a slat wall", "Before: slat wall with TV brackets and loose cables. After: TV mounted in a wood frame, cables tucked away."),
    ("tv-over-fireplace", 1284, 749, "TV mounting", "TV over the fireplace", "Before: empty wall above a fireplace mantel. After: TV mounted above the fireplace."),
    ("floating-shelves", 1280, 753, "Shelves", "Floating shelves", "Before: three hidden shelf brackets on a wall. After: three wood floating shelves installed."),
    ("bedroom-tv", 1284, 749, "TV mounting", "Bedroom TV mount", "Before: blank bedroom wall above a dresser. After: TV mounted above the dresser."),
]


def gallery_items(root, tags=None):
    items = []
    for slug, w, h, tag, title, alt in WORK:
        if tags and tag not in tags:
            continue
        items.append(f"""        <li><button class="shot" type="button" data-full="{root}images/work/{slug}.webp" data-title="{esc(title)}">
          <img src="{root}images/work/{slug}.webp" width="{w}" height="{h}" loading="lazy" alt="{esc(alt)}">
          <span class="ba ba-before">Before</span><span class="ba ba-after">After</span>
          <span class="shot-caption"><span><span class="shot-tag">{esc(tag)}</span>{esc(title)}</span><span class="shot-zoom">{icon("i-zoom")}</span></span>
        </button></li>""")
    return items


# Real install photos (single "after" shots): file in images/installs/, w, h, caption, alt
INSTALL_PHOTOS = [
    ("gas-fireplace-tv", 900, 1200, "TV above a gas fireplace", "Flat-screen TV mounted on a green wall above a white fireplace mantel"),
    ("large-living-room-tv", 1200, 900, "Large living room TV", "Large TV mounted on a yellow living room wall"),
    ("wood-panel-wall-tv", 900, 1200, "TV on a wood-paneled wall", "TV mounted on a wood-paneled basement wall"),
    ("small-living-room-tv", 900, 1200, "TV in a small living room", "TV mounted on a beige wall in a small living room"),
    ("slat-wall-tv-hero", 640, 575, "Framed TV on a slat wall", "TV in a wood frame mounted on a slat panel wall"),
    ("bedroom-tv-above-dresser", 638, 749, "Bedroom TV above a dresser", "TV mounted on a bedroom wall above a dark dresser"),
]


def install_grid(root, photos=INSTALL_PHOTOS):
    items = "\n".join(
        f"""        <li><button class="shot photo-shot" type="button" data-full="{root}images/installs/{f}.webp" data-title="{esc(t)}">
          <img src="{root}images/installs/{f}.webp" width="{w}" height="{h}" loading="lazy" alt="{esc(alt)}">
          <span class="shot-caption"><span>{esc(t)}</span><span class="shot-zoom">{icon("i-zoom")}</span></span>
        </button></li>""" for f, w, h, t, alt in photos)
    return f'      <ul class="photo-grid">\n{items}\n      </ul>'


def video_feature(root, v, heading, text, level="h2"):
    f, poster, title = v
    return f"""      <div class="video-feature">
        <figure class="video-card has-cover"><video playsinline preload="none" poster="{root}images/videos/{esc(poster)}" aria-label="{esc(title)}">
          <source src="{root}images/videos/{esc(f)}" type="video/mp4"></video>
          <button class="video-cover" type="button" aria-label="Play video: {esc(title)}">
            <span class="video-play" aria-hidden="true"><svg viewBox="0 0 24 24" width="30" height="30"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg></span>
            <span class="video-cover-text"><strong>Before to finished</strong><span>Time-lapse of a real install</span></span>
          </button></figure>
        <div class="video-copy">
          <p class="eyebrow">{icon("s-tv")}Watch us work</p>
          <{level}>{esc(heading)}</{level}>
          <p>{esc(text)}</p>
          <a class="btn btn-yellow" href="#quote">Get a Free Estimate</a>
        </div>
      </div>"""


def work_gallery(root):
    items = gallery_items(root)
    return f"""  <!-- Our work: real before/after photos -->
  <section class="work" id="work" aria-labelledby="work-title">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">{icon("i-camera")}Our work</p>
        <h2 id="work-title">Real Work. Real Results.</h2>
        <p>See the difference Busy Beaver makes in homes across Central Kentucky.</p>
      </div>
      <ul class="gallery">
{chr(10).join(items)}
      </ul>
      <div class="work-foot"><a class="btn btn-yellow" href="{root}services.html">Explore Our Services</a></div>
    </div>
  </section>"""


# Before/after pairs for the drag-to-compare cards: (file stem in images/work/compare/, title, before alt, after alt)
COMPARE = [
    ("floating-shelves", "Floating shelves", "Wall with three hidden shelf brackets installed", "Three wood floating shelves on the wall"),
    ("tv-over-fireplace", "TV over the fireplace", "Empty wall above a fireplace mantel", "TV mounted above the fireplace"),
    ("bedroom-tv", "Bedroom TV mount", "Blank bedroom wall above a dresser", "TV mounted above the dresser"),
]


def compare_section(root):
    """Dark panel with drag-to-compare before/after cards (homepage)."""
    cards = "\n".join(f"""        <li class="cmp-item">
          <div class="cmp" style="--pos:50%">
            <img src="{root}images/work/compare/{f}-after.webp" width="636" height="753" loading="lazy" alt="After: {esc(aa)}">
            <div class="cmp-before"><img src="{root}images/work/compare/{f}-before.webp" width="636" height="753" loading="lazy" alt="Before: {esc(ba)}"></div>
            <span class="cmp-tag cmp-tag-before">Before</span><span class="cmp-tag cmp-tag-after">After</span>
            <span class="cmp-line" aria-hidden="true"><span class="cmp-handle"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9 7-5 5 5 5M15 7l5 5-5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></span></span>
            <input class="cmp-range" type="range" min="0" max="100" value="50" aria-label="Compare before and after: {esc(t)}">
          </div>
          <div class="cmp-meta"><strong>{esc(t)}</strong><span>Drag to compare</span></div>
        </li>""" for f, t, ba, aa in COMPARE)
    return f"""  <!-- Our work: drag-to-compare before/after -->
  <section class="cmp-section" id="work" aria-labelledby="work-title">
    <div class="wrap">
      <div class="cmp-panel">
        <div class="section-head center">
          <p class="cmp-eyebrow">A closer look</p>
          <h2 id="work-title">A clean finish. A clear difference.</h2>
          <p>Real jobs around Lexington. Drag the slider to see each one before and after.</p>
        </div>
        <ul class="cmp-grid">
{cards}
        </ul>
        <div class="cmp-foot"><a class="btn btn-yellow" href="{root}our-work.html">See more of our work{icon("i-arrow")}</a></div>
      </div>
    </div>
  </section>"""


# ---------- reviews: Thumbtack rating + scrolling review cards ----------

def stars_row(label=True):
    stars = "".join(icon("i-star") for _ in range(5))
    return f'<div class="stars" role="img" aria-label="5 out of 5 stars">{stars}</div>' if label else f'<div class="stars" aria-hidden="true">{stars}</div>'


def review_card(r, hidden=False):
    initials = "".join(w[0] for w in r["name"].replace(".", "").split()[:2]).upper()
    meta = " · ".join(x for x in (r.get("service"), r.get("town")) if x) or "Thumbtack customer"
    wide = " review-wide" if len(r["text"]) > 200 else ""
    return f"""<li class="review-card{wide}"{' aria-hidden="true"' if hidden else ''}>
            <div class="review-top">{stars_row(label=False)}<span class="review-src">via {esc(RATING["source"])}</span></div>
            <blockquote>“{esc(r["text"])}”</blockquote>
            <div class="review-who"><span class="avatar">{esc(initials)}</span><span><strong>{esc(r["name"])}</strong><small>{esc(meta)}</small></span></div>
          </li>"""


def reviews_section(root):
    r = RATING
    head = f"""<section id="reviews" class="reviews alt" aria-labelledby="reviews-title">
    <div class="wrap">
      <div class="section-head">
        <h2 id="reviews-title">What our customers say</h2>
        <div class="rating-sum">{stars_row()}<span><strong>{r["score"]}</strong> from {r["count"]} reviews on {r["source"]}</span></div>
      </div>"""
    if not REVIEWS:
        return f"""<!-- c) Reviews: rating from our Thumbtack profile; add review texts in src/reviews.py -->
  {head}
      <div class="reviews-box">
        <div class="rating-score"><strong>{r["score"]}</strong>{stars_row()}</div>
        <div>
          <h3>Rated {r["score"]} from {r["count"]} reviews on {r["source"]}</h3>
          <p>{r["badge"]} on {r["source"]}, hired {r["hires"]} times. Real customers from Lexington and nearby towns.</p>
          <ul class="rating-facts">
            <li>{icon("i-star")}{r["score"]} average rating</li>
            <li>{icon("i-star")}{r["badge"]}</li>
            <li>{icon("i-star")}Hired {r["hires"]} times</li>
          </ul>
        </div>
        <a class="btn btn-yellow btn-sm" href="#quote">Get a Free Estimate</a>
      </div>
    </div>
  </section>"""
    half = (len(REVIEWS) + 1) // 2
    rows = [REVIEWS[:half], REVIEWS[half:]] if len(REVIEWS) >= 6 else [REVIEWS]
    tracks = []
    for i, row in enumerate(rows):
        cards = [review_card(x) for x in row] + [review_card(x, hidden=True) for x in row]
        secs = max(30, len(row) * 9)
        tracks.append(f"""      <div class="marquee{' marquee-rev' if i else ''}">
        <ul class="marquee-track" style="--dur:{secs}s">
          {chr(10).join("          " + c if j else c for j, c in enumerate(cards)).strip()}
        </ul>
      </div>""")
    return f"""<!-- c) Reviews: word for word from our Thumbtack profile (src/reviews.py) -->
  {head}
      <button class="marquee-toggle" type="button" aria-pressed="false">Pause scrolling reviews</button>
    </div>
{chr(10).join(tracks)}
    <div class="wrap">
      <p class="rating-line">Reviews copied word for word from our customers on {r["source"]}.</p>
    </div>
  </section>"""


# ---------- service area: ZIP check + map ----------

# ZIP codes we serve, by town (used by the ZIP checker)
SERVED_ZIPS = {
    "Lexington": ["40502", "40503", "40504", "40505", "40506", "40507", "40508", "40509", "40510", "40511", "40513", "40514", "40515", "40516", "40517"],
    "Nicholasville": ["40356"],
    "Georgetown": ["40324"],
    "Versailles": ["40383"],
    "Winchester": ["40391"],
    "Richmond": ["40475"],
    "Paris": ["40361"],
}
SERVED_ZIPS.update(NEW_ZIPS)

# Map positions follow real latitude/longitude, simplified
MAP_TOWNS = [
    ("Lexington", 208, 202), ("Nicholasville", 166, 323), ("Georgetown", 175, 73), ("Versailles", 72, 193),
    ("Winchester", 402, 240), ("Richmond", 333, 424), ("Paris", 358, 73),
]


def map_svg(root):
    spokes = "".join(f'<path d="M208 202 L{x} {y}"/>' for n, x, y in MAP_TOWNS[1:])
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="7"/>' for n, x, y in MAP_TOWNS[1:])
    label_pos = {"Nicholasville": (180, 328, "start"), "Georgetown": (190, 66, "start"), "Versailles": (60, 178, "middle"),
                 "Winchester": (402, 268, "middle"), "Richmond": (348, 430, "start"), "Paris": (372, 66, "start")}
    labels = "".join(f'<text x="{x}" y="{y}" text-anchor="{a}">{n}</text>' for n, (x, y, a) in label_pos.items())
    links = "".join(
        f'<a href="{root}service-areas/{t["slug"]}.html" aria-label="{t["name"]}, KY"><circle cx="{x}" cy="{y}" r="22" fill="transparent"/></a>'
        for (n, x, y) in MAP_TOWNS for t in TOWNS if t["name"] == n)
    return f"""<svg class="area-map" viewBox="0 0 470 470" role="img" aria-labelledby="map-title-{root.count('.')}">
          <title id="map-title-{root.count('.')}">Map of Lexington and the nearby towns Busy Beaver Handyman serves</title>
          <defs>
            <radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#F2B705" stop-opacity=".38"/><stop offset=".7" stop-color="#F2B705" stop-opacity=".12"/><stop offset="1" stop-color="#F2B705" stop-opacity="0"/></radialGradient>
          </defs>
          <circle cx="208" cy="226" r="235" fill="url(#glow)"/>
          <g fill="none" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".95">{spokes}</g>
          <g fill="none" stroke="#C9A97F" stroke-width="3" stroke-linecap="round">
            <path d="M150 0 C175 70 196 150 214 210 S300 360 345 470"/>
            <path d="M0 180 C80 170 150 178 200 186 S330 220 470 236"/>
          </g>
          <g font-family="Inter, sans-serif" font-weight="800" font-size="12" text-anchor="middle">
            <g transform="translate(166 40)"><path d="M-14 -14h28v14c0 10-8 16-14 18-6-2-14-8-14-18z" fill="#3B2416"/><text y="3" fill="#F2B705">75</text></g>
            <g transform="translate(300 214)"><path d="M-14 -14h28v14c0 10-8 16-14 18-6-2-14-8-14-18z" fill="#3B2416"/><text y="3" fill="#F2B705">64</text></g>
          </g>
          <g fill="#8B5A2B" stroke="#FFF8EC" stroke-width="3">{dots}</g>
          <g font-family="Poppins, sans-serif" font-weight="700" font-size="14" fill="#3B2416">{labels}</g>
          <g transform="translate(208 202)">
            <path d="M0 0c-12-14-18-24-18-32a18 18 0 0 1 36 0c0 8-6 18-18 32z" fill="#F2B705" stroke="#3B2416" stroke-width="3"/>
            <circle cy="-32" r="6" fill="#3B2416"/>
          </g>
          <text x="208" y="232" text-anchor="middle" font-family="Poppins, sans-serif" font-weight="800" font-size="20" fill="#3B2416">Lexington</text>
          {links}
        </svg>"""


def area_checker(root):
    zips = ";".join(f"{town}:{','.join(z)}" for town, z in SERVED_ZIPS.items())
    return f"""  <!-- g) Service area: ZIP check + map -->
  <section class="area-check alt" id="areas" aria-labelledby="areas-title">
    <div class="wrap area-check-grid">
      <div class="area-copy">
        <p class="eyebrow">{icon("i-pin")}Ready when you are</p>
        <h2 id="areas-title">Do we come to <span class="mark">your street?</span></h2>
        <p class="area-sub">Type your ZIP code. If you're in our area, we'll take you straight to the quote form.</p>
        <form class="zip-form" id="zip-form" data-zips="{zips}" novalidate>
          <label class="vh" for="zip-input">ZIP code</label>
          <span class="zip-field">{icon("i-pin")}<input id="zip-input" type="text" inputmode="numeric" autocomplete="postal-code" maxlength="5" placeholder="Enter your ZIP code" aria-describedby="zip-result"></span>
          <button class="btn btn-yellow" type="submit">Check my area{icon("i-arrow")}</button>
        </form>
        <p class="zip-result" id="zip-result" role="status"></p>
        <ul class="area-trust">
          <li>{icon("i-clock")}Takes 10 seconds</li>
          <li>{icon("i-tag")}Free, no obligation</li>
          <li>{icon("s-door")}Local to Lexington</li>
        </ul>
        <p class="area-towns">{" · ".join(f'<a href="{root}service-areas/{t["slug"]}.html">{esc(t["name"])}</a>' for t in TOWNS[:7])} · <a href="{root}service-areas.html">See all areas</a></p>
      </div>
      <div class="area-visual">
        {map_svg(root)}
      </div>
    </div>
  </section>"""


# ---------- page shell ----------

def page_url(path):
    return f"https://{DOMAIN}/" + path.replace("index.html", "").replace(".html", "")


def breadcrumb_schema(path, main):
    """BreadcrumbList JSON-LD built from the page's visible breadcrumb trail."""
    import posixpath
    m = re.search(r'<nav class="breadcrumb[^"]*" aria-label="Breadcrumb">(.*?)</nav>', main, re.S)
    if not m:
        return ""
    items = []
    for href, label in re.findall(r'<a href="([^"]+)">(.*?)</a>', m.group(1)):
        target = posixpath.normpath(posixpath.join(posixpath.dirname(path), href))
        items.append((html.unescape(re.sub("<[^>]+>", "", label)), page_url(target)))
    cur = re.search(r'<span aria-current="page">(.*?)</span>', m.group(1))
    if cur:
        items.append((html.unescape(cur.group(1)), page_url(path)))
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(items, 1)]}
    return '<script type="application/ld+json">' + json.dumps(data, separators=(",", ":")) + "</script>\n"


TV_FROM = 99  # owner-confirmed starting price for TV mounting


def service_schema(name, description, path, area=None, price_from=None):
    """Service JSON-LD linked to the business entity on the homepage."""
    towns = [area] if area else [f"{t['name']}, KY" for t in TOWNS]
    data = {"@context": "https://schema.org", "@type": "Service", "name": name, "description": description,
            "serviceType": name, "url": page_url(path),
            "provider": {"@type": "HomeAndConstructionBusiness", "@id": f"https://{DOMAIN}/#business", "name": "Busy Beaver Handyman", "telephone": "+1-859-800-5955"},
            "areaServed": [{"@type": "City", "name": t} for t in towns]}
    if price_from:
        data["offers"] = {"@type": "Offer", "priceCurrency": "USD",
                          "priceSpecification": {"@type": "PriceSpecification", "minPrice": price_from, "priceCurrency": "USD"}}
    return '<script type="application/ld+json">' + json.dumps(data, separators=(",", ":")) + "</script>\n"


CSS_VER = __import__("hashlib").md5((ROOT / "assets/site.css").read_bytes()).hexdigest()[:8]   # cache-buster for site.css
JS_VER = __import__("hashlib").md5((ROOT / "assets/site.js").read_bytes()).hexdigest()[:8]
EST_VER = __import__("hashlib").md5((ROOT / "assets/estimate.js").read_bytes()).hexdigest()[:8]   # cache-buster for estimate.js


def render(path, title, description, main, root, schema="", noindex=False, cta_query="", minimal=False, footer_cta=True, head_first=""):
    if path in SEO_META:
        title, description = SEO_META[path][0], SEO_META[path][1] or description
    if not noindex:
        schema += breadcrumb_schema(path, main)
    head = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
{head_first}<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="theme-color" content="#1C2638">
{'<meta name="robots" content="noindex">' + chr(10) if noindex else ""}<link rel="icon" href="{root}favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{root}apple-touch-icon.png">
<link rel="canonical" href="https://{DOMAIN}/{path.replace('index.html', '').replace('.html', '')}">
<meta property="og:type" content="website">
<meta property="og:url" content="{page_url(path)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:image" content="https://{DOMAIN}/images/brand/og-image.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="preload" href="{root}assets/fonts/montserrat-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/site.css?v={CSS_VER}">
{schema}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""
    if minimal:
        header, footer, script = part("header-minimal.html"), part("footer-minimal.html"), "estimate.js"
    else:
        header = part("header.html").replace("{{main_nav}}", main_nav(root)).replace("{{mobile_services}}", mobile_services(root))
        footer = (part("footer.html")
                  .replace("{{footer_services}}", footer_services(root))
                  .replace("{{footer_areas}}", footer_areas(root)))
        if not footer_cta or 'class="cta-band" id="quote"' in main:  # the page ends with its own call to action
            footer = re.sub(r'<!-- j\) CTA \+ footer -->\s*<section class="cta-band".*?</section>\s*', "", footer, count=1, flags=re.S)
        script = "site.js"
    doc = (head + part("sprite.html") + "\n" + header + "\n<main id=\"main\">\n"
           + main + "\n</main>\n\n" + footer
           + f'\n<script src="{root}assets/{script}?v={JS_VER if script == "site.js" else EST_VER}"></script>\n</body>\n</html>\n')
    doc = doc.replace("{{root}}", root)
    # Clean look: no small labels above headings
    doc = re.sub(r'\n[ \t]*<p class="(?:eyebrow|split-pill|cmp-eyebrow|ph-eyebrow)\b[^"]*"[^>]*>.*?</p>', "", doc)
    doc = re.sub(r'<p class="(?:eyebrow|split-pill|cmp-eyebrow)\b[^"]*"[^>]*>.*?</p>', "", doc)
    # Every estimate button opens the dedicated estimate page
    doc = doc.replace('href="#quote"', f'href="{root}{ESTIMATE_PAGE}{esc(cta_query)}"')
    # Contact details straight into the HTML (works without JavaScript, readable by Google)
    doc = doc.replace('data-tel href="#"', f'data-tel href="tel:{PHONE_TEL}"')
    doc = re.sub(r'(<(\w+)[^>]*\bdata-phone\b[^>]*>)(</\2>)', lambda m: m.group(1) + PHONE_DISPLAY + m.group(3), doc)
    doc = doc.replace('data-email href="#"', f'data-email href="mailto:{EMAIL}"')
    doc = re.sub(r'(<(\w+)[^>]*\bdata-email-label\b[^>]*>)(</\2>)', lambda m: m.group(1) + EMAIL + m.group(3), doc)
    out = DIST / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc)
    return out


# ---------- pages ----------

HOME_FEATURED = ["tv-over-fireplace", "floating-shelves", "bedroom-tv-above-dresser"]


def featured_projects(root):
    """Homepage only: a few real completed projects (drag to compare), each linking to its project page."""
    by_slug = {p["slug"]: p for p in PROJECTS}
    cards = []
    for slug in HOME_FEATURED:
        p = by_slug[slug]
        before, after = p["compare"]
        bw, bh = _img_size(before, (636, 753))
        cards.append(f"""        <li class="cmp-item">
          <div class="cmp" style="--pos:50%">
            <img src="{root}{after}" width="{bw}" height="{bh}" loading="lazy" alt="After: {esc(p['title'])}">
            <div class="cmp-before"><img src="{root}{before}" width="{bw}" height="{bh}" loading="lazy" alt="Before: {esc(p['title'])}"></div>
            <span class="cmp-tag cmp-tag-before">Before</span><span class="cmp-tag cmp-tag-after">After</span>
            <span class="cmp-line" aria-hidden="true"><span class="cmp-handle"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9 7-5 5 5 5M15 7l5 5-5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></span></span>
            <input class="cmp-range" type="range" min="0" max="100" value="50" aria-label="Compare before and after: {esc(p['title'])}">
          </div>
          <a class="cmp-meta" href="{root}projects/{slug}.html"><strong>{esc(p['title'])}</strong>{icon("i-arrow")}</a>
        </li>""")
    return f"""  <section class="featured-work" id="work" aria-labelledby="work-title">
    <div class="wrap">
      <div class="section-head">
        <h2 id="work-title">Featured projects</h2>
        <p>Real jobs we've finished. Drag to see before and after.</p>
      </div>
      <ul class="cmp-grid">
{chr(10).join(cards)}
      </ul>
      <div class="section-foot"><a class="btn btn-outline-dark" href="{root}our-work.html">See all our work</a></div>
    </div>
  </section>"""


def home_priority(root):
    """Homepage: short 'who we are' block with a photo on the right (copy supplied by the owner)."""
    return f"""  <section class="home-priority" aria-labelledby="priority-title">
    <div class="wrap home-priority-grid">
      <div class="home-priority-copy rv">
        <p class="prio-kicker">Dependable service. Personal care.</p>
        <h2 id="priority-title">Your Home. Our Priority.</h2>
        <p>At Busy Beaver Handyman, we believe taking care of your home should be simple and stress-free.</p>
        <p>From everyday repairs and furniture assembly to TV mounting and home improvements, we deliver quality workmanship, honest pricing, and attention to detail.</p>
        <p>Serving Lexington and surrounding communities, we're here to make your home a better place to live.</p>
        <a class="btn btn-outline-dark" href="{root}about.html">More About Us</a>
      </div>
      <figure class="home-priority-photo rv">
        <img src="{root}images/pages/home-priority.webp" srcset="{root}images/pages/home-priority-768.webp 768w, {root}images/pages/home-priority.webp 1024w" sizes="(max-width: 860px) 100vw, 50vw" width="1024" height="684" loading="lazy" decoding="async" alt="Opening the curtains on a bright, tidy room">
      </figure>
    </div>
  </section>"""


def home_about(root):
    r = RATING
    facts = [(r["score"], "Average rating"), (str(r["count"]), "Customer reviews"),
             (str(r["hires"]), f"Hires on {r['source']}"), (str(len(TOWNS)), "Towns we serve")]
    nums = "\n".join(f'          <li><strong>{esc(n)}</strong><span>{esc(t)}</span></li>' for n, t in facts)
    return f"""  <section class="home-about alt" aria-labelledby="about-title">
    <div class="wrap home-about-grid">
      <div class="home-about-copy">
        <h2 id="about-title">Locally owned. Careful work.</h2>
        <p>We're a Lexington handyman team serving homes, rentals and businesses across Central Kentucky.</p>
        <p>We show up on time, give a clear price first and leave the space clean.</p>
        <a class="btn btn-outline-dark" href="{root}about.html">More about us</a>
      </div>
      <ul class="home-nums" aria-label="Busy Beaver Handyman in numbers">
{nums}
      </ul>
    </div>
  </section>"""


def home_contact(root):
    return f"""  <section class="home-contact" id="contact" aria-labelledby="contact-title">
    <div class="wrap home-contact-grid">
      <div>
        <h2 id="contact-title">Let's talk about your project.</h2>
        <p>Tell us what needs doing. We'll reply with a free, clear estimate.</p>
        <a class="btn btn-primary btn-lg" href="#quote">Get a Free Estimate</a>
      </div>
      <ul class="contact-list">
        <li><span class="contact-ico">{icon("i-phone")}</span><span><small>Call</small><a data-tel href="#" data-phone></a></span></li>
        <li><span class="contact-ico">{icon("i-chat")}</span><span><small>Text</small><a href="sms:{PHONE_TEL}">{PHONE_DISPLAY}</a></span></li>
        <li><span class="contact-ico">{icon("i-mail")}</span><span><small>Email</small><a data-email href="#" data-email-label></a></span></li>
        <li><span class="contact-ico">{icon("i-pin")}</span><span><small>Service area</small><a href="{root}service-areas.html">Lexington &amp; Central Kentucky</a></span></li>
      </ul>
    </div>
  </section>"""


WHAT_WE_DO = [
    ("Repairs", "images/services/general-repairs.webp", "Fixes for what's broken, sticking or worn out.", "All repair services", [
        ("General Home Repairs", "general-repairs"), ("Drywall Repair", "drywall-repair"), ("Doors & Locks", "doors-and-locks"),
        ("Faucets & Toilets", "faucet-toilet-repair"), ("Cabinet Repair", "cabinet-repair"), ("Garage Doors", "garage-door-repair")]),
    ("Installations", "images/services/tv-mounting.webp", "Mounted, assembled and hooked up right.", "All installation services", [
        ("TV Mounting", "tv-mounting"), ("Lights & Fixtures", "lights-and-fixtures"), ("Furniture Assembly", "furniture-assembly"),
        ("Shelf Installation", "shelf-installation"), ("Ceiling Fans", "ceiling-fan-installation"), ("Smart Home Devices", "smart-home-installation")]),
    ("Painting & upkeep", "images/services/painting.webp", "Fresh walls, clear gutters, less clutter.", "All painting & upkeep services", [
        ("Interior Painting", "painting"), ("Gutter Cleaning", "gutter-cleaning"), ("Junk Removal", "junk-removal"),
        ("Caulking & Weatherproofing", "caulking-weatherproofing"), ("Move-In & Move-Out Repairs", "move-in-move-out-repairs"), ("Honey-Do Lists", "honey-do-list")]),
]


# Homepage "What we do" tiles: (name, icon, link, photo)
WWD_TILES = [
    ("General Home Repairs", "s-wrench", "services/general-repairs.html", "images/services/sub/general-repairs-tile.webp"),
    ("Drywall Repair", "s-drywall", "services/drywall-repair.html", "images/services/sub/drywall-repair-tile.webp"),
    ("Interior Painting", "s-paint", "services/painting.html", "images/services/painting.webp"),
    ("Carpentry & Trim", "i-level", "services/finish-carpentry.html", "images/services/sub/finish-carpentry-960.webp"),
    ("TV Mounting", "s-tv", "services/tv-mounting.html", "images/services/tv-mounting.webp"),
    ("Furniture Assembly", "s-box", "services/furniture-assembly.html", "images/services/furniture-assembly.webp"),
    ("Doors & Locks", "s-door", "services/doors-and-locks.html", "images/services/doors-and-locks.webp"),
    ("Lights & Fixtures", "s-bulb", "services/lights-and-fixtures.html", "images/services/lights-and-fixtures.webp"),
    ("Faucets & Toilets", "s-drop", "services/faucet-toilet-repair.html", "images/services/faucets-toilets.webp"),
    ("Caulking & Sealing", "s-drop", "services/caulking-weatherproofing.html", "images/services/sub/caulking-weatherproofing-960.webp"),
    ("Cabinet Repair", "i-shelf", "services/cabinet-repair.html", "images/services/sub/cabinet-repair-960.webp"),
    ("Ceiling & Water Damage", "s-drywall", "services/ceiling-water-damage-repair.html", "images/services/sub/ceiling-water-damage-repair-960.webp"),
    ("Garage Doors", "s-garage", "services/garage-door-repair.html", "images/services/garage-doors.webp"),
    ("Gutter Cleaning", "s-gutter", "services/gutter-cleaning.html", "images/services/gutter-cleaning.webp"),
    ("Home Maintenance", "i-cycle", "services/home-maintenance.html", "images/services/sub/home-maintenance-960.webp"),
    ("Something Else", "i-plus", "request-estimate.html?service=other", "images/services/something-else.webp"),
]


# Service slug on the tiles -> slug used by town+service pages (service-areas/<town>/<slug>.html)
TOWN_TILE_SLUGS = {
    "general-repairs": "home-repairs", "painting": "interior-painting", "doors-and-locks": "door-repair",
    "lights-and-fixtures": "light-fixtures-ceiling-fans",
}


def wwd_tiles(root, town=None):
    """The 16 photo tiles. With a town, a tile links to that town's service page when one exists."""
    items = []
    local = {x["slug"] for x in CITY_SERVICES if town and x["town"] == town}
    for name, ic, href, ph in WWD_TILES:
        if town and href.startswith("services/"):
            slug = href[len("services/"):-len(".html")]
            loc = TOWN_TILE_SLUGS.get(slug, slug)
            if loc in local:
                href = f"service-areas/{town}/{loc}.html"
        photo = (f'<img class="svc-tile-photo" src="{root}{ph}" width="1320" height="812" loading="lazy" decoding="async" alt="">' if (ROOT / ph).exists()
                 else f'<span class="svc-tile-photo svc-tile-empty">{icon(ic)}</span>')
        items.append(f'        <li><a class="svc-tile" href="{root}{href}">{photo}'
                     f'<span class="svc-tile-bar"><span class="svc-tile-icon">{icon(ic)}</span>'
                     f'<span class="svc-tile-name">{esc(name)}</span><span class="svc-tile-go">{icon("i-arrow")}</span></span></a></li>')
    return chr(10).join(items)


def town_fix_grid(root, t):
    """Town pages: the homepage service tiles, near the end of the page."""
    return f"""

  <section class="wwd wwd-town" aria-labelledby="fix-title">
    <div class="wrap">
      <div class="section-head center">
        <p class="wwd-kicker">What we do</p>
        <h2 id="fix-title">What we can fix for you</h2>
        <p>Pick a service to see how we handle it in {esc(t['name'])}, or send us the whole list.</p>
      </div>
      <ul class="svc-tiles wwd-tiles">
{wwd_tiles(root, t['slug'])}
      </ul>
    </div>
  </section>"""


def what_we_do(root):
    """Homepage 'What we do': a grid of photo tiles, one per popular service."""
    return f"""  <section id="services" class="wwd" aria-labelledby="services-title">
    <div class="wrap">
      <div class="section-head center">
        <p class="wwd-kicker">What we do</p>
        <h2 id="services-title">Repairs, installs and upkeep. One local team.</h2>
        <p>Pick a service to see how we do it, or send us the whole list. From a sticking door to a full honey-do list, one call covers it.</p>
      </div>
      <ul class="svc-tiles wwd-tiles">
{wwd_tiles(root)}
      </ul>
      <div class="section-foot center"><a class="btn btn-primary" href="{root}services.html">Browse all handyman services</a></div>
    </div>
  </section>"""


def home_trust(root):
    """Trust strip under the homepage hero: only facts already on the site (no licenses or ratings claimed)."""
    items = [("Estimates", "Free, no obligation", "Send a few photos, get a price"),
             ("Pricing", "Clear price first", "Before any work begins"),
             ("Replies", "Usually same day", "Call, text or send photos")]
    cols = "".join(f'<li><span class="trust-label">{esc(a)}</span><strong>{esc(b)}</strong><small>{esc(c)}</small></li>' for a, b, c in items)
    return f"""
  <div class="home-trust">
    <div class="wrap home-trust-grid">
      <p class="home-trust-lead"><span class="home-trust-ico">{icon("i-home")}</span><span><strong>Locally Owned</strong><small>Lexington, Kentucky</small></span></p>
      <ul class="home-trust-list">{cols}</ul>
    </div>
  </div>"""


def home_hero(root):
    """Homepage top: full-width photo with a dark overlay, headline, two buttons, short facts and an estimate card."""
    facts = ["Free estimates", "Same-day reply"]
    facts_html = "".join(f"<li>{icon('i-check')}{esc(f)}</li>" for f in facts)
    return f"""  <div class="home-hero">
    <img class="home-hero-bg" src="{root}images/pages/home-hero.webp" srcset="{root}images/pages/home-hero-900.webp 900w, {root}images/pages/home-hero.webp 1672w" sizes="100vw" width="1672" height="941" fetchpriority="high" alt="">
    <div class="wrap home-hero-grid">
      <div class="home-hero-copy">
        <p class="home-hero-badge"><span class="home-hero-dot"></span>Serving Lexington &amp; Central Kentucky</p>
        <h1><span class="h1-line">Home repairs, done right.</span> Your go-to <span class="accent">local handyman</span> in Central Kentucky.</h1>
        <p class="home-hero-line">Drywall, painting, TV mounting, furniture assembly, doors, lights and gutters, plus the small fixes on your list. Free estimates and a clear price before we start.</p>
        <div class="home-hero-actions">
          <a class="btn btn-primary btn-lg" href="#quote">Get a Free Estimate</a>
          <a class="btn btn-ghost btn-lg" href="tel:{PHONE_TEL}">{icon("i-phone")}{PHONE_DISPLAY}</a>
        </div>
        <ul class="home-hero-facts">{facts_html}</ul>
      </div>
      <div class="home-hero-card">
        <h2>Request a free estimate</h2>
        <p class="home-hero-card-sub">Tell us what you need. We usually reply the same day.</p>
        <p class="home-hero-card-text">Describe the job and add a few photos if you can. We'll send back a clear price, with no obligation.</p>
        <a class="btn btn-primary btn-lg" href="#quote">Start My Request{icon("i-arrow")}</a>
        <p class="home-hero-card-alt">Or call or text <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>
      </div>
    </div>
  </div>"""


def build_home():
    root = ""
    main = "\n\n".join([
        home_hero(root) + home_trust(root),
        what_we_do(root),
        featured_projects(root),
        home_priority(root),
        home_about(root),
        reviews_section(root).replace('class="reviews alt"', 'class="reviews"', 1),
        home_contact(root),
    ])
    render("index.html", "Busy Beaver Handyman | Handyman in Lexington, KY",
           "Busy Beaver Handyman fixes, installs and maintains homes in Lexington, KY and nearby towns: Nicholasville, Georgetown, Versailles, Winchester, Richmond and Paris. Send photos for a free estimate.",
           main, root, schema=part("schema.html"))


SERVICE_GROUPS = [
    ("Repairs", "Fix what's broken, sticking or worn out.", ["general-repairs", "drywall-repair", "doors-and-locks"]),
    ("Installations", "Mounted, assembled and hooked up right.", ["tv-mounting", "lights-and-fixtures", "furniture-assembly"]),
    ("Painting & upkeep", "Fresh walls, clear gutters, less clutter.", ["painting", "gutter-cleaning", "junk-removal"]),
]


def build_services_hub():
    root = ""
    groups = "\n".join(f"""      <div class="svc-group">
        <div class="svc-group-head"><h2>{esc(name)}</h2><p>{esc(sub)}</p></div>
{service_cards(root, slugs)}
      </div>""" for name, sub, slugs in SERVICE_GROUPS)
    main = page_hero(root, [("Services", "")], "Expert Help for Your Home.",
                     "From small repairs to professional installations, Busy Beaver makes home maintenance simple.",
                     eyebrow="Professional Handyman Services", bg="images/services/general-repairs.webp", pos="50% 50%") + f"""

  <section aria-label="Our services">
    <div class="wrap svc-groups">
{groups}
      <p class="note svc-foot">Don't see your job? <a href="#quote">Ask anyway.</a> If it's not for us, we'll say so.</p>
    </div>
  </section>{link_cards(root, [f"services/{x['slug']}.html" for x in EXTRA_SERVICES], "Specific jobs we do", "spec-title", "Detailed pages for the installs, repairs and upkeep we're asked about most.", alt=True)}{link_cards(root, ["property-managers.html"] + [f"property-managers/{x['slug']}.html" for x in MORE_PM], "For businesses, landlords and hosts", "biz-title", "Work orders and maintenance for rentals, shops, restaurants and short-term rentals.")}

{steps_block()}

{quote_block(root, "Tell us what needs doing", "Services")}"""
    render("services.html", "Handyman Services in Lexington, KY | Busy Beaver Handyman",
           "Drywall repair, painting, TV mounting, furniture assembly, doors and locks, gutter cleaning, light fixtures, junk removal and general repairs in Lexington, KY.",
           main, root)


def service_types(root, s):
    """Cards for the kinds of jobs within a service (hover: yellow bar, filled icon, arrow)."""
    subs = [x for x in SUBSERVICES if x["parent"] == s["slug"]]
    if subs:
        items = [(x["icon"], x["name"], x["card"], f"{root}services/{x['slug']}.html") for x in subs]
    elif s.get("types"):
        est = f"{root}{ESTIMATE_PAGE}?service={s['slug']}"
        items = [(ic, t, d, f"{root}services/{x[3]}.html" if len(x) > 3 and x[3] else est)
                 for x in s["types"] for ic, t, d in [x[:3]]]
    else:
        return ""
    cards = "\n".join(
        f'        <li><a class="type-card" href="{href}"><span class="type-icon">{icon(ic)}</span>'
        f'<span class="type-arrow" aria-hidden="true">{icon("i-arrow")}</span>'
        f'<h3>{esc(t)}</h3><p>{esc(d)}</p></a></li>' for ic, t, d, href in items)
    return f"""

  <section class="alt" aria-labelledby="types-title">
    <div class="wrap">
      <div class="section-head center"><p class="eyebrow">{icon(s["icon"])}{esc(s["name"])}</p><h2 id="types-title">{esc(s.get("types_title") or s["name"] + " for every space.")}</h2>
        <p>{esc(s.get("types_sub") or "From a bedroom TV to a full office setup, every install gets the same clean, level, secure work.")}</p></div>
      <ul class="type-grid">
{cards}
      </ul>
    </div>
  </section>"""


def service_video(root, s):
    v = next((x for x in VIDEOS if x[0] == s.get("video") and (ROOT / "images" / "videos" / x[0]).exists()), None)
    if not v:
        return ""
    return f"""

  <section class="alt" aria-labelledby="svc-video-title">
    <div class="wrap">
{video_feature(root, v, "A fireplace install, start to finish.", "A real job, sped up: we planned the height, mounted the bracket level into the wall and hung the TV above the fireplace.").replace("<h2>", '<h2 id="svc-video-title">')}
    </div>
  </section>"""


def work_folder_photos(slug):
    """Real job photos dropped into images/work/<service slug>/ show up on that service page automatically."""
    folder = ROOT / "images" / "work" / slug
    if not folder.is_dir():
        return []
    out = []
    for f in sorted(folder.iterdir()):
        if f.suffix.lower() in (".webp", ".jpg", ".jpeg", ".png"):
            w, h = _img_size(f"images/work/{slug}/{f.name}")
            title = re.sub(r"^\d+[-_ ]*", "", f.stem).replace("-", " ").replace("_", " ").strip().capitalize()
            out.append((f"work/{slug}/{f.stem}", w, h, title, title, f.suffix))
    return out


def service_work(root, s):
    folder = work_folder_photos(s["slug"])
    if folder:
        items = "\n".join(
            f"""        <li><button class="shot photo-shot" type="button" data-full="{root}images/{f}{ext}" data-title="{esc(t)}">
          <img src="{root}images/{f}{ext}" width="{w}" height="{h}" loading="lazy" alt="{esc(alt)}">
          <span class="shot-caption"><span>{esc(t)}</span><span class="shot-zoom">{icon("i-zoom")}</span></span>
        </button></li>""" for f, w, h, t, alt, ext in folder)
        return f"""

  <section class="work" aria-labelledby="svc-work-title">
    <div class="wrap">
      <div class="section-head"><h2 id="svc-work-title">Recent {esc(s["name"].lower())} jobs.</h2>
        <p>Real jobs from homes around Lexington. Tap a photo to see it full size.</p></div>
      <ul class="photo-grid">
{items}
      </ul>
      <div class="work-foot"><a class="btn btn-outline-dark" href="{root}our-work.html">See all our work</a></div>
    </div>
  </section>"""
    if JOB_PHOTOS.get(s["slug"]) and not s.get("install_photos"):
        items = []
        for src, alt in JOB_PHOTOS[s["slug"]]:
            w, h = _img_size(src, (1080, 1440))
            items.append(f"""        <li><button class="shot photo-shot" type="button" data-full="{root}{src}" data-title="{esc(alt)}">
          <img src="{root}{src.replace('.webp', '-sm.webp')}" width="{w}" height="{h}" loading="lazy" alt="{esc(alt)}">
          <span class="shot-caption"><span>{esc(alt)}</span><span class="shot-zoom">{icon("i-zoom")}</span></span>
        </button></li>""")
        return f"""

  <section class="work" aria-labelledby="svc-work-title">
    <div class="wrap">
      <div class="section-head"><h2 id="svc-work-title">Recent {esc(s["name"].lower())} jobs.</h2>
        <p>Photos from our own jobs. Tap a photo to see it full size.</p></div>
      <ul class="photo-grid photo-grid-3">
{chr(10).join(items)}
      </ul>
      <div class="work-foot"><a class="btn btn-outline-dark" href="{root}our-work.html">See all our work</a></div>
    </div>
  </section>"""
    if s.get("install_photos"):
        grid = install_grid(root)
        sub = "Real TV installs from homes and apartments we've worked in. Tap a photo to see it full size."
    else:
        items = gallery_items(root, s.get("work_tags")) if s.get("work_tags") else []
        if not items:
            return ""
        grid = '      <ul class="gallery gallery-even">\n' + "\n".join(items) + "\n      </ul>"
        sub = "Real jobs, before and after. Tap a photo to zoom in."
    return f"""

  <section class="work" aria-labelledby="svc-work-title">
    <div class="wrap">
      <div class="section-head"><p class="eyebrow">{icon("i-camera")}Our work</p><h2 id="svc-work-title">Recent installs around Lexington.</h2>
        <p>{sub}</p></div>
{grid}
      <div class="work-foot"><a class="btn btn-outline-dark" href="{root}our-work.html">See all our work</a></div>
    </div>
  </section>"""


def service_process(s):
    if not s.get("process"):
        return steps_block()
    steps = "\n".join(f"        <li><h3>{esc(t)}</h3><p>{esc(d)}</p></li>" for t, d in s["process"])
    return f"""  <section aria-labelledby="how-title">
    <div class="wrap">
      <div class="section-head center"><h2 id="how-title">{"How the installation goes" if s["slug"] == "tv-mounting" else "How it goes"}</h2><p>{"No surprises, from the first hole to the last cable." if s["slug"] == "tv-mounting" else "No surprises, from your first photo to the final cleanup."}</p></div>
      <ol class="steps steps-4">
{steps}
      </ol>
    </div>
  </section>"""


def service_related(root, s):
    posts = [p for p in POSTS if p["slug"] in s.get("related_posts", [])]
    if not posts:
        return ""
    links = "\n".join(f'        <li><a class="related-card" href="{root}blog/{p["slug"]}.html"><strong>{esc(p["title"])}</strong><span>{esc(p["category"])} · {read_time(p)} min read</span></a></li>' for p in posts)
    return f"""

  <section aria-labelledby="related-title">
    <div class="wrap">
      <div class="section-head"><h2 id="related-title">Helpful reading</h2></div>
      <ul class="related-grid">
{links}
      </ul>
    </div>
  </section>"""


GROUP_KICKER = {slug: kick for kick, slugs in [
    ("Repair services", ["general-repairs", "drywall-repair", "doors-and-locks"]),
    ("Installation services", ["tv-mounting", "lights-and-fixtures", "furniture-assembly"]),
    ("Painting & upkeep", ["painting", "gutter-cleaning", "junk-removal"])] for slug in slugs}


def service_photo(slug):
    """Background photo for a main service (and the pages under it)."""
    s = SERVICE_BY_SLUG.get(slug)
    h = (s or {}).get("hero") or {}
    for cand in (h.get("src"), f'images/installs/{h["photo"]}.webp' if h.get("photo") else None, f"images/services/{slug}.webp"):
        if cand and (ROOT / cand).exists():
            return cand
    return "images/pages/home-hero.webp"


def svc_hero(root, h1, line, trail, kicker, photo, variant="", credit="", h1_html=None, buttons=True, primary=("Get a Free Estimate", "#quote")):
    """Service page top: full-width photo with a blue tint, breadcrumbs, kicker, headline, two buttons."""
    first, rest = short_line(line, limit=240)
    first = first or HERO_FALLBACK
    w, hgt = _img_size(photo, (1320, 812))
    intro = f'\n  <div class="hero-intro"><div class="wrap"><p>{esc(rest)}</p></div></div>' if rest else ""
    cls = f"svc-hero svc-hero--{variant}" if variant else "svc-hero"
    credit_html = f'\n    <p class="photo-credit">{credit}</p>' if credit else ""
    small = photo.replace(".webp", "-960.webp")
    srcset = (f' srcset="{root}{small} 960w, {root}{photo} {w}w" sizes="100vw"'
              if photo.endswith(".webp") and (ROOT / small).exists() else "")
    return f"""  <div class="{cls}">
    <img class="svc-hero-bg" src="{root}{photo}"{srcset} width="{w}" height="{hgt}" fetchpriority="high" alt="">{credit_html}
    <div class="wrap svc-hero-inner">
      <nav class="breadcrumb svc-crumbs" aria-label="Breadcrumb">{trail}</nav>
      {f'<p class="svc-kicker">{esc(kicker)}</p>' if kicker else ""}
      <h1>{h1_html or esc(h1)}</h1>
      <p class="svc-hero-line">{esc(first)}</p>{f"""
      <div class="home-hero-actions">
        <a class="btn btn-primary btn-lg" href="{primary[1]}">{esc(primary[0])}</a>
        <a class="btn btn-ghost btn-lg" href="tel:{PHONE_TEL}">{icon("i-phone")}{PHONE_DISPLAY}</a>
      </div>""" if buttons else ""}
    </div>
  </div>{intro}"""


def svc_wwd(items):
    """'What we do' checklist right under the service hero."""
    if not items:
        return ""
    lis = "\n".join(f'          <li>{icon("i-check", "ic-check-o")}{esc(i)}</li>' for i in items)
    return f"""

  <section class="svc-wwd" aria-labelledby="wwd-title">
    <div class="wrap">
      <h2 id="wwd-title">What we do</h2>
      <ul class="wwd-checks">
{lis}
      </ul>
    </div>
  </section>"""


def service_split_hero(root, s):
    """Service page header: the shared hero with a real job photo."""
    h = s["hero"]
    return hero(root, f'{h["h1"]} {h["accent"]}', h["lede"], crumbs=[("Services", f"{root}services.html"), (s["name"], "")],
                photo=h.get("src") or f'images/installs/{h["photo"]}.webp', alt=h["alt"])


def service_trust(s):
    """Feature pills and counting figures between the hero and the job types."""
    out = ""
    if s.get("pills"):
        pills = "\n".join(f'        <li>{icon(i)}{esc(t)}</li>' for i, t in s["pills"])
        out += f"""
  <section class="pill-strip" aria-label="Why choose us">
    <ul class="wrap pill-list">
{pills}
    </ul>
  </section>"""
    if s.get("stats"):
        stats = "\n".join(
            f'        <li><strong class="stat-num" data-count="{n}" data-prefix="{esc(pre)}" data-suffix="{esc(suf)}">{esc(pre)}{n}{esc(suf)}</strong><span>{esc(label)}</span></li>'
            for n, pre, suf, label in s["stats"])
        out += f"""
  <section class="stat-strip" aria-label="Busy Beaver in numbers">
    <ul class="wrap stat-list">
{stats}
    </ul>
  </section>"""
    return out


def build_service(s):
    root = "../"
    others = [x["slug"] for x in SERVICES if x["slug"] != s["slug"]][:3]
    checklist = "\n".join(f'          <li>{icon("i-check")}{esc(i)}</li>' for i in s["includes"])
    story = STORIES.get(s["slug"])
    if story:
        body = "\n".join(f"        <h3>{esc(v)}</h3>" if k == "h3" else f"        <p>{esc(v)}</p>" for k, v in story["story"])
    else:
        body = "\n".join(f"        <p>{esc(p)}</p>" for p in s["body"])
    how_title = esc(story["title"]) if story else "How we do it"
    extra = ""
    if s.get("mount"):
        extra += "\n        <h2>Do you need to buy your own mount?</h2>\n" + "\n".join(f"        <p>{esc(p)}</p>" for p in s["mount"])
    if s.get("walls"):
        walls = "\n".join(f'          <li>{icon("i-check")}{esc(w)}</li>' for w in s["walls"])
        extra += f"""
        <h2>Wall types we work with</h2>
        <ul class="checklist checklist-1">
{walls}
        </ul>
        <p class="walls-note">{esc(s.get("walls_note", ""))}</p>"""
    faqs = s["faq"] + s.get("more_faq", [])
    h = s.get("hero") or {}
    trail = crumb_trail(root, [("Services", f"{root}services.html"), (s["name"], "")])
    hero = svc_hero(root, f'{h["h1"]} {h["accent"]}' if h else s["title"], h.get("lede") or s["intro"], trail,
                    GROUP_KICKER.get(s["slug"], "Our services"), service_photo(s["slug"])) + svc_wwd(s["includes"])
    if s.get("why"):
        cards = "\n".join(f'        <li class="why-card"><span class="why-icon">{icon(ic)}</span><div><h3>{esc(t)}</h3><p>{esc(d)}</p></div></li>' for ic, t, d in s["why"])
        middle = f"""

  <section aria-labelledby="why-title">
    <div class="wrap">
      <div class="section-head center"><p class="split-pill"><span class="dot" aria-hidden="true"></span>Why choose us</p><h2 id="why-title">Why Lexington calls Busy Beaver.</h2></div>
      <ul class="why-grid">
{cards}
      </ul>
    </div>
  </section>

  <section class="alt" aria-labelledby="included-title">
    <div class="wrap content-grid">
      <div class="prose{' prose-story' if story else ''}">
        <h2 id="included-title">{how_title}</h2>
{body}{extra}
      </div>
{aside_card(root)}
    </div>
  </section>"""
    else:
        middle = f"""

  <section aria-labelledby="included-title">
    <div class="wrap content-grid">
      <div class="prose{' prose-story' if story else ''}">
        <h2 id="included-title">{how_title}</h2>
{body}{extra}
      </div>
{aside_card(root)}
    </div>
  </section>"""
    near = f"""  <section aria-labelledby="where-title">
    <div class="wrap">
      <div class="section-head"><h2 id="where-title">{esc(s['name'])} near you</h2><p>We do this work in Lexington and the towns around it.</p></div>
{town_links(root)}
    </div>
  </section>
"""
    process = "\n\n" + service_process(s)
    if s.get("why"):  # full layout: light process steps, reviews near the end, town pills
        pills = "\n".join(f'        <li><a href="{root}service-areas/{t["slug"]}.html">{icon("i-pin")}{esc(t["name"])}</a></li>' for t in TOWNS)
        near = f"""{reviews_section(root)}

  <section class="area-pills" aria-labelledby="where-title">
    <div class="wrap">
      <div class="section-head center"><p class="split-pill"><span class="dot" aria-hidden="true"></span>Service area</p><h2 id="where-title">Serving Lexington and nearby.</h2></div>
      <ul class="town-pills">
{pills}
      </ul>
      <p class="area-note">Locally owned and based right here in Lexington. A little outside these towns? Reach out anyway, we can often make it work.</p>
    </div>
  </section>
"""
    main = hero + service_types(root, s) + middle + f"""{service_work(root, s)}{process}

{faq_block(faqs, f"{s['name']}: common questions")}{service_video(root, s)}{service_related(root, s)}{link_cards(root, [f"services/{x['slug']}.html" for x in EXTRA_SERVICES if x["parent"] == s["slug"]], f"More {s['name']} services", "spec-title", "Pages for specific jobs within this service.")}{link_cards(root, [f"service-areas/{x['town']}/{x['slug']}.html" for x in CITY_SERVICES if x["service"] == s["slug"]], f"{s['name']} by town", "local-svc-title", alt=True)}

{near}
{"" if any(x["parent"] == s["slug"] for x in SUBSERVICES) else f"""  <section class="alt" aria-labelledby="more-title">
    <div class="wrap">
      <div class="section-head"><h2 id="more-title">Often booked together</h2></div>
{service_cards(root, others)}
    </div>
  </section>
"""}
{quote_block(root, f"Get a {s['name']} quote", s["name"], query=f"?service={s['slug']}")}"""
    path = f"services/{s['slug']}.html"
    desc = f"{s['intro']} Serving Lexington, Nicholasville, Georgetown and nearby towns. Free estimates from photos."
    schema = service_schema(s["name"], (SEO_META.get(path) or (None, None))[1] or desc, path,
                            price_from=TV_FROM if s["slug"] == "tv-mounting" else None)
    render(path, f"{s['title']} | Busy Beaver Handyman", desc, main, root, schema=schema, cta_query=f"?service={s['slug']}")


def build_subservice(x):
    """Detail page behind a job-type card, written to be easy to read before booking."""
    root = "../"
    parent = SERVICE_BY_SLUG[x["parent"]]
    q = f"?service={x['parent']}"
    check = lambda items: "\n".join(f'          <li>{icon("i-check")}{esc(i)}</li>' for i in items)
    price = f'<p class="sub-price">{esc(x["price"])}</p>' if x.get("price") else ""
    if x.get("sections"):
        if "$99" in x.get("price", ""):
            x = dict(x, price_from=TV_FROM)
        return build_subservice_custom(x, root, parent, q, check, price)
    blocks = []
    if x.get("mount"):
        blocks.append('      <section class="sub-block" aria-labelledby="mount-title">\n        <h2 id="mount-title">Do you need to buy your own mount?</h2>\n'
                      + "\n".join(f"        <p>{esc(p)}</p>" for p in MOUNT_TEXT) + "\n      </section>")
    if x.get("walls"):
        blocks.append(f"""      <section class="sub-block" aria-labelledby="walls-title">
        <h2 id="walls-title">Wall types we work with</h2>
        <p>Most homes around Lexington have drywall over wood studs, which is the simplest case. We also work with harder walls.</p>
        <ul class="checklist checklist-1">
{check(WALLS)}
        </ul>
        <p>{esc(WALLS_NOTE)}</p>
      </section>""")
    if x.get("special"):
        blocks.append(f"""      <section class="sub-block" aria-labelledby="special-title">
        <h2 id="special-title">{esc(x["special_title"])}</h2>
        <p>{esc(x["special_intro"])}</p>
        <ul class="checklist checklist-1">
{check(x["special"])}
        </ul>
      </section>""")
    steps = "\n".join(f"          <li><strong>{esc(a)}</strong> {esc(b)}</li>" for a, b in x["steps"])
    blocks.append(f"""      <section class="sub-block" aria-labelledby="how-title">
        <h2 id="how-title">How the installation goes</h2>
        <ol class="sub-steps">
{steps}
        </ol>
      </section>""")
    blocks.append(f"""      <section class="sub-block" aria-labelledby="ready-title">
        <h2 id="ready-title">What to have ready</h2>
        <p>Nothing here is required, but it makes the visit quicker.</p>
        <ul class="checklist checklist-1">
{check(x["ready"])}
        </ul>
      </section>""")
    faq = "\n".join(f'        <details>\n          <summary>{esc(a)}{icon("i-plus")}</summary>\n          <p>{esc(b)}</p>\n        </details>' for a, b in x["faq"])
    rel = [y for y in SUBSERVICES if y["slug"] in x["related"]]
    rel_html = "\n".join(f'        <li><a class="related-card" href="{root}services/{y["slug"]}.html"><strong>{esc(y["name"])}</strong><span>{esc(y["card"])}</span></a></li>' for y in rel)
    rel_html += f'\n        <li><a class="related-card" href="{root}services/{parent["slug"]}.html"><strong>All {esc(parent["name"])}</strong><span>Every kind of TV install we do, with photos and a video.</span></a></li>'
    trail = (f'<a href="{root}index.html">Home</a> <span aria-hidden="true">/</span> <a href="{root}services.html">Services</a> <span aria-hidden="true">/</span> '
             f'<a href="{root}services/{parent["slug"]}.html">{esc(parent["name"])}</a> <span aria-hidden="true">/</span> <span aria-current="page">{esc(x["name"])}</span>')
    main = svc_hero(root, x["title"], x["lede"], trail, GROUP_KICKER.get(parent["slug"], "Our services"),
                    service_photo(parent["slug"])) + svc_wwd(x["included"]) + f"""

  <div class="sub-body">
    <div class="wrap">
      <div class="sub-summary"><p>{esc(x["summary"])}</p>{price}</div>
{chr(10).join(blocks)}
      <section class="sub-block" aria-labelledby="faq-title">
        <h2 id="faq-title">Common questions</h2>
        <div class="faq sub-faq">
{faq}
        </div>
      </section>
      <section class="sub-block" aria-labelledby="rel-title">
        <h2 id="rel-title">Related pages</h2>
        <ul class="related-grid">
{rel_html}
        </ul>
      </section>
    </div>
  </div>

{quote_block(root, f"Get a free estimate for {x['name']}", x["name"], query=q)}"""
    path = f"services/{x['slug']}.html"
    schema = service_schema(x["name"], (SEO_META.get(path) or (None, None))[1] or x["lede"], path,
                            price_from=TV_FROM if "$99" in x.get("price", "") else None)
    render(path, f"{x['title']} | Busy Beaver Handyman", x["lede"], main, root, schema=schema, cta_query=q)


def sub_related(root, x, parent):
    rel = [y for y in SUBSERVICES if y["slug"] in x["related"]]
    out = "\n".join(f'        <li><a class="related-card" href="{root}services/{y["slug"]}.html"><strong>{esc(y["name"])}</strong><span>{esc(y["card"])}</span></a></li>' for y in rel)
    return out + f'\n        <li><a class="related-card" href="{root}services/{parent["slug"]}.html"><strong>All {esc(parent["name"])}</strong><span>Every kind of TV install we do, with photos and a video.</span></a></li>'


def cta_band(root, title, text, query):
    """Closing call to action on detail pages, with that page's own headline and line."""
    return band(root, title, text, f"{root}{ESTIMATE_PAGE}{esc(query)}")


def build_subservice_custom(x, root, parent, q, check, price, crumb=None, related=None, path=None, area=None, top=None, kicker=None, photo=None):
    """Detail page with its own sections, written for that one job type."""
    blocks = []
    # The first list on the page moves up into "What we do"; a section that was only that list is dropped.
    wwd_items, sections = [], []
    for sec in x["sections"]:
        if not wwd_items and sec.get("list"):
            wwd_items = sec["list"]
            sec = {k: v for k, v in sec.items() if k != "list"}
            if not (sec.get("intro") or sec.get("paras") or sec.get("after")):
                continue
        sections.append(sec)
    for i, sec in enumerate(sections, 1):
        body = []
        if sec.get("intro"):
            body.append(f"        <p>{esc(sec['intro'])}</p>")
        body += [f"        <p>{esc(p)}</p>" for p in sec.get("paras", [])]
        if sec.get("list"):
            body.append(f'        <ul class="checklist checklist-1">\n{check(sec["list"])}\n        </ul>')
        body += [f"        <p>{esc(p)}</p>" for p in sec.get("after", [])]
        blocks.append(f'      <section class="sub-block" aria-labelledby="sec{i}-title">\n        <h2 id="sec{i}-title">{esc(sec["title"])}</h2>\n' + "\n".join(body) + "\n      </section>")
    faq = "\n".join(f'        <details>\n          <summary>{esc(a)}{icon("i-plus")}</summary>\n          <p>{esc(b)}</p>\n        </details>' for a, b in x["faq"])
    band_title, band_text = x.get("cta_band", (f"Get a free estimate for {x['name']}", "Tell us what you need and get a free estimate."))
    if crumb is None:
        crumb = (f'<a href="{root}services.html">Services</a> <span aria-hidden="true">/</span> '
                 f'<a href="{root}services/{parent["slug"]}.html">{esc(parent["name"])}</a> <span aria-hidden="true">/</span> ')
    if related is None:
        related = sub_related(root, x, parent)
    path = path or f"services/{x['slug']}.html"
    trail = f'<a href="{root}index.html">Home</a> <span aria-hidden="true">/</span> {crumb}<span aria-current="page">{esc(x["name"])}</span>'
    top = top or (parent["slug"] if parent else None)
    kicker = kicker or GROUP_KICKER.get(top, "Our services")
    main = svc_hero(root, x["title"], x["lede"], trail, kicker, photo or (service_photo(top) if top else "images/pages/home-hero.webp")) + svc_wwd(wwd_items) + f"""

  <div class="sub-body">
    <div class="wrap">
      <div class="sub-summary"><p>{esc(x["summary"])}</p>{price}</div>
{photo_strip(root, job_photos(x["slug"], x.get("photos")))}
{chr(10).join(blocks)}
      <section class="sub-block" aria-labelledby="faq-title">
        <h2 id="faq-title">Common questions</h2>
        <div class="faq sub-faq">
{faq}
        </div>
      </section>
      <section class="sub-block" aria-labelledby="rel-title">
        <h2 id="rel-title">Related pages</h2>
        <ul class="related-grid">
{related}
        </ul>
      </section>
    </div>
  </div>

{cta_band(root, band_title, band_text, q)}"""
    desc = x.get("meta") or x["lede"]
    schema = service_schema(x.get("service_name", x["name"]), desc, path, area, price_from=x.get("price_from"))
    render(path, x.get("seo_title") or f"{x['title']} | Busy Beaver Handyman", desc, main, root, schema=schema, cta_query=q, footer_cta=False)


def build_areas_hub():
    root = ""
    cards = "\n".join(
        f'        <li><a class="area-card" href="service-areas/{t["slug"]}.html"><strong>{icon("i-pin")}{esc(t["name"])}, KY</strong>'
        f'<span>{esc(t["county"])}</span></a></li>' for t in TOWNS)
    map_html = f"""<figure class="real-map">
        <iframe src="https://www.google.com/maps?q=Lexington,+KY&amp;z=9&amp;output=embed" title="Map of Lexington, Kentucky and the surrounding towns we serve" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
        <figcaption><span>{icon("i-pin")}Based in Lexington, working across Central Kentucky.</span>
          <a href="https://www.google.com/maps/place/Lexington,+KY" target="_blank" rel="noopener">Open in Google Maps{icon("i-arrow")}</a></figcaption>
      </figure>"""
    main = svc_hero(root, "Your Local Handyman, Wherever You Call Home.",
                    "Professional handyman services in Lexington and surrounding Central Kentucky communities.",
                    crumb_trail(root, [("Service Areas", "")]), "Proudly serving Central Kentucky", "images/pages/service-areas.webp", variant="green") + f"""

  <section aria-labelledby="towns-title">
    <div class="wrap area-grid">
      <div>
        <h2 id="towns-title">Choose your town</h2>
        <ul class="area-cards">
{cards}
        </ul>
        <p class="note">Close by but not listed? Send your address with your request and we'll let you know.</p>
      </div>
      {map_html}
    </div>
  </section>

{quote_block(root, "Check your address and get a quote", "Service Areas")}"""
    render("service-areas.html", "Service Areas | Busy Beaver Handyman, Lexington KY",
           "Busy Beaver Handyman serves Lexington, Nicholasville, Georgetown, Versailles, Winchester, Richmond and Paris, Kentucky.",
           main, root)


def build_contact():
    root = ""
    form = contact_form(root)
    main = page_hero(root, [("Contact", "")], "Let's Get Your Project Done.",
                     "Tell us what you need help with, and we'll get back to you with a free estimate.",
                     eyebrow="Contact Busy Beaver", bg="images/pages/contact.webp", pos="50% 60%", overlay=.55,
                     size="sm", actions=()) + f"""

  <section class="contact-info" aria-label="Contact details">
    <div class="wrap">
      <ul class="contact-strip">
        <li><a data-tel href="#"><span class="pm-icon">{icon("i-phone")}</span><span><small>Call or text</small><strong data-phone></strong></span></a></li>
        <li><a href="https://{DOMAIN}/"><span class="pm-icon">{icon("i-pin")}</span><span><small>Website</small><strong>{DOMAIN}</strong></span></a></li>
        <li><a data-email href="#"><span class="pm-icon">{icon("i-mail")}</span><span><small>Email</small><strong data-email-label></strong></span></a></li>
      </ul>
    </div>
  </section>

{form}

  <section aria-labelledby="where-title">
    <div class="wrap">
      <div class="section-head"><h2 id="where-title">Where we work</h2><p>Based in Lexington and on the road to the towns around it.</p></div>
{town_links(root)}
      <p class="note" style="margin-top:14px">Not on the list? <a href="service-areas.html">Check your area</a> or just ask.</p>
    </div>
  </section>"""
    render("contact.html", "Contact | Busy Beaver Handyman, Lexington KY",
           "Contact Busy Beaver Handyman in Lexington, KY. Call, text, send photos or request a free estimate. We usually reply the same day.",
           main, root)


# ---------- blog ----------

POSTS_SORTED = sorted(POSTS, key=lambda p: p["date"], reverse=True)


def read_time(post):
    words = sum(len((b[1] if isinstance(b[1], str) else " ".join(b[1])).split()) for b in post["body"])
    return max(2, math.ceil(words / 200))


def nice_date(d):
    return datetime.date.fromisoformat(d).strftime("%B %-d, %Y")


def post_image(root, post, cls=""):
    img = ROOT / "images" / "blog" / f"{post['slug']}.webp"
    if img.exists():
        return f'<img src="{root}images/blog/{post["slug"]}.webp" width="1600" height="900" loading="lazy" alt="">'
    return f'<div class="post-art {cls}" aria-hidden="true">{icon(post["icon"])}</div>'


def inline(root, text):
    text = esc(text)
    def link(m):
        target, label = m.group(1), m.group(2)
        href = target if target.startswith("#") else f"{root}services/{target}.html"
        return f'<a href="{href}">{label}</a>'
    return re.sub(r"\[\[([^|\]]+)\|([^\]]+)\]\]", link, text)


def post_body(root, post):
    out = []
    for kind, val in post["body"]:
        if kind == "h2":
            out.append(f"        <h2>{esc(val)}</h2>")
        elif kind == "p":
            out.append(f"        <p>{inline(root, val)}</p>")
        elif kind == "ul":
            out.append("        <ul>" + "".join(f"<li>{inline(root, i)}</li>" for i in val) + "</ul>")
        elif kind == "tip":
            out.append(f'        <div class="tip">{icon("i-check")}<p><strong>Tip:</strong> {inline(root, val)}</p></div>')
    return "\n".join(out)


BLOG_FILTERS = ["Home Improvement", "Home Maintenance", "DIY Tips & Guides", "Handyman Advice", "TV Mounting"]
BLOG_TAGS = {
    "fall-home-checklist": ["Home Maintenance"],
    "quote-from-photos": ["Handyman Advice"],
    "tv-mounting-walls": ["TV Mounting", "Home Improvement"],
    "spring-storm-prep": ["Home Maintenance"],
    "anchor-tall-furniture": ["DIY Tips & Guides", "Home Improvement"],
    "light-fixture-or-electrician": ["Handyman Advice", "Home Improvement"],
    "drywall-repair-diy-or-hire": ["Handyman Advice", "DIY Tips & Guides"],
    "rental-turnover-checklist": ["Home Maintenance"],
    "handyman-list-one-visit": ["Handyman Advice", "Home Maintenance"],
    "floating-shelf-weight": ["DIY Tips & Guides", "Home Improvement"],
    "mailbox-height-rules": ["Home Improvement", "DIY Tips & Guides"],
    "hang-heavy-mirror": ["DIY Tips & Guides", "Home Improvement"],
    "tv-mounting-height": ["TV Mounting", "DIY Tips & Guides"],
    "handyman-or-contractor": ["Handyman Advice"],
    "handyman-price-factors": ["Handyman Advice"],
    "sticking-door-fixes": ["DIY Tips & Guides", "Home Maintenance"],
}


def tag_slug(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def post_cards(root, posts, cta=False):
    items = []
    for p in posts:
        tags = " ".join(tag_slug(t) for t in BLOG_TAGS.get(p["slug"], []))
        items.append(f"""        <li data-tags="{tags}"><article class="post">
          {post_image(root, p)}
          <div class="post-body">
            <p class="post-meta">{esc(p["category"])} · {read_time(p)} min read</p>
            <h3><a href="{root}blog/{p["slug"]}.html">{esc(p["title"])}</a></h3>
            <p>{esc(p["summary"])}</p>
            <span class="read-more" aria-hidden="true">Read article{icon("i-arrow")}</span>
          </div>
        </article></li>""")
    if cta and len(posts) % 3:
        items.append(f"""        <li><div class="post post-cta">
          <h3>Rather not DIY it?</h3>
          <p>Send us a few photos of the job and we'll get back to you with a clear price.</p>
          <a class="btn btn-yellow" href="#quote">Get a Free Estimate</a>
          <a class="cta-offer" href="#offer" data-open-offer data-offer-only>New customer? $50 off your first job</a>
        </div></li>""")
    return '      <ul class="blog-grid">\n' + "\n".join(items) + "\n      </ul>"


def build_blog_hub():
    root = ""
    filter_items = "\n".join(
        f'          <li><button type="button" class="blog-filter" data-filter="{tag_slug(t)}" aria-pressed="false">{esc(t)}</button></li>'
        for t in BLOG_FILTERS)
    main = page_hero(root, [("Blog", "")], "Helpful Tips for a Better Home.",
                     "Practical advice, maintenance tips, and simple solutions for everyday home projects.",
                     eyebrow="The Busy Beaver Blog", bg="images/pages/blog.webp", pos="50% 45%", overlay=.5,
                     size="sm", actions=()) + f"""

  <section class="blog-intro" aria-labelledby="blog-intro-title">
    <div class="wrap blog-intro-grid">
      <div class="blog-intro-head">
        <h2 id="blog-intro-title">The Busy Beaver Blog</h2>
        <p class="blog-intro-sub">Expert Tips for a Better Home.</p>
      </div>
      <p class="blog-intro-text">Discover helpful advice, practical repair guides, home maintenance tips, and inspiration for your next project. Whether you're tackling small repairs or planning bigger improvements, Busy Beaver Handyman is here to help you make your home more comfortable, functional, and beautiful.</p>
      <nav class="blog-filters" aria-label="Article categories">
        <ul>
          <li><button type="button" class="blog-filter is-active" data-filter="all" aria-pressed="true">All Articles</button></li>
{filter_items}
        </ul>
      </nav>
    </div>
  </section>

  <section class="blog-list" aria-label="Articles">
    <div class="wrap">
{post_cards(root, POSTS_SORTED)}
      <p class="blog-empty" hidden>No articles in this category yet.</p>
    </div>
  </section>

{quote_block(root, "Rather have us do it?", "Blog")}"""
    render("blog.html", "Homeowner Tips & Guides | Busy Beaver Handyman Blog",
           "Seasonal maintenance checklists, repair how-tos and handyman advice for homeowners in Lexington and Central Kentucky.",
           main, root)


def build_post(post):
    root = "../"
    chips = "".join(f'<li><a href="{root}services/{s}.html">{esc(SERVICE_BY_SLUG[s]["name"])}</a></li>' for s in post["services"])
    more = [p for p in POSTS_SORTED if p["slug"] != post["slug"]][:3]
    schema = f"""<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"BlogPosting","headline":{json_str(post["title"])},"description":{json_str(post["summary"])},"datePublished":"{post["date"]}","author":{{"@type":"Organization","name":"Busy Beaver Handyman"}},"publisher":{{"@type":"Organization","name":"Busy Beaver Handyman"}},"mainEntityOfPage":"https://{DOMAIN}/blog/{post["slug"]}"}}
</script>
"""
    trail = (f'<a href="{root}index.html">Home</a> <span aria-hidden="true">/</span> <a href="{root}blog.html">Blog</a> '
             f'<span aria-hidden="true">/</span> <span aria-current="page">{esc(post["category"])}</span>')
    main = svc_hero(root, post["title"], post["summary"], trail, "Busy Beaver Blog", "images/pages/blog.webp") + f"""

  <section aria-label="Article">
    <div class="wrap">
      <figure class="article-figure">{post_image(root, post)}</figure>
      <div class="content-grid">
        <article class="prose">
          <p class="article-meta">{esc(post["category"])} · {read_time(post)} min read · {nice_date(post["date"])}</p>
{post_body(root, post)}
          <div class="callout">
            <div>
              <strong>Rather not DIY it?</strong>
              <p>We can take care of it. Send a few photos and get a clear price before any work starts.</p>
              <a class="btn btn-yellow btn-sm" href="#quote">Get a Free Estimate</a>
            </div>
          </div>
          <h2>Related services</h2>
          <ul class="chips">{chips}</ul>
        </article>
{aside_card(root)}
      </div>
    </div>
  </section>

  <section class="alt" aria-labelledby="more-posts">
    <div class="wrap">
      <div class="section-head"><h2 id="more-posts">More homeowner tips</h2></div>
{post_cards(root, more)}
    </div>
  </section>

{quote_block(root, "Get a quote for this job", "Blog: " + post["title"])}"""
    render(f"blog/{post['slug']}.html", post.get("seo_title") or f"{post['title']} | Busy Beaver Handyman",
           post["summary"], main, root, schema=schema)


def json_str(text):
    import json
    return json.dumps(text)


# ---------- property managers & about ----------

def build_property_managers():
    root = ""
    svc_html = "\n".join(
        f'        <li><a class="type-card" href="{root}property-managers/{x["slug"]}.html"><span class="type-icon">{icon(x["icon"])}</span>'
        f'<span class="type-arrow" aria-hidden="true">{icon("i-arrow")}</span><h3>{esc(x["name"])}</h3><p>{esc(x["card"])}</p></a></li>'
        for x in PM_SERVICES)
    steps = [
        ("Submit a work order", "Use the form below or call. Include the address, what needs doing, photos if you have them, and how we get in."),
        ("Receive an estimate", "We send a clear price for the list before any work starts."),
        ("Schedule the repairs", "Once you approve, we set a time that works for you and your tenants."),
        ("Get an update and an invoice", "We let you know when the work is done and invoice your company. Anything extra we find, we check with you first."),
    ]
    step_html = "\n".join(f'        <li><span class="pm-step-num">{n}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></li>'
                          for n, (t, d) in enumerate(steps, 1))
    main = page_hero(root, [("Property Managers", "")], "Your Properties. Our Priority.",
                     "Reliable repair and maintenance services for property managers, landlords, rental properties, and commercial spaces across Central Kentucky.",
                     eyebrow="Property Maintenance Solutions", bg="images/pages/property-managers-team.webp", pos="60% 45%",
                     actions=(("Request Service", "#quote"), CALL_NOW)) + f"""

  <section aria-labelledby="pm-services">
    <div class="wrap">
      <div class="section-head"><h2 id="pm-services">What we handle for your properties</h2><p>One local handyman for the repairs and upkeep that keep units rented and tenants happy.</p></div>
      <ul class="type-grid type-grid-4">
{svc_html}
      </ul>
    </div>
  </section>

  <section class="alt" aria-labelledby="pm-how">
    <div class="wrap">
      <div class="section-head"><h2 id="pm-how">How work orders work</h2><p>Simple for you and your office staff, from request to done.</p></div>
      <ol class="pm-steps">
{step_html}
      </ol>
      <p class="note pm-areas">Serving rentals in Lexington, Nicholasville, Georgetown, Versailles, Winchester, Richmond and Paris. See all <a href="service-areas.html">service areas</a>.</p>
    </div>
  </section>

{quote_block(root, "Send us a work order", "Property Managers", query="?service=property-maintenance")}"""
    render("property-managers.html", "Handyman for Property Managers & Landlords in Lexington, KY | Busy Beaver",
           "Make-ready repairs, turnovers and work orders for rental properties in Lexington and nearby Kentucky towns. Clear prices, usually the same day.",
           main, root, cta_query="?service=property-maintenance")


def build_pm_service(x):
    root = "../"
    q = "?service=property-maintenance"
    check = lambda items: "\n".join(f'          <li>{icon("i-check")}{esc(i)}</li>' for i in items)
    crumb = f'<a href="{root}property-managers.html">Property Managers</a> <span aria-hidden="true">/</span> '
    others = [y for y in PM_SERVICES if y["slug"] != x["slug"]][:3]
    related = "\n".join(f'        <li><a class="related-card" href="{root}property-managers/{y["slug"]}.html"><strong>{esc(y["name"])}</strong><span>{esc(y["card"])}</span></a></li>' for y in others)
    related += f'\n        <li><a class="related-card" href="{root}property-managers.html"><strong>All property services</strong><span>Everything we handle for landlords and property managers.</span></a></li>'
    build_subservice_custom(x, root, None, q, check, "", crumb=crumb, related=related, path=f"property-managers/{x['slug']}.html",
                            kicker="For property managers", photo="images/pages/property-managers-team.webp")


def build_photo_credits():
    """Author and license for the town photos. CC BY / CC BY-SA photos require a credit somewhere on the site."""
    root = ""
    items = "\n".join(
        f'          <li><strong>{esc(t["name"])}, KY</strong>: {town_credit(t["slug"])}</li>'
        for t in TOWNS if town_credit(t["slug"]))
    main = page_hero(root, [("Photo Credits", "")], "Photo Credits",
                     "Where the town photos on this site come from.", eyebrow="Busy Beaver Handyman",
                     size="sm", actions=()) + f"""

  <section aria-label="Photo credits">
    <div class="wrap">
      <article class="prose legal">
        <p>The photos on our town pages come from Wikimedia Commons and are used under the licenses listed below.</p>
        <ul>
{items}
        </ul>
      </article>
    </div>
  </section>"""
    render("photo-credits.html", "Photo Credits | Busy Beaver Handyman", "Authors and licenses of the town photos used on the Busy Beaver Handyman website.", main, root, noindex=True)


def build_privacy():
    root = ""
    def sec(title, *paras):
        out = f"        <h2>{esc(title)}</h2>\n"
        for p in paras:
            if isinstance(p, list):
                out += "        <ul>" + "".join(f"<li>{x}</li>" for x in p) + "</ul>\n"
            else:
                out += f"        <p>{p}</p>\n"
        return out
    body = (
        '        <p class="updated">Last updated: October 17, 2026</p>\n'
        "        <p>This policy explains what information Busy Beaver Handyman collects through this website, how we use it, and the choices you have. We keep it short and plain.</p>\n"
        + sec("Information you give us",
              "When you request an estimate or contact us, you may give us:",
              ["Your name, phone number and email address",
               "Your town and ZIP code",
               "A description of the work you need",
               "Photos of the job you choose to upload",
               "Whether you claimed a website offer, such as the new customer discount"])
        + sec("Information collected automatically",
              "Like most websites, our hosting provider records basic technical data such as your browser type, device type and the pages you visit. "
              "Our website also saves a small note in your browser so the new customer offer doesn't keep popping up. "
              "If we use analytics or advertising tools such as Google Analytics or Google Ads, they may use cookies to measure visits and ad results. "
              "You can block or delete cookies in your browser settings.")
        + sec("How we use your information",
              ["To reply to your request and prepare an estimate",
               "To schedule and complete the work",
               "To contact you about your job by phone, text or email",
               "To apply offers you claimed",
               "To improve our website and understand which ads bring customers"])
        + sec("Who we share it with",
              "We do not sell your personal information. We share it only with services that help us run the business, such as our website host and form provider, email and phone providers, and advertising and analytics tools. These services may only use it to provide their service to us. We may also share information if the law requires it.")
        + sec("Text messages",
              "If you give us your phone number, we may call or text you about your estimate and job. We don't send marketing texts without your consent. Reply STOP to any text to stop receiving them.")
        + sec("How long we keep it",
              "We keep estimate requests and job records as long as we need them to serve you and keep normal business records, then delete them.")
        + sec("Your choices",
              f'You can ask us to see, correct or delete the personal information we hold about you. Email us at <a data-email href="#" data-email-label></a> or call or text <a data-tel href="#" data-phone></a>.')
        + sec("Children",
              "Our website is meant for adults. We don't knowingly collect information from children under 13.")
        + sec("Changes to this policy",
              "If we update this policy, we'll change the date at the top of this page.")
        + sec("Contact",
              f'Busy Beaver Handyman, Lexington, Kentucky. Email <a data-email href="#" data-email-label></a>, phone <a data-tel href="#" data-phone></a>.')
    )
    main = page_hero(root, [("Privacy Policy", "")], "Privacy Policy",
                     "What we collect when you contact us, how we use it, and your choices.", eyebrow="Busy Beaver Handyman",
                     size="sm", actions=()) + f"""

  <section aria-label="Privacy policy">
    <div class="wrap">
      <article class="prose legal">
{body}      </article>
    </div>
  </section>"""
    render("privacy.html", "Privacy Policy | Busy Beaver Handyman", "How Busy Beaver Handyman collects, uses and protects information you share through our website.", main, root)


ABOUT_APPROACH = [
    ("i-chat", "Clear Communication",
     "Stay informed from your first message to the final walkthrough.",
     "We believe good communication is just as important as quality workmanship. We take the time to understand your project, explain your options, confirm scheduling, and keep you updated throughout the process."),
    ("i-tag", "Upfront Pricing",
     "Know the cost before the work begins.",
     "We provide clear estimates based on the scope of your project. If additional work is needed, we discuss it with you and get your approval before moving forward."),
    ("i-home", "Respect for Your Home",
     "We treat your home with the care it deserves.",
     "We take precautions to protect your floors, furniture, and surrounding areas. Once the work is complete, we clean up the workspace and make sure everything is left in good condition."),
    ("i-check-circle", "Quality Workmanship",
     "Careful repairs and installations built to last.",
     "We pay attention to the details that make a difference, from proper preparation and material selection to the final finishing touches. We check our work before completing each project."),
]

# Real job photos only, one subject per tile. (thumb, full-size image, category, title, alt)
ABOUT_PROJECTS = [
    ("images/pages/about-floating-shelves.webp", "images/work/compare/floating-shelves-after.webp", "Shelving", "Floating wood shelves",
     "Three wood floating shelves mounted on a wall"),
    ("images/pages/about-tv-over-fireplace.webp", "images/work/compare/tv-over-fireplace-after.webp", "TV Mounting", "TV above a fireplace",
     "TV mounted above a fireplace"),
    ("images/installs/gas-fireplace-tv.webp", "images/installs/gas-fireplace-tv.webp", "TV Mounting", "TV above a gas fireplace",
     "Flat-screen TV mounted on a green wall above a white fireplace mantel"),
    ("images/installs/slat-wall-tv-hero.webp", "images/installs/slat-wall-tv-hero.webp", "Accent Wall & TV", "Framed TV on a slat wall",
     "TV in a wood frame mounted on a slat panel wall"),
    ("images/installs/large-living-room-tv.webp", "images/installs/large-living-room-tv.webp", "TV Mounting", "Large living room TV",
     "Large TV mounted on a yellow living room wall"),
    ("images/installs/wood-panel-wall-tv.webp", "images/installs/wood-panel-wall-tv.webp", "TV Mounting", "TV on a wood-paneled wall",
     "TV mounted on a wood-paneled basement wall"),
]

# Short promises under the value cards. Only things that are true for every job.
ABOUT_CHECKS = [
    "Free estimates from photos", "Clear price before we start", "We usually reply the same day",
    "Homes, rentals and businesses", "We clean up before we leave", "Locally owned in Lexington, KY",
]

ABOUT_STEPS = [
    ("Tell Us About Your Project", "Send us a description of what you need, along with a few photos if available."),
    ("Get a Clear Estimate", "We'll review your project, discuss the details, and provide an upfront estimate."),
    ("We Get to Work", "Schedule a convenient time and let us take care of the repairs, installation, and cleanup."),
]


def _img_size(path, fallback=(640, 480)):
    try:
        from PIL import Image
        return Image.open(ROOT / path).size
    except Exception:
        return fallback


def build_about():
    root = ""
    team = "images/services/general-repairs.webp"   # stand-in photo (no mascot or van branding)
    # "Our story" photo: the owner's photo goes in images/pages/about-who.webp; until then the team photo stands in.
    who = "images/pages/about-who.webp" if (ROOT / "images/pages/about-who.webp").exists() else team
    who_alt = "Adjusting a cabinet door hinge with a screwdriver"
    ww, wh = _img_size(who, (1536, 1024))

    cards = "\n".join(f"""        <li><button class="type-card about-card" type="button" data-modal="approach-{i}" aria-haspopup="dialog">
          <span class="type-icon">{icon(ic)}</span>
          <h3>{esc(t)}</h3><p>{esc(short)}</p>
          <span class="about-card-more">Learn more{icon("i-arrow")}</span>
        </button></li>""" for i, (ic, t, short, _) in enumerate(ABOUT_APPROACH, 1))
    modals = "\n".join(f"""  <dialog class="about-modal" id="approach-{i}" aria-labelledby="approach-{i}-title">
    <button class="about-modal-x" type="button" data-modal-close aria-label="Close">{icon("i-x")}</button>
    <span class="type-icon">{icon(ic)}</span>
    <h3 id="approach-{i}-title">{esc(t)}</h3>
    <p class="about-modal-short">{esc(short)}</p>
    <p>{esc(long)}</p>
    <a class="btn btn-yellow" href="#quote">Get a Free Estimate</a>
  </dialog>""" for i, (ic, t, short, long) in enumerate(ABOUT_APPROACH, 1))
    steps = "\n".join(f"""        <li class="about-step rv">
          <span class="about-step-num" aria-hidden="true">{n:02d}</span>
          <h3>{esc(t)}</h3>
          <p>{esc(d)}</p>
        </li>""" for n, (t, d) in enumerate(ABOUT_STEPS, 1))
    shots = []
    for thumb, full, cat, title, alt in ABOUT_PROJECTS:
        w, h = _img_size(thumb)
        shots.append(f"""        <li class="rv"><button class="shot about-shot" type="button" data-full="{root}{full}" data-title="{esc(title)}">
          <img src="{root}{thumb}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{esc(alt)}">
          <span class="shot-caption"><span><span class="shot-tag">{esc(cat)}</span>{esc(title)}</span><span class="shot-zoom">{icon("i-zoom")}</span></span>
        </button></li>""")
    shot_html = "\n".join(shots)

    reviews = (reviews_section(root)
               .replace('class="reviews alt"', 'class="reviews about-sec"', 1)
               .replace('<div class="section-head">', '<div class="section-head center rv">', 1)
               .replace('Reviews</p>', 'Customer reviews</p>', 1)
               .replace('What Our Customers Say.</h2>', 'What Our Customers Say</h2>', 1))

    hero_bg = "images/pages/about-hero.webp" if (ROOT / "images/pages/about-hero.webp").exists() else "images/pages/blog.webp"
    checks = "\n".join(f"          <li>{icon('i-check')}{esc(t)}</li>" for t in ABOUT_CHECKS)
    main = svc_hero(root, "Local People. Quality Work. Honest Service.",
                    "We're a locally owned handyman team in Lexington, fixing, installing and maintaining homes and rental properties across Central Kentucky.",
                    crumb_trail(root, [("About", "")]), "Locally owned in Lexington, KY", hero_bg, variant="about",
                    h1_html='Local People. Quality Work. <span class="u-swoosh">Honest Service.</span>') + f"""

  <section class="about-story-sec" aria-labelledby="about-story-title">
    <div class="wrap">
      <div class="about-story rv">
        <h2 id="about-story-title">The list you keep putting off. <span class="u-swoosh">Handled.</span></h2>
        <p>Busy Beaver Handyman is a locally owned team in Lexington, built on a simple idea: you should be able to hand one crew the whole list. The loose railing, the TV still leaning against the wall, the door that sticks, the drywall patch left over from the last move.</p>
        <p>Send the list with a few photos and you get a clear price before anything is scheduled, usually the same day. We show up when we say we will, and we tell you straight what a job costs.</p>
        <p>We work for homeowners, renters, landlords, property managers and small businesses across Central Kentucky. Our job is simple: get the small jobs done, so they stop sitting on your list.</p>
        <div class="about-quick-actions">
          <a class="btn btn-primary" data-tel href="#">{icon("i-phone")}Call <span data-phone></span></a>
          <a class="btn btn-outline-dark" href="sms:{PHONE_TEL}">{icon("i-chat")}Text us</a>
          <a class="btn btn-outline-dark" href="#quote">Get a Free Estimate</a>
        </div>
      </div>
    </div>
  </section>

  <section class="about-sec about-who" aria-labelledby="about-title">
    <div class="wrap about-who-grid">
      <div class="about-who-copy rv">
        <p class="eyebrow">Our story</p>
        <h2 id="about-title">Meet Busy Beaver Handyman</h2>
        <p>Every home has a list of things that need attention. We make getting them done easy.</p>
        <p>We serve homeowners, renters, landlords, property managers and businesses across Central Kentucky.</p>
        <p>One repair or a full list, we arrive prepared, keep you informed and leave the space clean.</p>
        <a class="btn btn-outline-dark about-arrow-btn" href="{root}services.html">Explore Our Services{icon("i-arrow")}</a>
      </div>
      <figure class="about-who-photo rv rv-right">
        <img src="{root}{who}" width="{ww}" height="{wh}" loading="lazy" decoding="async" alt="{esc(who_alt)}">
      </figure>
    </div>
  </section>

  <section class="about-sec alt" aria-labelledby="approach-title">
    <div class="wrap">
      <div class="section-head center rv"><p class="eyebrow">Our values</p><h2 id="approach-title">What You Can Expect From Us</h2></div>
      <ul class="type-grid type-grid-4 about-cards">
{cards}
      </ul>
      <ul class="about-checks rv">
{checks}
      </ul>
    </div>
{modals}
  </section>

  <section class="about-sec about-how" aria-labelledby="how-title">
    <div class="wrap">
      <div class="section-head center rv"><p class="eyebrow">How it works</p><h2 id="how-title">Getting Things Done Is Simple.</h2></div>
      <ol class="about-steps">
{steps}
      </ol>
    </div>
  </section>

  <section class="about-sec alt" aria-labelledby="work-title">
    <div class="wrap">
      <div class="section-head center rv"><p class="eyebrow">Our work</p><h2 id="work-title">Real Projects. Real Results.</h2><p>A closer look at the work we do for homeowners and property managers throughout Central Kentucky.</p></div>
      <ul class="about-gallery">
{shot_html}
      </ul>
      <div class="about-more rv"><a class="btn btn-outline-dark about-arrow-btn" href="{root}our-work.html">View All Projects{icon("i-arrow")}</a></div>
    </div>
  </section>

  {reviews}"""
    render("about.html", "About | Busy Beaver Handyman, Lexington KY",
           "Busy Beaver Handyman is a local handyman service for homes in Lexington and nearby Central Kentucky towns.",
           main, root)


# Runs before anything else on /thank-you, including the Google tag that Netlify injects at the end of <head>.
# The Google Ads conversion fires on any page view of /thank-you, so the page only stays when our form
# script has just confirmed a successful submission (one-time flag in sessionStorage). Direct visits,
# refreshes and back/forward visits stop loading here, before the Google tag is requested, and go home.
THANK_YOU_GUARD = r"""<script>
(function () {
  var t = null, nav = {};
  try { t = sessionStorage.getItem("bb-lead"); sessionStorage.removeItem("bb-lead"); } catch (e) {}
  try { nav = performance.getEntriesByType("navigation")[0] || {}; } catch (e) {}
  var fresh = t && Date.now() - Number(t) < 10 * 60 * 1000 && nav.type !== "reload" && nav.type !== "back_forward";
  // Fallback when our script didn't run: the browser posted the form itself straight from a form page
  var posted = !t && nav.type === "navigate" && /^\/(request-estimate|contact)(\.html)?$/.test(
    (function () { try { var r = new URL(document.referrer); return r.origin === location.origin ? r.pathname : ""; } catch (e) { return ""; } })());
  if (fresh || posted) return;
  window["ga-disable-AW-18621350215"] = true;
  try { window.stop(); } catch (e) {}
  location.replace("/");
})();
</script>
"""


def build_thank_you():
    # Absolute paths: Netlify serves this from the site root
    root = "/"
    picks = POSTS_SORTED[:3]
    main = hero(root, "Thanks! Your request is in.", "We'll review your job and usually reply the same day.",
                button=("Back to Home", f"{root}index.html")) + f"""

  <section aria-labelledby="ty-next">
    <div class="wrap">
      <div class="section-head"><h2 id="ty-next">What happens next</h2></div>
      <ol class="ty-steps">
        <li><strong>We review your photos and details</strong><span>Usually the same day.</span></li>
        <li><strong>You get a clear price</strong><span>By text, call or email, whichever you gave us.</span></li>
        <li><strong>You pick a time</strong><span>We show up, get it done and clean up.</span></li>
      </ol>
      <p class="ty-call">Need it sooner? Call or text <a data-tel href="#" data-phone></a>.</p>
      <p class="ty-offer" data-offer-only>Claimed the new customer deal? It's noted on your request. You'll see $50 off your first job.</p>
    </div>
  </section>

  <section class="alt" aria-labelledby="ty-read">
    <div class="wrap">
      <div class="section-head"><h2 id="ty-read">While you wait</h2><p>A few tips homeowners find useful.</p></div>
{post_cards(root, picks)}
    </div>
  </section>
"""
    render("thank-you.html", "Thank You | Busy Beaver Handyman", "Your estimate request was received.", main, root, noindex=True,
           head_first=THANK_YOU_GUARD)


# ---------- dedicated estimate page (/request-estimate) ----------

# Choices in the "Service needed" list. ?service=<slug> in the link picks one (see SERVICE_NAMES in estimate.js).
ESTIMATE_SERVICES = ["Not sure yet / several jobs", "General Home Repairs", "TV Mounting", "Furniture Assembly", "Drywall Repair",
                     "Painting", "Doors & Locks", "Lights & Fixtures", "Faucets & Toilets", "Shelving & Wall Hanging",
                     "Garage Doors", "Gutter Cleaning", "Junk Removal", "Property Maintenance"]


def build_request_estimate():
    """One short form: name, phone, address, optional job details and email, service list."""
    root = ""
    options = "".join(f'<option>{esc(o)}</option>' for o in ESTIMATE_SERVICES)
    main = f"""  <div class="est-wrap">
    <noscript><p class="est-noscript">This form needs JavaScript. You can also call or text us at <a data-tel href="#" data-phone></a>.</p></noscript>
    <!-- Netlify Forms "estimate": every field below is declared here so Netlify stores it. -->
    <form class="est est-simple" id="est-form" name="estimate" method="POST" action="/thank-you" data-netlify="true" netlify-honeypot="bot-field" novalidate>
      <input type="hidden" name="form-name" value="estimate">
      <input type="hidden" name="page" id="f-page" value="Request estimate page">
      <input type="hidden" name="offer" id="f-offer">
      <div class="vh" aria-hidden="true"><label>Leave this empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></div>

      <p class="est-kicker">Free estimate</p>
      <h1 id="h-est" tabindex="-1">Get your free estimate.</h1>
      <p class="est-sub">Tell us what needs doing and where. We'll get back to you, usually the same day.</p>

      <div class="est-offer" id="est-offer" hidden><span>{icon("i-tag")}New customer offer applied: <strong>$50 off your first job</strong></span><button type="button" id="est-offer-remove">Remove</button></div>

      <div class="est-field">
        <label for="f-name">Your name <span class="est-req" aria-hidden="true">*</span></label>
        <input id="f-name" name="name" type="text" autocomplete="name" required placeholder="Full name" aria-describedby="e-name">
        <p class="est-error" id="e-name" aria-live="polite"></p>
      </div>
      <div class="est-field">
        <label for="f-phone">Phone number <span class="est-req" aria-hidden="true">*</span></label>
        <input id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required placeholder="(859) 000-0000" aria-describedby="e-phone">
        <p class="est-error" id="e-phone" aria-live="polite"></p>
      </div>
      <div class="est-field">
        <label for="f-address">Address <span class="est-req" aria-hidden="true">*</span></label>
        <input id="f-address" name="address" type="text" autocomplete="street-address" required placeholder="Street, city, ZIP" aria-describedby="e-address">
        <p class="est-error" id="e-address" aria-live="polite"></p>
      </div>
      <div class="est-field">
        <label for="f-details">What needs to be done? <span class="est-opt">(optional)</span></label>
        <textarea id="f-details" name="details" rows="3" placeholder="For example: mount a TV, fix a door, patch a wall…"></textarea>
      </div>
      <div class="est-field">
        <label for="f-email">Email <span class="est-opt">(optional)</span></label>
        <input id="f-email" name="email" type="email" inputmode="email" autocomplete="email" aria-describedby="e-email">
        <p class="est-error" id="e-email" aria-live="polite"></p>
      </div>
      <div class="est-field">
        <label for="f-services">Service needed</label>
        <select id="f-services" name="services">{options}</select>
      </div>

      <div class="est-actions">
        <button class="est-submit" type="submit" id="est-submit">Get my free estimate{icon("i-arrow")}</button>
      </div>
      <p class="est-status" id="est-status" role="alert"></p>
      <p class="est-consent">We use your details only to answer this request. No promotional messages. <a href="{root}privacy.html">Privacy Policy</a></p>
      <p class="est-talk">{icon("i-phone")}Prefer to talk? <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></p>
    </form>
  </div>"""
    render("request-estimate.html", "Request a Free Estimate | Busy Beaver Handyman",
           "Request a free handyman estimate from Busy Beaver Handyman in Lexington and Central Kentucky. Leave your name, phone and address and we'll get back to you.",
           main, root, noindex=True, minimal=True)


# ---------- our work page ----------

# Install videos: (file in images/videos/, poster image, title). Files that don't exist yet are skipped.
VIDEOS = [
    ("fireplace-tv-timelapse.mp4", "fireplace-tv-timelapse.webp", "Time-lapse: mounting a TV above a fireplace"),
]


# Our Work gallery: one card per real job. (thumbnail, full-size image, w, h, filter tags, title, alt)
# Before & after jobs show the finished photo as the thumbnail and open the side-by-side image.
WORK_GALLERY = [
    ("work/jobs/shiplap-fireplace-wall-sm", "work/jobs/shiplap-fireplace-wall", 600, 800, ['walls'], "Shiplap wall with an electric fireplace",
     "Black shiplap feature wall with a long electric fireplace, a wood mantel and a recessed niche above it"),
    ("installs/gas-fireplace-tv", "installs/gas-fireplace-tv", 900, 1200, ["tv"], "TV above a gas fireplace",
     "Flat-screen TV mounted on a green wall above a white fireplace mantel"),
    ("work/jobs/ceiling-fan-remote-sm", "work/jobs/ceiling-fan-remote", 600, 786, ['fixtures'], "Ceiling fan with a remote",
     "Black five-blade ceiling fan with a light, installed on a green ceiling, remote control in hand"),
    ("work/jobs/deck-boards-replaced-sm", "work/jobs/deck-boards-replaced", 800, 600, ["repairs"], "Deck boards replaced",
     "Porch deck with worn gray boards and new pressure-treated boards replaced"),
    ("work/jobs/mailbox-post-front-yard-sm", "work/jobs/mailbox-post-front-yard", 600, 783, ['outdoor'], "Mailbox on a decorative post",
     "Black mailbox on a decorative post set at the front walk of a stone house"),
    ("work/jobs/l-shaped-desk-assembly-sm", "work/jobs/l-shaped-desk-assembly", 600, 800, ["assembly"], "L-shaped desk and office chair",
     "Assembled L-shaped desk with a monitor shelf and a mesh office chair in an office"),
    ("work/jobs/smart-keypad-lock-sm", "work/jobs/smart-keypad-lock", 600, 800, ['doors'], "Keypad smart lock",
     "Keypad smart lock and lever handle installed on a blue front door"),
    ("work/jobs/porch-handrail-sm", "work/jobs/porch-handrail", 600, 800, ["repairs"], "Handrail at the front step",
     "Black metal handrail installed at a front step next to a brick wall"),
    ("work/compare/floating-shelves-after", "work/floating-shelves", 636, 753, ["walls", "ba"], "Three floating shelves",
     "Three wood floating shelves installed on a wall next to a window"),
    ("work/jobs/christmas-lights-ladder-sm", "work/jobs/christmas-lights-ladder", 600, 800, ['outdoor'], "Christmas lights on the roofline",
     "Ladder against a brick and stone house while Christmas lights are hung along the roofline"),
    ("work/jobs/wall-sconces-mirror-sm", "work/jobs/wall-sconces-mirror", 800, 600, ["fixtures", "walls"], "Wall sconces and a mirror",
     "Two black wall sconces installed on each side of an arched mirror"),
    ("work/jobs/white-desk-assembly-sm", "work/jobs/white-desk-assembly", 600, 761, ['assembly'], "Desk and chair assembly",
     "Assembled white desk with chrome legs and a matching office chair"),
    ("work/jobs/deck-stair-framing-sm", "work/jobs/deck-stair-framing", 609, 800, ["repairs"], "Deck and stair framing",
     "New pressure-treated deck with stairs and railing posts going up at the back door"),
    ("work/compare/tv-over-fireplace-after", "work/tv-over-fireplace", 638, 749, ["tv", "ba"], "TV over the mantel",
     "TV mounted above a white fireplace mantel between two windows"),
    ("work/jobs/closet-shelves-sm", "work/jobs/closet-shelves", 600, 800, ['walls'], "Shelves in a closet nook",
     "Three dark shelves installed on brackets inside a white closet nook"),
    ("work/jobs/smart-lock-fingerprint-sm", "work/jobs/smart-lock-fingerprint", 600, 800, ["doors"], "Fingerprint smart lock",
     "Smart lock with a fingerprint reader installed on a black front door"),
    ("work/jobs/commercial-door-closer-sm", "work/jobs/commercial-door-closer", 600, 800, ['doors'], "Commercial door closer",
     "Silver commercial door closer installed at the top of a door"),
    ("work/jobs/over-toilet-cabinet-sm", "work/jobs/over-toilet-cabinet", 600, 800, ['assembly'], "Over-the-toilet bathroom cabinet",
     "Wood over-the-toilet cabinet with an arched top and glass doors, assembled in a bathroom"),
    ("work/jobs/patio-furniture-assembly-sm", "work/jobs/patio-furniture-assembly", 800, 600, ["assembly", "outdoor"], "Patio dining set assembly",
     "Assembled glass patio table and six chairs on an apartment balcony"),
    ("installs/slat-wall-tv-hero", "work/slat-wall-tv", 640, 575, ["tv", "ba"], "Framed TV on a slat wall",
     "TV in a wood frame mounted on a slat panel wall"),
    ("work/jobs/large-art-hanging-sm", "work/jobs/large-art-hanging", 600, 800, ['walls'], "Large painting hung level",
     "Large colorful canvas painting hung on a living room wall"),
    ("work/jobs/wall-mount-mailbox-sm", "work/jobs/wall-mount-mailbox", 600, 800, ["outdoor"], "Wall-mounted mailbox",
     "Ornate dark bronze wall-mounted mailbox installed on brick by a front door"),
    ("work/jobs/three-blade-ceiling-fan-sm", "work/jobs/three-blade-ceiling-fan", 600, 800, ['fixtures'], "Three-blade ceiling fan",
     "Black three-blade ceiling fan with a light kit installed in a bedroom"),
    ("work/jobs/crawl-space-door-sm", "work/jobs/crawl-space-door", 600, 800, ["repairs"], "New crawl space door",
     "New plywood crawl space door with a frame, hinges, handle and latch in a brick foundation"),
    ("work/jobs/mailbox-post-street-sm", "work/jobs/mailbox-post-street", 600, 779, ['outdoor'], "Curbside mailbox post",
     "Black mailbox on a post along a neighborhood street"),
    ("work/jobs/vanity-dresser-assembly-sm", "work/jobs/vanity-dresser-assembly", 600, 800, ["assembly"], "Vanity dresser with mirror",
     "Black gloss vanity dresser with a lighted mirror, assembled in a bedroom"),
    ("installs/large-living-room-tv", "installs/large-living-room-tv", 1200, 900, ["tv"], "Large living room TV",
     "Large TV mounted on a yellow living room wall"),
    ("work/jobs/christmas-lights-roofline-sm", "work/jobs/christmas-lights-roofline", 600, 800, ['outdoor'], "Holiday lights on a two-story home",
     "Ladder set up at a two-story brick and stone house for hanging holiday lights"),
    ("work/jobs/cat-tree-assembly-sm", "work/jobs/cat-tree-assembly", 600, 800, ["assembly"], "Cat tree assembly",
     "Tall cat tree with woven basket perches, assembled against a wall"),
    ("work/jobs/garbage-disposal-sm", "work/jobs/garbage-disposal", 600, 800, ['fixtures'], "Garbage disposal install",
     "New garbage disposal installed under a kitchen sink"),
    ("work/jobs/smart-lock-inside-sm", "work/jobs/smart-lock-inside", 600, 800, ["doors"], "Smart lock, inside view",
     "Inside unit of a smart deadbolt with a thumb turn on a white door"),
    ("work/jobs/door-lock-cylinder-sm", "work/jobs/door-lock-cylinder", 600, 800, ['doors'], "Door lock cylinder swap",
     "Lock cylinder removed from a patio door during a lock change"),
    ("work/jobs/bed-and-desk-assembly-sm", "work/jobs/bed-and-desk-assembly", 600, 800, ["assembly"], "Bed frame and desk assembly",
     "Assembled red and black bed frame and matching desk in a bedroom"),
    ("work/jobs/rotted-deck-board-sm", "work/jobs/rotted-deck-board", 600, 800, ["repairs"], "Rotted deck board, before repair",
     "Weathered deck boards with a rotted section broken through, before replacement"),
    ("installs/slat-wall-green-hero", "installs/slat-wall-green-hero", 640, 481, ["tv"], "TV on a wood slat accent wall",
     "TV mounted on a wood slat accent wall next to a dark green wall"),
    ("work/compare/bedroom-tv-after", "work/bedroom-tv", 638, 749, ["tv", "ba"], "Bedroom TV above a dresser",
     "TV mounted on a bedroom wall above a dark dresser"),
    ("installs/wood-panel-wall-tv", "installs/wood-panel-wall-tv", 900, 1200, ["tv"], "TV on a wood-paneled wall",
     "TV mounted on a wood-paneled basement wall"),
    ("installs/small-living-room-tv", "installs/small-living-room-tv", 900, 1200, ["tv"], "TV in a small living room",
     "TV mounted on a beige wall in a small living room"),
]
WORK_FILTERS = [("all", "All work"), ("tv", "TV mounting"), ("walls", "Walls & shelves"), ("fixtures", "Fans & fixtures"),
                ("doors", "Doors & locks"), ("assembly", "Assembly"), ("repairs", "Decks & repairs"), ("outdoor", "Outdoor"),
                ("ba", "Before & after")]
WORK_TAG_LABEL = {"tv": "TV mounting", "walls": "Walls & shelves", "fixtures": "Fans & fixtures", "doors": "Doors & locks",
                  "assembly": "Assembly", "repairs": "Decks & repairs", "outdoor": "Outdoor"}


def work_filter_gallery(root):
    chips = "\n".join(
        f'        <button class="wf-chip" type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{esc(t)}</button>'
        for k, t in WORK_FILTERS)
    cards = []
    for thumb, full, w, h, tags, title, alt in WORK_GALLERY:
        ba = "ba" in tags
        label = "Before &amp; after" if ba else esc(WORK_TAG_LABEL[tags[0]])
        cards.append(f"""        <li class="wg-item" data-tags="{' '.join(tags)}"><button class="shot wg-card" type="button" data-full="{root}images/{full}.webp" data-title="{esc(title + (': before and after' if ba else ''))}">
          <span class="wg-photo"><img src="{root}images/{thumb}.webp" width="{w}" height="{h}" loading="lazy" alt="{esc(alt)}">
            <span class="wg-tag">{label}</span><span class="wg-zoom" aria-hidden="true">{icon("i-zoom")}</span></span>
          <span class="wg-title">{esc(title)}</span>
        </button></li>""")
    return f"""      <div class="wf-bar" role="group" aria-label="Filter photos">
{chips}
      </div>
      <p class="wf-count" aria-live="polite"><span data-wf-count>{len(WORK_GALLERY)}</span> photos · <span data-wf-label>All work</span></p>
      <ul class="wg-grid">
{chr(10).join(cards)}
      </ul>"""


def build_our_work():
    root = ""
    vids = [v for v in VIDEOS if (ROOT / "images" / "videos" / v[0]).exists()]
    video_html = ""
    if len(vids) == 1:
        video_html = f"""

  <section aria-labelledby="videos-title">
    <div class="wrap">
{video_feature(root, vids[0], "Watch a TV go up over a fireplace.", "A real install in Central Kentucky, sped up. Planned, mounted level and finished clean.").replace("<h2>", '<h2 id="videos-title">')}
    </div>
  </section>"""
    elif vids:
        cards = "\n".join(
            f'        <li><figure class="video-card"><video controls playsinline preload="none" poster="{root}images/videos/{esc(poster)}">'
            f'<source src="{root}images/videos/{esc(f)}" type="video/mp4"></video><figcaption>{esc(t)}</figcaption></figure></li>'
            for f, poster, t in vids)
        video_html = f"""

  <section aria-labelledby="videos-title">
    <div class="wrap">
      <div class="section-head"><p class="eyebrow">{icon("s-tv")}On the job</p><h2 id="videos-title">Watch us work.</h2><p>Short clips from real installs around Lexington.</p></div>
      <ul class="video-grid">
{cards}
      </ul>
    </div>
  </section>"""
    main = svc_hero(root, "Real Work. Real Results.",
                    "Photos from real jobs in homes and businesses around Lexington and Central Kentucky. TV mounts, ceiling fans, locks, shelves, mailboxes and more.",
                    crumb_trail(root, [("Our Work", "")]), "Our work", "images/pages/home-hero.webp") + f"""

  <section class="wg-section" aria-labelledby="gallery-title">
    <div class="wrap">
      <div class="section-head"><h2 id="gallery-title">Recent jobs around Lexington.</h2>
        <p>Pick a type of job, then tap any photo to see it full size.</p></div>
{work_filter_gallery(root)}
    </div>
  </section>""" + video_html + f"""

  <section class="alt" aria-labelledby="proj-title">
    <div class="wrap">
      <div class="section-head"><h2 id="proj-title">Project stories.</h2><p>What we did on each job, step by step, with the before and after photos.</p></div>
{project_cards(root, PROJECTS).replace('class="proj-cards"', 'class="proj-cards proj-cards-4"', 1)}
    </div>
  </section>

{cta_band(root, "Let's look at your project.", "Send a few photos and get a clear price. Free, no obligation.", "")}"""
    render("our-work.html", "Our Work: Before & After Photos | Busy Beaver Handyman, Lexington KY",
           "Before and after photos of real handyman jobs by Busy Beaver Handyman in Lexington and Central Kentucky: TV mounting, ceiling fans, door locks, decks, furniture assembly, mailboxes and more.",
           main, root, footer_cta=False)


def build_404():
    root = "/"
    main = hero(root, "Sorry, we can't find that page.", "The link may be old or mistyped.",
                button=("Back to Home", f"{root}index.html")) + f"""

  <section aria-label="Popular pages">
    <div class="wrap">
      <ul class="chips">
        <li><a href="{root}services.html">Services</a></li>
        <li><a href="{root}our-work.html">Our Work</a></li>
        <li><a href="{root}service-areas.html">Service areas</a></li>
        <li><a href="{root}contact.html">Contact</a></li>
        <li><a href="#quote">Get a Free Estimate</a></li>
      </ul>
    </div>
  </section>"""
    render("404.html", "Page Not Found | Busy Beaver Handyman", "This page could not be found.", main, root, noindex=True)


# ---------- SEO pages: specific services, town + service pages, projects, FAQ ----------

def page_index():
    """Name and one-line description for every content page, keyed by root-relative path."""
    idx = {
        "services.html": ("All services", "Everything we fix, install and maintain."),
        "service-areas.html": ("Service areas", "Lexington and the towns across Central Kentucky."),
        "our-work.html": ("Our work", "Before and after photos from real jobs."),
        "property-managers.html": ("Property managers", "Work orders, turnovers and upkeep for rentals."),
        "faq.html": ("Handyman FAQ", "Pricing, booking, services and service area."),
        "blog.html": ("Homeowner tips", "Guides and checklists from our blog."),
    }
    for s in SERVICES:
        idx[f"services/{s['slug']}.html"] = (s["name"], s["card"])
    for x in SUBSERVICES + EXTRA_SERVICES:
        idx[f"services/{x['slug']}.html"] = (x["name"], x["card"])
    for x in PM_SERVICES:
        idx[f"property-managers/{x['slug']}.html"] = (x["name"], x["card"])
    for t in TOWNS:
        idx[f"service-areas/{t['slug']}.html"] = (f"Handyman in {t['name']}", t["county"])
    for x in CITY_SERVICES:
        idx[f"service-areas/{x['town']}/{x['slug']}.html"] = (x["title"].replace(", KY", ""), x["lede"][:110].rsplit(" ", 1)[0] + "…")
    for p in PROJECTS:
        idx[f"projects/{p['slug']}.html"] = (p["title"], "Project: " + p["service"])
    for p in POSTS:
        idx[f"blog/{p['slug']}.html"] = (p["title"], f"{p['category']} · {read_time(p)} min read")
    return idx


def rel_cards(root, paths):
    idx = page_index()
    out = []
    for p in paths:
        if _paused_path(p):
            continue
        if p not in idx:
            raise KeyError(f"related link to unknown page: {p}")
        name, card = idx[p]
        out.append(f'        <li><a class="related-card" href="{root}{p}"><strong>{esc(name)}</strong><span>{esc(card)}</span></a></li>')
    return "\n".join(out)


def link_cards(root, items, heading, hid, sub="", alt=False):
    """A titled section of related-card links: items are root-relative paths."""
    if not items:
        return ""
    head_sub = f"<p>{esc(sub)}</p>" if sub else ""
    return f"""

  <section{' class="alt"' if alt else ""} aria-labelledby="{hid}">
    <div class="wrap">
      <div class="section-head"><h2 id="{hid}">{esc(heading)}</h2>{head_sub}</div>
      <ul class="related-grid related-grid-3">
{rel_cards(root, items)}
      </ul>
    </div>
  </section>"""


def project_cards(root, projects):
    items = "\n".join(f"""        <li><a class="proj-card" href="{root}projects/{p['slug']}.html">
          <img src="{root}images/work/{p['image']}.webp" width="1283" height="753" loading="lazy" alt="">
          <span class="proj-body"><span class="shot-tag">{esc(p['service'])}</span><strong>{esc(p['title'])}</strong><span>{esc(p['summary'])}</span></span>
        </a></li>""" for p in projects)
    return f'      <ul class="proj-cards">\n{items}\n      </ul>'


def town_meta(t):
    d = t.get("meta") or f"Local handyman in {t['name']}, KY: home repairs, drywall, painting, TV mounting, assembly and upkeep. Free estimates from photos."
    return d if len(d) <= 160 else d[:157].rsplit(" ", 1)[0] + "…"


def town_photo(slug):
    """A town's own photo goes in images/towns/<slug>.webp; until then the shared aerial photo stands in."""
    own = f"images/towns/{slug}.webp"
    return own if (ROOT / own).exists() else "images/pages/service-areas.webp"


def town_credit(slug):
    """Author and license line for a town photo (required for CC BY / CC BY-SA photos)."""
    c = TOWN_PHOTOS.get(slug)
    if not c or not (ROOT / f"images/towns/{slug}.webp").exists():
        return ""
    lic = f'<a href="{esc(c["license_url"])}" rel="noopener" target="_blank">{esc(c["license"])}</a>' if c.get("license_url") else esc(c["license"])
    return f'Photo: <a href="{esc(c["source_url"])}" rel="noopener" target="_blank">{esc(c["title"])}</a> by {esc(c["author"])}, {lic}, via {esc(c["site"])}'


def build_town(t):
    root = "../"
    local = "\n".join(f"        <p>{esc(p)}</p>" for p in t["local"])
    nearby = town_links(root, t["nearby"])
    faqs = list(t.get("faqs", [])) + [
        (f"How soon can you get to {t['name']}?", "We usually reply the same day, then offer you the next open time that fits your schedule."),
        (f"What jobs do you do in {t['name']}?", "Repairs, drywall, painting, TV mounting, furniture assembly, doors and locks, light fixtures, gutter cleaning, junk removal and the smaller installs listed on our services page. If you're not sure, send a photo and ask."),
    ]
    local_pages = [f"service-areas/{t['slug']}/{x['slug']}.html" for x in CITY_SERVICES if x["town"] == t["slug"]]
    more = ["services/" + x["slug"] + ".html" for x in EXTRA_SERVICES][:9]
    louisville = t["slug"] == "louisville-ky"
    line = (f"Repairs, installs and upkeep for homes and rentals in {t['name']}. "
            "Send a few photos and get a clear price, usually the same day.")
    line = t.get("hero_line") or line
    # Optional town-specific blocks (sections, areas we cover, job photos)
    extra = ""
    for h2, paras, items in t.get("sections", []):
        ps = "\n".join(f"        <p>{esc(x)}</p>" for x in paras)
        lis = ("\n        <ul class=\"checklist checklist-1\">\n" + "\n".join(f'          <li>{icon("i-check")}{esc(i)}</li>' for i in items) + "\n        </ul>") if items else ""
        extra += f"\n        <h2>{esc(h2)}</h2>\n{ps}{lis}"
    if t.get("areas"):
        extra += f"\n        <h2>Where we work in and around {esc(t['name'])}</h2>\n        <ul class=\"checklist checklist-1\">\n" + "\n".join(f'          <li>{icon("i-pin")}{esc(a)}</li>' for a in t["areas"]) + "\n        </ul>"
    if t.get("photos"):
        shots = photo_strip(root, t["photos"])
        shots = shots[shots.index("<ul"):shots.rindex("</ul>") + 5]
        extra += f"\n        <h2>Photos from our jobs</h2>\n        <p>A few recent installs and repairs. More on our <a href=\"{root}our-work.html\">Our Work</a> page.</p>\n      {shots}"
    main = svc_hero(root, t["title"], line, crumb_trail(root, [("Service Areas", f"{root}service-areas.html"), (f"{t['name']}, KY", "")]),
                    "Free estimates · Same-day replies", town_photo(t["slug"]), variant="green") + f"""

  <section aria-labelledby="local-title">
    <div class="wrap content-grid">
      <div class="prose">
        <h2 id="local-title">{"Local handyman" if louisville else "Handyman help"} in {esc(t['name'])}</h2>
{local}{extra}
      </div>
{aside_card(root)}
    </div>
  </section>

  <section class="alt" aria-labelledby="popular-title">
    <div class="wrap">
      <div class="section-head"><h2 id="popular-title">Popular jobs in {esc(t['name'])}</h2></div>
{service_cards(root, t["popular"])}
      <div class="services-foot"><a class="btn btn-outline-dark" href="{root}services.html">See all services</a></div>
    </div>
  </section>{link_cards(root, local_pages, f"{t['name']} service pages", "local-pages-title", f"Details for the jobs we're asked about most in {t['name']}.")}{link_cards(root, more, "Smaller installs and repairs", "more-svc-title", "Jobs that don't need a big project to be worth a visit.", alt=not local_pages)}

  <section{' class="alt"' if local_pages else ""} aria-labelledby="proj-title">
    <div class="wrap">
      <div class="section-head"><h2 id="proj-title">Recent work around Central Kentucky</h2><p>Real before and after photos from our jobs.</p></div>
{project_cards(root, PROJECTS[:3])}
    </div>
  </section>

{faq_block(faqs, f"{t['name']} handyman questions")}

  <section aria-labelledby="nearby-title">
    <div class="wrap">
      <div class="section-head"><h2 id="nearby-title">Nearby towns we serve</h2></div>
{nearby}
    </div>
  </section>{town_fix_grid(root, t)}

{quote_block(root, f"Get a quote in {t['name']}", t["name"], town=t["name"])}"""
    title = t.get("seo_title") or f"{t['title']} | Home Repairs | Busy Beaver"
    render(f"service-areas/{t['slug']}.html", title, town_meta(t), main, root)


# Real job photos (images/work/jobs/) shown on the matching service pages, first in the strip
_J = "images/work/jobs/"
JOB_PHOTOS = {
    "ceiling-fan-installation": [(_J + "ceiling-fan-remote.webp", "Five-blade ceiling fan with a light and remote, installed on a green ceiling"),
                                 (_J + "three-blade-ceiling-fan.webp", "Black three-blade ceiling fan with a light kit in a bedroom")],
    "lights-and-fixtures": [(_J + "wall-sconces-mirror.webp", "Two black wall sconces installed on each side of an arched mirror"),
                            (_J + "ceiling-fan-remote.webp", "Five-blade ceiling fan with a light and remote, installed on a green ceiling"),
                            (_J + "three-blade-ceiling-fan.webp", "Black three-blade ceiling fan with a light kit in a bedroom")],
    "mailbox-installation": [(_J + "wall-mount-mailbox.webp", "Ornate wall-mounted mailbox installed on brick by a front door"),
                             (_J + "mailbox-post-front-yard.webp", "Black mailbox on a decorative post at the front walk"),
                             (_J + "mailbox-post-street.webp", "Black mailbox on a post along a neighborhood street")],
    "christmas-light-installation": [(_J + "christmas-lights-ladder.webp", "Hanging Christmas lights along the roofline of a brick home"),
                                     (_J + "christmas-lights-roofline.webp", "Ladder set up at a two-story home for holiday lights")],
    "smart-home-installation": [(_J + "smart-lock-fingerprint.webp", "Fingerprint smart lock installed on a black front door"),
                                (_J + "smart-keypad-lock.webp", "Keypad smart lock installed on a blue front door"),
                                (_J + "smart-lock-inside.webp", "Inside unit of a smart deadbolt on a white door")],
    "doors-and-locks": [(_J + "smart-lock-fingerprint.webp", "Fingerprint smart lock installed on a black front door"),
                        (_J + "commercial-door-closer.webp", "Commercial door closer installed at the top of a door"),
                        (_J + "crawl-space-door.webp", "New crawl space door with hinges, handle and latch")],
    "furniture-assembly": [(_J + "vanity-dresser-assembly.webp", "Black gloss vanity dresser with a lighted mirror, assembled"),
                           (_J + "bed-and-desk-assembly.webp", "Bed frame and matching desk assembled in a bedroom"),
                           (_J + "cat-tree-assembly.webp", "Tall cat tree with woven basket perches, assembled")],
    "office-furniture-assembly": [(_J + "l-shaped-desk-assembly.webp", "Assembled L-shaped desk and mesh office chair in an office"),
                                  (_J + "white-desk-assembly.webp", "Assembled white desk with chrome legs and a matching office chair")],
    "bathroom-accessory-installation": [(_J + "over-toilet-cabinet.webp", "Over-the-toilet bathroom cabinet with an arched top, assembled and secured")],
    "shelf-installation": [(_J + "closet-shelves.webp", "Three dark shelves on brackets inside a white closet nook")],
    "finish-carpentry": [(_J + "shiplap-fireplace-wall.webp", "Black shiplap feature wall with an electric fireplace and wood mantel")],
    "mirror-installation": [(_J + "wall-sconces-mirror.webp", "Arched mirror hung level between two wall sconces"),
                            (_J + "large-art-hanging.webp", "Large canvas painting hung level on a living room wall")],
    "outdoor-furniture-assembly": [(_J + "patio-furniture-assembly.webp", "Glass patio table and six chairs assembled on a balcony")],
    "deck-porch-repair": [(_J + "deck-boards-replaced.webp", "Porch deck with new pressure-treated boards replaced"),
                          (_J + "deck-stair-framing.webp", "New deck with stairs and railing posts going up"),
                          (_J + "rotted-deck-board.webp", "Rotted deck board broken through, before the repair")],
    "crawl-space-door-repair": [(_J + "crawl-space-door.webp", "New plywood crawl space door with a frame, hinges, handle and latch")],
    "general-repairs": [(_J + "porch-handrail.webp", "Black metal handrail installed at a front step"),
                        (_J + "deck-boards-replaced.webp", "Porch deck with new boards replaced"),
                        (_J + "crawl-space-door.webp", "New crawl space door with hinges and a latch")],
    "senior-home-maintenance": [(_J + "porch-handrail.webp", "Black metal handrail installed at a front step for safer steps")],
    "faucet-toilet-repair": [(_J + "garbage-disposal.webp", "New garbage disposal installed under a kitchen sink")],
    "commercial-handyman-services": [(_J + "commercial-door-closer.webp", "Commercial door closer installed on an office door"),
                                     (_J + "closet-shelves.webp", "Shelves installed in a closet nook at a business")],
}


def job_photos(slug, existing=None):
    """Real job photos for a page first, then any photos it already lists (no repeats, at most 3)."""
    out, seen = [], set()
    for src, alt in JOB_PHOTOS.get(slug, []) + list(existing or []):
        if src not in seen:
            seen.add(src)
            out.append((src, alt))
    return out[:3]


def _thumb(src):
    small = src.replace(".webp", "-sm.webp")
    return small if src.startswith(_J) and (ROOT / small).exists() else src


def photo_strip(root, photos):
    if not photos:
        return ""
    items = []
    for src, alt in photos:
        w, h = _img_size(src, (900, 1200))
        items.append(f"""        <li><button class="shot photo-shot" type="button" data-full="{root}{src}" data-title="{esc(alt)}">
          <img src="{root}{_thumb(src)}" width="{w}" height="{h}" loading="lazy" alt="{esc(alt)}">
          <span class="shot-caption"><span>{esc(alt)}</span><span class="shot-zoom">{icon("i-zoom")}</span></span>
        </button></li>""")
    return '      <section class="sub-block" aria-label="Photos from our jobs">\n      <ul class="photo-grid photo-grid-3">\n' + "\n".join(items) + "\n      </ul>\n      </section>"


def build_extra_service(x):
    root = "../"
    extra = {e["slug"]: e for e in EXTRA_SERVICES}
    # The parent can be a main service or another detail page (e.g. flooring hub -> vinyl plank)
    parent = SERVICE_BY_SLUG.get(x["parent"]) or extra[x["parent"]]
    top = parent
    while top["slug"] not in SERVICE_BY_SLUG:
        top = SERVICE_BY_SLUG.get(top["parent"]) or extra[top["parent"]]
    q = f"?service={x.get('estimate', top['slug'])}"
    check = lambda items: "\n".join(f'          <li>{icon("i-check")}{esc(i)}</li>' for i in items)
    pname = parent["name"][:1].upper() + parent["name"][1:]
    crumb = (f'<a href="{root}services.html">Services</a> <span aria-hidden="true">/</span> '
             f'<a href="{root}services/{parent["slug"]}.html">{esc(pname)}</a> <span aria-hidden="true">/</span> ')
    children = [f"services/{e['slug']}.html" for e in EXTRA_SERVICES if e["parent"] == x["slug"]]
    paths = list(dict.fromkeys(children + x["related"]))
    own = f"images/services/sub/{x['slug']}.webp"   # the page's own photo, if we have one
    build_subservice_custom(x, root, parent, q, check, "", crumb=crumb, related=rel_cards(root, paths), path=f"services/{x['slug']}.html", top=top["slug"],
                            photo=own if (ROOT / own).exists() else None)


def build_city_service(x):
    root = "../../"
    t = TOWN_BY_SLUG[x["town"]]
    q = f"?service={x['service']}"
    check = lambda items: "\n".join(f'          <li>{icon("i-check")}{esc(i)}</li>' for i in items)
    crumb = (f'<a href="{root}service-areas.html">Service Areas</a> <span aria-hidden="true">/</span> '
             f'<a href="{root}service-areas/{t["slug"]}.html">{esc(t["name"])}, KY</a> <span aria-hidden="true">/</span> ')
    x = dict(x, cta_band=x.get("cta_band", (f"Get a free estimate in {t['name']}", "Send a few photos and the address, and we'll get back to you with a clear price.")))
    related = rel_cards(root, x["related"] + [f"service-areas/{t['slug']}.html"])
    price = ""
    if x["slug"] == "tv-mounting":
        x = dict(x, price_from=TV_FROM)
        price = f'<p class="sub-price">TV mounting starts at ${TV_FROM}. You get the full price before any work begins.</p>'
    build_subservice_custom(x, root, None, q, check, price, crumb=crumb, related=related,
                            path=f"service-areas/{t['slug']}/{x['slug']}.html", area=f"{t['name']}, KY",
                            top=x["service"] if x["service"] in SERVICE_BY_SLUG else None, kicker=f"{t['name']}, KY")


def build_project(p):
    root = "../"
    paras = "\n".join(f"        <p>{esc(x)}</p>" for x in p["paras"])
    work = "\n".join(f'          <li>{icon("i-check")}{esc(i)}</li>' for i in p["work"])
    w, h = _img_size(f"images/work/{p['image']}.webp", (1283, 753))
    compare = ""
    if p.get("compare"):
        b, a = p["compare"]
        bw, bh = _img_size(b, (900, 900))
        aw, ah = _img_size(a, (900, 900))
        compare = f"""
        <h2>Before and after, side by side</h2>
        <div class="proj-compare">
          <figure><img src="{root}{b}" width="{bw}" height="{bh}" loading="lazy" alt="{esc(p['title'])}: before"><figcaption>Before</figcaption></figure>
          <figure><img src="{root}{a}" width="{aw}" height="{ah}" loading="lazy" alt="{esc(p['title'])}: after"><figcaption>After</figcaption></figure>
        </div>"""
    city = f'<li>{icon("i-pin")}{esc(p["city"])}, KY</li>' if p.get("city") else ""
    others = [y for y in PROJECTS if y["slug"] != p["slug"]][:3]
    main = page_hero(root, [("Our Work", f"{root}our-work.html"), (p["title"], "")], p["title"], p["summary"],
                     eyebrow=f"Project · {p['service']}", bg=f"images/work/{p['image']}.webp", size="sm", actions=(ESTIMATE, CALL_NOW)) + f"""

  <section aria-labelledby="proj-about">
    <div class="wrap content-grid">
      <div class="prose">
        <figure class="proj-main"><img src="{root}images/work/{p['image']}.webp" width="{w}" height="{h}" alt="{esc(p['title'])}: before (left) and after (right)" fetchpriority="high"><figcaption>Before on the left, after on the right.</figcaption></figure>
        <ul class="proj-facts"><li>{icon("i-check")}<a href="{root}{p['service_link']}">{esc(p['service'])}</a></li>{city}</ul>
        <h2 id="proj-about">About this project</h2>
{paras}
        <h2>What the work involved</h2>
        <ul class="checklist checklist-1">
{work}
        </ul>{compare}
      </div>
{aside_card(root)}
    </div>
  </section>{link_cards(root, p["related"], "Related services and guides", "proj-rel", alt=True)}

  <section aria-labelledby="more-proj">
    <div class="wrap">
      <div class="section-head"><h2 id="more-proj">More projects</h2></div>
{project_cards(root, others)}
    </div>
  </section>

{quote_block(root, "Want something like this done?", "Project: " + p["title"], query=f"?service={p['service_link'].split('/')[-1].replace('.html', '')}")}"""
    render(f"projects/{p['slug']}.html", p["seo_title"], p["meta"], main, root)


def build_faq():
    root = ""
    groups, qa = [], []
    for gi, (name, items) in enumerate(FAQ_GROUPS, 1):
        det = "\n".join(f'        <details>\n          <summary>{esc(q)}{icon("i-plus")}</summary>\n          <p>{esc(a)}</p>\n        </details>' for q, a in items)
        groups.append(f"""  <section{' class="alt"' if gi % 2 == 0 else ""} aria-labelledby="faq-g{gi}">
    <div class="wrap">
      <div class="section-head"><h2 id="faq-g{gi}">{esc(name)}</h2></div>
      <div class="faq">
{det}
      </div>
    </div>
  </section>""")
        qa += items
    schema = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}, separators=(",", ":")) + "</script>\n"
    jump = " · ".join(f'<a href="#faq-g{i}">{esc(n)}</a>' for i, (n, _) in enumerate(FAQ_GROUPS, 1))
    main = page_hero(root, [("FAQ", "")], "Handyman Questions, Answered.",
                     "Straight answers about estimates, pricing, booking, the jobs we take and where we work.",
                     eyebrow="Frequently Asked Questions", size="sm") + f"""

  <nav class="wrap faq-jump" aria-label="FAQ topics"><p>{jump}</p></nav>

{chr(10).join(groups)}

{quote_block(root, "Still have a question?", "FAQ")}"""
    render("faq.html", "Handyman FAQ: Pricing, Booking & Services | Busy Beaver",
           "Answers to common questions about Busy Beaver Handyman: free estimates, pricing, scheduling, the jobs we take and the towns we serve.",
           main, root, schema=schema)


def build_sitemap(paths):
    urls = "\n".join(f"  <url><loc>https://{DOMAIN}/{p.replace('index.html', '').replace('.html', '')}</loc></url>" for p in paths)
    (DIST / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: https://{DOMAIN}/sitemap.xml\n")


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    for d in ("assets", "images"):
        shutil.copytree(ROOT / d, DIST / d)
    for f in ("favicon-32.png", "apple-touch-icon.png"):
        shutil.copy(ROOT / f, DIST / f)
    build_home()
    build_services_hub()
    for s in SERVICES:
        build_service(s)
    for x in SUBSERVICES:
        build_subservice(x)
    build_areas_hub()
    for t in TOWNS:
        build_town(t)
    build_contact()
    build_blog_hub()
    build_property_managers()
    for x in PM_SERVICES:
        build_pm_service(x)
    build_about()
    build_our_work()
    build_privacy()
    build_photo_credits()
    build_thank_you()
    build_request_estimate()
    build_404()
    for p in POSTS:
        build_post(p)
    for x in EXTRA_SERVICES:
        build_extra_service(x)
    for x in CITY_SERVICES:
        build_city_service(x)
    for p in PROJECTS:
        build_project(p)
    build_faq()
    pages = sorted(str(p.relative_to(DIST)) for p in DIST.rglob("*.html"))
    seo_pages = [p for p in pages if p not in ("thank-you.html", "404.html", "request-estimate.html", "photo-credits.html")]
    build_sitemap(seo_pages)
    print(f"Built {len(pages)} pages into dist/")


if __name__ == "__main__":
    main()
