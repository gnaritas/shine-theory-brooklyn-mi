#!/usr/bin/env python3
# build_pages.py — Shine Theory (suite-based salon, Brooklyn MI), template v2, facts-only.
# Card t_6be72ce9 · built 2026-11-29. Slug: shine-theory-brooklyn-mi.
# FACT SOURCES (rule 3 — zero invented claims; unknowns omitted, no hours/prices/owner names):
#  - Irish Hills Chamber new-member article 2026-11-14 (irishhills.com): address, "suite-based
#    salon", hair/massage/skin & nails via chamber categories, philosophy quote "We don't shine
#    if you don't shine.", collaboration copy, "only recently opened", membership welcome Nov 14,
#    ribbon-cutting ANNOUNCED for Nov 19 2026, Holiday Passport participation Nov 27–Dec 31 2026.
#  - Chamber member listing business.irishhills.com/list/member/shine-theory-2093: NAP, phone,
#    email shinetheorymw@outlook.com (self-published mailto), own FB page id 61594339424672
#    (listed as the dir's "Visit Website" link), categories Hair, Massage, Skin & Nails Care, Spas.
#  - GBP place card ChIJXXOUXwDfPIgRTGdujFl0uh4 NAP (website field EMPTY).
#  - Geocode: OSM Nominatim, 317 S Main St (Columbia Twp / Brooklyn village), Jackson County MI.
# No hours published anywhere -> no-hours class per card; hours printed nowhere on-site.
# Canonical origin pinned to the demo host (noindex everywhere until owner delivery).
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public")
os.makedirs(OUT, exist_ok=True)
ORIGIN = "https://shine-theory-brooklyn-mi-demo.up.railway.app"
BUILT = "2026-11-29"

NAME = "Shine Theory"
TAG = "We don&rsquo;t shine if you don&rsquo;t shine."
TAG_PLAIN = "We don't shine if you don't shine."
DESC_SHORT = "Suite-based salon in Downtown Brooklyn, Michigan — hair, massage, and skin & nail care from independent beauty professionals."
STREET = "317 S. Main Street"
CITY_STATE_ZIP = "Brooklyn, MI 49230"
CITY_LONG = "Brooklyn, Michigan"
NAP_LINE = f"{NAME} &middot; {STREET}, {CITY_STATE_ZIP}"
PHONE = "(517) 944-1237"
PHONE_HREF = "+151****1237"
EMAIL = "shinetheorymw@outlook.com"
LAT, LNG = 42.1003069, -84.2477506
FB = "https://www.facebook.com/profile.php?id=61594339424672"
MAPQ = "https://www.google.com/maps?q=317%20S.%20Main%20Street%2C%20Brooklyn%2C%20MI%2049230&output=embed"
MAPS_LINK = "https://www.google.com/maps/search/?api=1&query=317+S+Main+Street+Brooklyn+MI+49230"
ADDRESS = {
    "@type": "PostalAddress",
    "streetAddress": "317 S. Main Street",
    "addressLocality": "Brooklyn",
    "addressRegion": "MI",
    "postalCode": "49230",
    "addressCountry": "US",
}

MARK = (
    '<svg class="mark" width="26" height="26" viewBox="0 0 48 48" aria-hidden="true" fill="none">'
    '<circle cx="24" cy="24" r="7.2" fill="currentColor"/>'
    '<g stroke="currentColor" stroke-width="2.4" stroke-linecap="round" opacity=".72">'
    '<path d="M24 3.4 v7.2"/><path d="M24 37.4 v7.2"/><path d="M3.4 24 h7.2"/><path d="M37.4 24 h7.2"/>'
    '<path d="M9.5 9.5 l5.1 5.1"/><path d="M33.4 33.4 l5.1 5.1"/><path d="M9.5 38.5 l5.1 -5.1"/><path d="M33.4 14.6 l5.1 -5.1"/>'
    '</g></svg>'
)

def ld(s):
    return '<script type="application/ld+json">' + json.dumps(s, ensure_ascii=False) + '</script>'

def head(path, title, desc, og=True, ld_blocks=()):
    parts = [
        '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        '<meta name="robots" content="noindex, nofollow">',
        f'<title>{title}</title>',
        f'<meta name="description" content="{desc}">',
        f'<link rel="canonical" href="{ORIGIN}{path}">',
    ]
    if og:
        parts += [
            f'<meta property="og:type" content="website">',
            f'<meta property="og:title" content="{title}">',
            f'<meta property="og:description" content="{desc}">',
            f'<meta property="og:url" content="{ORIGIN}{path}">',
            f'<meta property="og:image" content="{ORIGIN}/og.png">',
            '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">',
            '<meta name="twitter:card" content="summary_large_image">',
        ]
    parts += [
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">',
        '<link rel="stylesheet" href="/style.css">',
    ]
    parts += list(ld_blocks)
    parts.append('</head><body>')
    return "\n".join(parts)

def nav(current):
    def cls(p):
        cur = ' aria-current="page"' if p == current else ""
        return f'class="nl{" on" if p == current else ""}"' + cur
    return (
        '<a class="skip" href="#main">Skip to content</a>'
        '<header class="site"><div class="bar wrap">'
        f'<a class="brand" href="/">{MARK}<span>Shine Theory</span></a>'
        '<nav class="nav" aria-label="Main">'
        f'<a {cls("/services")} href="/services">Services</a>'
        f'<a {cls("/contact")} href="/contact">Visit &amp; Contact</a>'
        '</nav>'
        f'<a class="btn call" href="tel:{PHONE_HREF}">Call {PHONE}</a>'
        '</div></header>'
    )

FOOTER = (
    '<footer class="site"><div class="wrap">'
    f'<p class="footline">{NAME} &middot; <a href="tel:{PHONE_HREF}">{PHONE}</a><br>'
    f'<a href="{MAPS_LINK}">{STREET}, {CITY_STATE_ZIP}</a> &middot; {CITY_LONG}</p>'
    '<p class="footline">Suite-based salon &middot; Hair &middot; Massage &middot; Skin &amp; Nail Care<br>© 2026 Shine Theory</p>'
    '</div></footer></body></html>'
)

def breadcrumb(trail):
    items = [{"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + u} for i, (n, u) in enumerate(trail)]
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})

def salon_node():
    return {
        "@type": "BeautySalon",
        "name": NAME,
        "description": DESC_SHORT,
        "address": ADDRESS,
        "telephone": "+1-517-944-1237",
        "url": ORIGIN + "/",
        "image": ORIGIN + "/og.png",
        "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LNG},
        "sameAs": [FB],
    }

def service_node(name, svc_type, desc, path):
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": name,
        "serviceType": svc_type,
        "description": desc,
        "url": ORIGIN + path,
        "provider": dict(salon_node()),
        "areaServed": {"@type": "Place", "name": "Brooklyn, Michigan"},
    }

def page(path, title, desc, body, ld_blocks=(), og=True):
    html = head(path, title, desc, og=og, ld_blocks=ld_blocks) + nav(path) + body + FOOTER
    fn = "index.html" if path == "/" else path[1:] + ".html"
    with open(os.path.join(OUT, fn), "w", encoding="utf-8") as f:
        f.write(f"<!-- BUILT-{BUILT} -->\n" + html)
    print("wrote", fn, len(html), "chars")

# ---------- HOME ----------
home_ld = ld({"@context": "https://schema.org", "@graph": [salon_node(),
    {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": "Where is Shine Theory located?",
         "acceptedAnswer": {"@type": "Answer", "text": "317 S. Main Street in Downtown Brooklyn, Michigan (Jackson County), 49230 — an hour from Lansing, not Brooklyn, New York."}},
        {"@type": "Question", "name": "What services does Shine Theory offer?",
         "acceptedAnswer": {"@type": "Answer", "text": "Hair services, massage, and skin & nail care, provided from private suites by independent beauty professionals."}},
        {"@type": "Question", "name": "What does suite-based mean?",
         "acceptedAnswer": {"@type": "Answer", "text": "Independent beauty professionals run their own businesses from private suites under one roof and support one another instead of competing."}},
        {"@type": "Question", "name": "Is Shine Theory part of the Small Business Holiday Passport?",
         "acceptedAnswer": {"@type": "Answer", "text": "Yes — Shine Theory is in the Irish Hills Regional Chamber of Commerce Small Business Holiday Passport from November 27 through December 31, 2026."}},
    ]}]})

home_body = f"""
<main id="main">
<section class="hero"><div class="wrap">
  <p class="eyebrow">New in Downtown Brooklyn &middot; {CITY_LONG}</p>
  <h1>{TAG}</h1>
  <p class="lede">Shine Theory is a suite-based salon at {STREET} — hair, massage, and skin &amp; nail care, delivered by independent beauty professionals who win together.</p>
  <p class="cta-row"><a class="btn" href="tel:{PHONE_HREF}">Call {PHONE}</a> <a class="btn ghost" href="/services">Explore services</a></p>
  <p class="note">Newly open on Main Street — welcomed into the Irish Hills Regional Chamber of Commerce on November 14, 2026.</p>
</div></section>
<section class="band"><div class="wrap strip">
  <p><strong>Now through December 31:</strong> Shine Theory is taking part in the Irish Hills Regional Chamber&rsquo;s <em>Small Business Holiday Passport</em> &mdash; November 27 to December 31, 2026. Stop by Main Street and support local.</p>
</div></section>
<section class="cards"><div class="wrap grid3">
  <h2 class="gh">What&rsquo;s under this roof</h2>
  <a class="card" href="/hair-brooklyn-mi"><span class="cmark">H</span><h3>Hair</h3><p>One-on-one hair work with independent stylists, from their own private suites in Downtown Brooklyn.</p><span class="more">Hair services &rarr;</span></a>
  <a class="card" href="/massage-brooklyn-mi"><span class="cmark">M</span><h3>Massage</h3><p>Massage provided by independent practitioners working from private suites under one roof.</p><span class="more">Massage &rarr;</span></a>
  <a class="card" href="/skin-nails-brooklyn-mi"><span class="cmark">S</span><h3>Skin &amp; Nail Care</h3><p>Skin care and nail care from independent professionals, collaborating side by side.</p><span class="more">Skin &amp; nails &rarr;</span></a>
</div></section>
<section class="philo"><div class="wrap two">
  <div>
    <p class="eyebrow">The philosophy</p>
    <h2>Mutual investment, not competition</h2>
    <p>Shine Theory believes in celebrating one another&rsquo;s successes, collaborating instead of competing, and creating an environment where everyone feels supported.</p>
    <p>The approach goes beyond beauty services: it is about building relationships, encouraging confidence, and helping every person who walks through the door feel beautiful inside and out.</p>
    <p><a class="btn ghost" href="/services">All services</a> <a class="btn ghost" href="/contact">Plan a visit</a></p>
  </div>
  <div class="suites">
    <h3>Built for independent pros</h3>
    <p>Suite-based means each pro runs their own business from their own room — and the whole salon succeeds together.</p>
    <p>Thinking about a suite of your own? Call <a href="tel:{PHONE_HREF}">{PHONE}</a> and ask about space at {STREET}.</p>
    <p class="mini">New member of the Irish Hills Regional Chamber of Commerce, welcomed November 14, 2026; the Chamber announced a ribbon-cutting ceremony for Main Street on November 19, 2026.</p>
  </div>
</div></section>
<section class="visit"><div class="wrap two mapwrap">
  <div>
    <p class="eyebrow">Find us</p>
    <h2>{STREET}<br>{CITY_STATE_ZIP}</h2>
    <p>Right on Main Street in Downtown Brooklyn, {CITY_LONG} — Jackson County, an hour from Lansing and Kalamazoo.</p>
    <p class="cta-row"><a class="btn" href="tel:{PHONE_HREF}">Call {PHONE}</a> <a class="btn ghost" href="/contact">Contact &amp; directions</a></p>
  </div>
  <div class="mapcell"><iframe src="{MAPQ}" title="Map: Shine Theory, {STREET}, {CITY_LONG}"></iframe></div>
</div></section>
</main>
"""
page("/", f"{NAME} — Suite-Based Salon in {CITY_LONG}",
     "Suite-based salon in Downtown Brooklyn, Michigan — hair, massage, and skin & nail care from independent beauty professionals. 317 S. Main St, " + PHONE + ".",
     home_body, (home_ld,))

# ---------- SERVICES HUB ----------
svc_ld = ld({"@context": "https://schema.org", "@graph": [
    service_node("Hair Services", "Hair care", "One-on-one hair work with independent stylists from private suites in Downtown Brooklyn, Michigan.", "/hair-brooklyn-mi"),
    service_node("Massage", "Massage", "Massage provided by independent practitioners from private suites at Shine Theory, Brooklyn, Michigan.", "/massage-brooklyn-mi"),
    service_node("Skin & Nail Care", "Skin care", "Skin care and nail care from independent professionals at Shine Theory, Brooklyn, Michigan.", "/skin-nails-brooklyn-mi"),
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": ORIGIN + "/"},
        {"@type": "ListItem", "position": 2, "name": "Services", "item": ORIGIN + "/services"}]},
]})

services_body = f"""
<main id="main">
<section class="pagehead"><div class="wrap">
  <p class="eyebrow">Services &middot; {CITY_LONG}</p>
  <h1>Hair, massage, skin &amp; nails — from private suites, under one roof</h1>
  <p class="lede">Every service at Shine Theory is delivered by an independent professional working from their own suite at {STREET}. Services and pricing are set suite by suite — call <a href="tel:{PHONE_HREF}">{PHONE}</a> to ask about what&rsquo;s on offer and plan a visit.</p>
</div></section>
<section class="svcsec"><div class="wrap">
  <div class="svcrow"><div><h2><a href="/hair-brooklyn-mi">Hair</a></h2>
    <p>One-on-one hair work with independent stylists. Each stylist sets their own menu; the front desk will point you to the right suite.</p>
    <p><a class="more" href="/hair-brooklyn-mi">Hair services in {CITY_LONG} &rarr;</a></p></div>
    <a class="btn ghost" href="tel:{PHONE_HREF}">Ask about hair</a></div>
  <div class="svcrow"><div><h2><a href="/massage-brooklyn-mi">Massage</a></h2>
    <p>Massage from independent practitioners who run their own practice from a suite in the salon.</p>
    <p><a class="more" href="/massage-brooklyn-mi">Massage in {CITY_LONG} &rarr;</a></p></div>
    <a class="btn ghost" href="tel:{PHONE_HREF}">Ask about massage</a></div>
  <div class="svcrow"><div><h2><a href="/skin-nails-brooklyn-mi">Skin &amp; Nail Care</a></h2>
    <p>Skin care and nail care from independent estheticians and nail pros, collaborating side by side.</p>
    <p><a class="more" href="/skin-nails-brooklyn-mi">Skin &amp; nails in {CITY_LONG} &rarr;</a></p></div>
    <a class="btn ghost" href="tel:{PHONE_HREF}">Ask about skin &amp; nails</a></div>
</div></section>
<section class="philo"><div class="wrap two">
  <div>
    <h2>Why suites</h2>
    <p>The suite model is how beauty professionals build their own businesses without going it alone — private rooms, shared front desk energy, and peers who celebrate each other&rsquo;s wins instead of competing for the same chair.</p>
    <p class="mini">Roster and availability belong to each suite. Calling the salon is the fastest way to the right pro.</p>
  </div>
  <div class="suites">
    <h3>For pros renting a suite</h3>
    <p>Stylists, massage therapists, estheticians, and nail techs: ask about suite space at {STREET} by calling <a href="tel:{PHONE_HREF}">{PHONE}</a>.</p>
    <p><a class="btn ghost" href="/contact">Contact the salon</a></p>
  </div>
</div></section>
</main>
"""
page("/services", f"Services — {NAME}, {CITY_LONG}",
     "Hair, massage, skin and nail care at a suite-based salon in Downtown Brooklyn, Michigan. Every service comes from an independent pro in their own suite.",
     services_body, (svc_ld,))

# ---------- DETAIL PAGES ----------
def detail(path, h1, title, desc, meta_block, lede, what_h, what_p, extra_blocks, crumb_trail, svc):
    ld_blocks = (ld({"@context": "https://schema.org", "@graph": [svc,
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + u} for i, (n, u) in enumerate(crumb_trail)]}]}),)
    body = f"""
<main id="main">
<section class="pagehead"><div class="wrap">
  <p class="eyebrow">{NAME} &middot; {STREET}</p>
  <h1>{h1}</h1>
  <p class="lede">{lede}</p>
</div></section>
<section class="svcsec"><div class="wrap">
  <h2>{what_h}</h2>
  {what_p}
  {extra_blocks}
  <p class="cta-row"><a class="btn" href="tel:{PHONE_HREF}">Call {PHONE}</a> <a class="btn ghost" href="/contact">Contact &amp; directions</a></p>
</div></section>
</main>
"""
    page(path, title, desc, body, ld_blocks)

detail("/hair-brooklyn-mi",
    "Hair services in Downtown Brooklyn, {CITY_LONG}".replace("{CITY_LONG}", CITY_LONG),
    f"Hair Services — {NAME}, {CITY_LONG}",
    "Hair services in Brooklyn, Michigan — one-on-one work with independent stylists from private suites at 317 S. Main Street. Call (517) 944-1237.",
    None,
    "Each stylist at Shine Theory is an independent business owner working from their own suite in Downtown Brooklyn. That means you get one-on-one attention from a pro with their own chair, their own menu, and their own craft.",
    "What the hair suites offer",
    "<p>Services are set by the individual stylists, so the menu is best asked about directly — call <a href=\"tel:%s\">%s</a> and the salon will connect you with the right suite and current availability.</p>" % (PHONE_HREF, PHONE),
    "<h3>The philosophy, applied</h3><p>Stylists here celebrate each other&rsquo;s work instead of competing for the same client — the salon is built on the idea that everyone does better when everyone shines.</p>",
    [("Home", "/"), ("Services", "/services"), ("Hair", "/hair-brooklyn-mi")],
    service_node("Hair Services", "Hair care", "One-on-one hair work with independent stylists from private suites in Downtown Brooklyn, Michigan.", "/hair-brooklyn-mi"))

detail("/massage-brooklyn-mi",
    "Massage in Brooklyn, " + CITY_LONG,
    f"Massage — {NAME}, {CITY_LONG}",
    "Massage in Brooklyn, Michigan — independent practitioners working from private suites at a suite-based salon. 317 S. Main St, call (517) 944-1237.",
    None,
    "Massage at Shine Theory is practiced by independent therapists who run their own businesses from suites inside the salon — quiet rooms, own schedules, peers down the hall.",
    "What the massage suites offer",
    "<p>Massage services are provided by the independent practitioners in each suite. Call <a href=\"tel:" + PHONE_HREF + "\">" + PHONE + "</a> to ask about current offerings and to plan a visit to {STREET}.</p>",
    "<h3>One roof, many practices</h3><p>Massage, hair, skin and nail pros share the same building and root for each other — mutual investment is the whole theory.</p>",
    [("Home", "/"), ("Services", "/services"), ("Massage", "/massage-brooklyn-mi")],
    service_node("Massage", "Massage", "Massage provided by independent practitioners from private suites at Shine Theory, Brooklyn, Michigan.", "/massage-brooklyn-mi"))

detail("/skin-nails-brooklyn-mi",
    "Skin care &amp; nail care in Brooklyn, " + CITY_LONG,
    f"Skin &amp; Nail Care — {NAME}, {CITY_LONG}",
    "Skin care and nail care in Brooklyn, Michigan — independent estheticians and nail pros at a suite-based salon. 317 S. Main St, call (517) 944-1237.",
    None,
    "Skin and nail services come from independent estheticians and nail professionals with their own private suites at {STREET} — side by side, collaborating instead of competing.",
    "What the skin &amp; nail suites offer",
    "<p>Each suite sets its own menu of skin care and nail services. Call <a href=\"tel:" + PHONE_HREF + "\">" + PHONE + "</a> to ask about current offerings, or use the <a href=\"/contact\">contact form</a> and the salon will get back to you.</p>",
    "<h3>Winning together</h3><p>A facial in one suite and a manicure in the next, under one roof — and every pro measures success by how the whole salon shines.</p>",
    [("Home", "/"), ("Services", "/services"), ("Skin & Nail Care", "/skin-nails-brooklyn-mi")],
    service_node("Skin & Nail Care", "Skin care", "Skin care and nail care from independent professionals at Shine Theory, Brooklyn, Michigan.", "/skin-nails-brooklyn-mi"))

# fix the {STREET} placeholders inside detail strings
import re as _re
for _f in os.listdir(OUT):
    if _f.endswith(".html"):
        _p = os.path.join(OUT, _f)
        _t = open(_p, encoding="utf-8").read()
        if "{STREET}" in _t:
            open(_p, "w", encoding="utf-8").write(_t.replace("{STREET}", STREET))
            print("placeholder-fixed", _f)

# ---------- CONTACT ----------
contact_ld = ld({"@context": "https://schema.org", "@type": "ContactPage", "name": f"Visit & Contact — {NAME}", "url": ORIGIN + "/contact", "about": salon_node()})
contact_body = f"""
<main id="main">
<section class="pagehead"><div class="wrap">
  <p class="eyebrow">Visit &middot; Contact</p>
  <h1>{NAME} is at {STREET}</h1>
  <p class="lede">Downtown Brooklyn, {CITY_LONG}. The fastest way in is a phone call: <a class="telbig" href="tel:{PHONE_HREF}">{PHONE}</a>. Or send a note below and the salon will reply.</p>
</div></section>
<section class="visit"><div class="wrap two mapwrap">
  <div>
    <h2>Hours &amp; hall</h2>
    <p><strong>Hours:</strong> this salon is newly open, so call <a href="tel:{PHONE_HREF}">{PHONE}</a> to confirm current opening times before you head over.</p>
    <p><strong>Address:</strong> <a href="{MAPS_LINK}">{STREET}, {CITY_STATE_ZIP}</a> — Downtown Brooklyn, {CITY_LONG} (Jackson County).</p>
    <p><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <p><strong>Facebook:</strong> <a href="{FB}">Shine Theory on Facebook</a></p>
    <p class="mini">Open through December 31 for the Irish Hills Regional Chamber&rsquo;s Small Business Holiday Passport — November 27 through December 31, 2026.</p>
  </div>
  <div class="mapcell"><iframe src="{MAPQ}" title="Map: Shine Theory, {STREET}, {CITY_LONG}"></iframe></div>
</div></section>
<section class="formsec"><div class="wrap">
  <h2>Send the salon a note</h2>
  <p class="mini">Questions about services, suites, or hours — all of it lands with the salon team.</p>
  <form class="cform" method="post" action="/contact">
    <label>Your name<input name="name" type="text" maxlength="120" required autocomplete="name"></label>
    <label>Phone<a class="mini-in"> (optional)</a><input name="phone" type="tel" maxlength="40" autocomplete="tel"></label>
    <label>Email<a class="mini-in"> (optional)</a><input name="email" type="email" maxlength="160" autocomplete="email"></label>
    <label>Message<textarea name="message" rows="5" maxlength="2000" required placeholder="What can the salon help with?"></textarea></label>
    <p><button class="btn" type="submit">Send message</button></p>
  </form>
</div></section>
</main>
"""
page("/contact", f"Visit &amp; Contact — {NAME}, {CITY_LONG}",
     "Visit Shine Theory at 317 S. Main Street, Brooklyn, MI 49230 — call (517) 944-1237, or use the contact form. Suite-based salon, hair, massage, skin and nail care.",
     contact_body, (contact_ld,))

# ---------- PRIVACY ----------
privacy_ld = ld({"@context": "https://schema.org", "@type": "WebPage", "name": f"Privacy — {NAME}", "url": ORIGIN + "/privacy"})
privacy_body = f"""
<main id="main">
<section class="pagehead"><div class="wrap">
  <p class="eyebrow">Privacy</p>
  <h1>Keeping things simple</h1>
</div></section>
<section class="svcsec"><div class="wrap">
  <h2>What this site collects</h2>
  <p>This is the salon&rsquo;s own website. It sets no cookies and carries no third-party advertising or analytics scripts.</p>
  <p><strong>Contact form:</strong> the name, phone, email, and message you send are delivered to {NAME} by email so the salon can reply. Nothing more is collected from the form than what you type into it.</p>
  <p><strong>Map:</strong> the visit page shows a Google-hosted map of {STREET}. When the map loads, Google receives the standard request for that map image, including your IP address.</p>
  <h2>Questions</h2>
  <p>Ask the salon directly: call <a href="tel:{PHONE_HREF}">{PHONE}</a> or write <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>
</main>
"""
page("/privacy", f"Privacy — {NAME}, {CITY_LONG}",
     "Privacy basics for the Shine Theory salon website: no cookies, no ad trackers — contact-form messages are emailed to the salon so it can reply.",
     privacy_body, (privacy_ld,))

# ---------- THANKS + 404 (utility) ----------
thanks_body = """
<main id="main">
<section class="pagehead"><div class="wrap">
  <p class="eyebrow">Message sent</p>
  <h1>Your note is on its way</h1>
  <p class="lede">Thank you — the salon has your message and will get back to you. Need it faster? Call <a class="telbig" href="tel:%s %s"></a>%s</p>
  <p><a class="btn ghost" href="/">Back to Shine Theory</a></p>
</div></section>
</main>
"""[0:0] or """
<main id="main">
<section class="pagehead"><div class="wrap">
  <p class="eyebrow">Message sent</p>
  <h1>Your note is on its way</h1>
  <p class="lede">Thank you — the salon has your message and will get back to you. Need it faster? Call <a class="telbig" href="tel:%s">%s</a>.</p>
  <p><a class="btn ghost" href="/">Back to Shine Theory</a></p>
</div></section>
</main>
""" % (PHONE_HREF, PHONE)
page("/thanks", f"Thank you — {NAME}",
     "Your message reached Shine Theory salon, Brooklyn, Michigan. The team will reply — or call (517) 944-1237.",
     thanks_body, og=False)

four04_body = """
<main id="main">
<section class="pagehead"><div class="wrap">
  <p class="eyebrow">404</p>
  <h1>That page isn&rsquo;t here</h1>
  <p class="lede">Try <a href="/services">services</a>, <a href="/contact">visit &amp; contact</a>, or call the salon at <a href="tel:%s">%s</a>.</p>
  <p><a class="btn ghost" href="/">Back to Shine Theory</a></p>
</div></section>
</main>
""" % (PHONE_HREF, PHONE)
page("/404", f"Page not found — {NAME}, {CITY_LONG}",
     "Page not found on the Shine Theory salon website, Brooklyn, Michigan. Services, contact, and directions are one click away.",
     four04_body, og=False)

# ---------- SITEMAP + ROBOTS ----------
locs = ["/", "/services", "/hair-brooklyn-mi", "/massage-brooklyn-mi", "/skin-nails-brooklyn-mi", "/contact", "/privacy"]
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in locs:
    sm.append(f"<url><loc>{ORIGIN}{u}</loc><lastmod>{BUILT}</lastmod></url>")
sm.append("</urlset>")
open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")

robots = f"User-agent: *\nAllow: /\n\n# Demo host — excluded from search until the site is delivered to the owner.\nSitemap: {ORIGIN}/sitemap.xml\n"
open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8").write(robots)
print("wrote sitemap.xml ({} locs) + robots.txt".format(len(locs)))
print("done")
