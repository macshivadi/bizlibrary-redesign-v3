"""Shared WordPress-mirroring layout blocks for the BizLibrary 22-page redesign."""

FONTS_LINK = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '  <link href="https://fonts.googleapis.com/css2?family=Catamaran:wght@600;700;800&family=JetBrains+Mono:wght@400;500;600&family=Open+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">'
)

CHEVRON_SVG = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 6l4 4 4-4"/></svg>'

def render_page(
    *,
    title: str,
    description: str,
    prefix: str,
    active: str,
    body_html: str,
    dark_nav: bool = False,
    sticky_mode: str = "default",
) -> str:
    def u(path: str) -> str:
        return f"{prefix}{path}"

    nav_cls = "nav nav-dark" if dark_nav else "nav"
    dark_nav = False  # V3 Interactive Daylight: crisp white header + wordmark on every page
    nav_cls = "nav v3-nav"
    if dark_nav:
        brand_html = f'<a class="brand light" href="{u("index.html")}"><img class="mark" src="{u("assets/mark.svg")}" alt="BizLibrary"><span>BizLibrary</span></a>'
    else:
        brand_html = f'<a class="brand" href="{u("index.html")}"><img class="wm" src="{u("assets/bzl-wordmark.svg")}" alt="BizLibrary"></a>'

    def act(key: str) -> str:
        return " active" if active == key else ""

    if sticky_mode == "bizready":
        sticky_inner = f'''<div class="inner">
      <a class="btn secondary" href="#roleplay-studio">Try 60-Sec Roleplay</a>
      <a class="btn" href="{u("demo.html")}">Request a Demo</a>
    </div>'''
    else:
        sticky_inner = f'''<div class="inner">
      <a class="btn" href="{u("demo.html")}">Request a Demo</a>
    </div>'''

    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="icon" type="image/svg+xml" href="{u("assets/mark.svg")}">
  {FONTS_LINK}
  <link rel="stylesheet" href="{u("assets/tokens.css")}">
  <link rel="stylesheet" href="{u("assets/site.css")}">
  <link rel="stylesheet" href="{u("assets/v3.css")}">
</head>
<body class="v3">

<header class="{nav_cls}">
  <div class="wrap">
    {brand_html}
    <nav class="nav-links" aria-label="Primary">
      <div class="nav-item">
        <button type="button" class="nav-trigger{act("platform")}" aria-expanded="false">Platform {CHEVRON_SVG}</button>
        <div class="dropdown">
          <div class="dd-group-title">BizLibrary Platform</div>
          <a class="dd-link" href="{u("products/bizlms.html")}"><b>BizLMS</b><span>Modern AI-powered LMS that’s easy to use &amp; built to scale</span></a>
          <a class="dd-link" href="{u("products/bizready.html")}"><b>BizReady</b><span>AI-powered Practice &amp; Coaching</span></a>
          <a class="dd-link" href="{u("products/content-libraries.html")}"><b>Content Library</b><span>13,000+ expert authored courses on compliance, skills &amp; leadership</span></a>
          <a class="dd-link" href="{u("products/bizskills.html")}"><b>BizSkills</b><span>AI-powered Skills Development</span></a>
          <a class="dd-link" href="{u("products/bizai.html")}"><b>BizAI</b><span>Artificial intelligence woven throughout the learning experience</span></a>
        </div>
      </div>

      <div class="nav-item">
        <button type="button" class="nav-trigger{act("solutions")}" aria-expanded="false">Solutions {CHEVRON_SVG}</button>
        <div class="dropdown wide">
          <div>
            <div class="dd-group-title">By Use Case</div>
            <a class="dd-link" href="{u("solutions/compliance.html")}"><b>Compliance &amp; Safety Training</b><span>Modern compliance programs that are so much more than checking the box</span></a>
            <a class="dd-link" href="{u("solutions/onboarding.html")}"><b>Employee Onboarding</b><span>Create a Wow-Worthy Onboarding Experience</span></a>
            <a class="dd-link" href="{u("solutions/leadership.html")}"><b>Leadership Development</b><span>Develop Leaders at Every Level</span></a>
            <a class="dd-link" href="{u("solutions/sales-enablement.html")}"><b>Sales &amp; Customer Service</b><span>Retain Your Reps &amp; Create an A+ Customer Experience</span></a>
            <a class="dd-link" href="{u("solutions/upskilling.html")}"><b>Employee Development</b><span>Learning programs that ignite employee performance and productivity</span></a>
          </div>
          <div>
            <div class="dd-group-title">By Industry</div>
            <a class="dd-link" href="{u("industries/manufacturing.html")}"><b>Manufacturing</b><span>Train for Safety. Develop for Performance.</span></a>
            <a class="dd-link" href="{u("industries/healthcare.html")}"><b>Healthcare</b><span>Engaging and Comprehensive Online Training to Overcome Tough Business Challenges</span></a>
            <a class="dd-link" href="{u("industries/financial-services.html")}"><b>Financial Services</b><span>All Your Financial Services Training. In One Platform.</span></a>
            <a class="dd-link" href="{u("industries/retail.html")}"><b>Retail Trade</b><span>Retail Employee Training Built for the Sales Floor.</span></a>
            <a class="dd-link" href="{u("industries/public-sector.html")}"><b>Workplace Safety</b><span>Keep Your Employees Safe with BizLibrary</span></a>
          </div>
        </div>
      </div>

      <a class="nav-link{act("bizready")}" href="{u("products/bizready.html")}">BizReady</a>
      <a class="nav-link{act("developers")}" href="{u("developers/index.html")}">Developers</a>
      <a class="nav-link{act("customers")}" href="{u("customers/index.html")}">Customers</a>
      <a class="nav-link{act("why")}" href="{u("why-bizlibrary.html")}">Why BizLibrary</a>
    </nav>

    <div class="nav-actions">
      <a class="signin" href="{u("contact.html")}#support">Client Login</a>
      <a class="btn" href="{u("demo.html")}">Request a Demo</a>
    </div>

    <button type="button" class="menu-btn" aria-label="Open navigation menu">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
    </button>
  </div>
</header>

<div class="drawer-backdrop" aria-hidden="true"></div>
<aside class="drawer" aria-label="Mobile navigation">
  <div class="drawer-head">
    <a class="brand" href="{u("index.html")}"><img class="wm" src="{u("assets/bzl-wordmark.svg")}" alt="BizLibrary"></a>
    <button type="button" class="drawer-close" aria-label="Close navigation menu">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>
    </button>
  </div>
  <div class="drawer-body">
    <div class="drawer-acc open">
      <button type="button" class="drawer-acc-btn">Platform {CHEVRON_SVG}</button>
      <div class="drawer-acc-panel">
        <a class="drawer-sub-link" href="{u("products/bizlms.html")}">BizLMS</a>
        <a class="drawer-sub-link" href="{u("products/bizready.html")}">BizReady AI Roleplay</a>
        <a class="drawer-sub-link" href="{u("products/content-libraries.html")}">Content Libraries</a>
        <a class="drawer-sub-link" href="{u("products/bizskills.html")}">BizSkills</a>
        <a class="drawer-sub-link" href="{u("products/bizai.html")}">BizAI</a>
      </div>
    </div>
    <div class="drawer-acc">
      <button type="button" class="drawer-acc-btn">Solutions {CHEVRON_SVG}</button>
      <div class="drawer-acc-panel">
        <div class="drawer-sub-label">Use Cases</div>
        <a class="drawer-sub-link" href="{u("solutions/compliance.html")}">Compliance &amp; Safety</a>
        <a class="drawer-sub-link" href="{u("solutions/onboarding.html")}">Employee Onboarding</a>
        <a class="drawer-sub-link" href="{u("solutions/leadership.html")}">Leadership Development</a>
        <a class="drawer-sub-link" href="{u("solutions/sales-enablement.html")}">Sales &amp; Customer Service</a>
        <a class="drawer-sub-link" href="{u("solutions/upskilling.html")}">Employee Development</a>
        <div class="drawer-sub-label">Industries</div>
        <a class="drawer-sub-link" href="{u("industries/manufacturing.html")}">Manufacturing</a>
        <a class="drawer-sub-link" href="{u("industries/healthcare.html")}">Healthcare</a>
        <a class="drawer-sub-link" href="{u("industries/financial-services.html")}">Financial Services</a>
        <a class="drawer-sub-link" href="{u("industries/retail.html")}">Retail Trade</a>
        <a class="drawer-sub-link" href="{u("industries/public-sector.html")}">Workplace Safety</a>
      </div>
    </div>
    <a class="drawer-direct" href="{u("products/bizready.html")}">BizReady</a>
    <a class="drawer-direct" href="{u("developers/index.html")}">Developers &amp; APIs</a>
    <a class="drawer-direct" href="{u("customers/index.html")}">Customers</a>
    <a class="drawer-direct" href="{u("pricing.html")}">Pricing</a>
    <a class="drawer-direct" href="{u("why-bizlibrary.html")}">Why BizLibrary</a>
    <a class="drawer-direct" href="{u("contact.html")}">Contact</a>
  </div>
  <div class="drawer-foot">
    <a class="btn" href="{u("demo.html")}">Request a Demo</a>
    <a class="btn ghost-light" href="{u("contact.html")}#support">Client Support &amp; Sign in</a>
  </div>
</aside>

<main>
{body_html}
</main>

<footer class="footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="brand light" href="{u("index.html")}"><img class="mark" src="{u("assets/mark.svg")}" alt=""><span>BizLibrary</span></a>
        <p>Workplace learning, AI roleplay readiness, and open enterprise APIs—backed by a Dedicated Client Experience Manager for every client.</p>
      </div>
      <div class="footer-col">
        <h4>Platform</h4>
        <a href="{u("products/bizlms.html")}">BizLMS</a>
        <a href="{u("products/bizready.html")}">BizReady</a>
        <a href="{u("products/content-libraries.html")}">Content Libraries</a>
        <a href="{u("products/bizskills.html")}">BizSkills</a>
        <a href="{u("products/bizai.html")}">BizAI</a>
      </div>
      <div class="footer-col">
        <h4>Use Cases</h4>
        <a href="{u("solutions/compliance.html")}">Compliance &amp; Safety</a>
        <a href="{u("solutions/onboarding.html")}">Onboarding</a>
        <a href="{u("solutions/leadership.html")}">Leadership</a>
        <a href="{u("solutions/sales-enablement.html")}">Sales &amp; Customer Service</a>
        <a href="{u("solutions/upskilling.html")}">Upskilling</a>
      </div>
      <div class="footer-col">
        <h4>Industries</h4>
        <a href="{u("industries/manufacturing.html")}">Manufacturing</a>
        <a href="{u("industries/healthcare.html")}">Healthcare</a>
        <a href="{u("industries/financial-services.html")}">Financial Services</a>
        <a href="{u("industries/retail.html")}">Retail Trade</a>
        <a href="{u("industries/public-sector.html")}">Workplace Safety</a>
      </div>
      <div class="footer-col">
        <h4>Company &amp; APIs</h4>
        <a href="{u("developers/index.html")}">Developers Portal</a>
        <a href="{u("customers/index.html")}">Customer Stories</a>
        <a href="{u("pricing.html")}">Pricing</a>
        <a href="{u("why-bizlibrary.html")}">Why BizLibrary</a>
        <a href="{u("contact.html")}">Contact</a>
      </div>
    </div>
    <div class="footer-bottom">
      <div>© 2026 BizLibrary · All rights reserved.</div>
      <div style="display:flex;gap:20px;flex-wrap:wrap">
        <a href="https://content-api.bizlibrary.com/latest/document/index.html" target="_blank" rel="noopener">Content API Docs</a>
        <a href="https://scim-api.bizlibrary.com/prod/about/index.html?urls.primaryName=scim-api-dev" target="_blank" rel="noopener">SCIM API Docs</a>
        <a href="{u("contact.html")}">Legal &amp; Privacy</a>
      </div>
    </div>
  </div>
</footer>

<div class="mobile-sticky-cta" aria-label="Quick actions">
  {sticky_inner}
</div>

<div class="libby" data-libby>
  <div class="libby-panel" id="libby-panel" role="dialog" aria-label="Ask Libby" hidden>
    <div class="libby-head">
      <div class="libby-title"><span class="libby-dot" aria-hidden="true"></span><b>Ask Libby</b></div>
      <button type="button" class="libby-close" aria-label="Close Ask Libby" data-libby-close>
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>
      </button>
    </div>
    <p class="libby-intro">Hi, I'm Libby. Pick a question or jump straight to the page.</p>
    <div class="libby-prompts">
      <a href="{u("pricing.html")}">See pricing <span aria-hidden="true">→</span></a>
      <a href="{u("developers/index.html")}">Ask about SCIM / Content API <span aria-hidden="true">→</span></a>
      <a href="{u("products/bizready.html")}#roleplay-studio">Try BizReady demo <span aria-hidden="true">→</span></a>
      <a href="{u("demo.html")}">Request a Demo <span aria-hidden="true">→</span></a>
    </div>
    <div class="libby-foot">Prefer a person? <a href="{u("contact.html")}">Contact our team</a></div>
  </div>
  <button type="button" class="libby-launcher" aria-expanded="false" aria-controls="libby-panel" data-libby-toggle>
    <span class="libby-dot" aria-hidden="true"></span><span>Ask Libby</span>
  </button>
</div>

<script src="{u("assets/site.js")}"></script>
</body>
</html>
'''



CUSTOMER_LOGOS = [
    ("citgo.png", "CITGO"),
    ("exeter.png", "Exeter"),
    ("fujifilm.png", "Fujifilm"),
    ("jazwares.png", "Jazwares"),
    ("milos.png", "Milo's"),
    ("premier.png", "Premier Truck Group"),
    ("rawlings.png", "Rawlings"),
]

G2_BADGES = [
    ("g2-leader-corporate-lms-fall-2026.png", "G2 Leader, Corporate Learning Management, Fall 2026"),
    ("g2-leader-elearning-content-fall-2026.png", "G2 Leader, eLearning Content, Fall 2026"),
    ("g2-winter-2026-high-performer.png", "G2 High Performer, Mid-Market, Winter 2026"),
    ("g2-summer-2025-most-likely-to-recommend.png", "G2 Users Most Likely To Recommend, Enterprise, Summer 2025"),
]


def logo_bar(prefix: str, label: str = "Trusted by teams at") -> str:
    items = "".join(
        f'<li class="logo-{src.split(".")[0]}"><img src="{prefix}assets/brand/logos/{src}" alt="{alt}" loading="lazy" decoding="async"></li>'
        for src, alt in CUSTOMER_LOGOS
    )
    return f'''<section class="logo-bar" aria-label="BizLibrary customers">
  <div class="wrap">
    <div class="logo-bar-label">{label}</div>
    <ul class="logo-row">{items}</ul>
  </div>
</section>'''


def g2_badges(prefix: str, label: str = "Recognized on G2", extra_class: str = "") -> str:
    items = "".join(
        f'<img src="{prefix}assets/brand/badges/{src}" alt="{alt}" loading="lazy" decoding="async">'
        for src, alt in G2_BADGES
    )
    return f'''<div class="g2-badges {extra_class}">
  <div class="g2-label">{label}</div>
  <div class="g2-row">{items}</div>
</div>'''

def proof_rail(metrics, quote_text: str, quote_cite: str) -> str:
    m_html = "".join(
        f'<div class="metric"><div class="v">{val}</div><div class="k">{label}</div></div>'
        for val, label in metrics
    )
    return f'''<section class="rail">
  <div class="wrap">
    {m_html}
    <div class="rail-quote">
      <p>“{quote_text}”</p>
      <cite>{quote_cite}</cite>
    </div>
  </div>
</section>'''


def closing_cta(prefix: str, heading: str = "See BizLibrary built around your team.", sub: str = "A 20-minute personalized demo with a specialist who knows your industry.", alt_text: str = "Try the interactive BizReady demo", alt_href: str = "products/bizready.html") -> str:
    return f'''<section class="close-cta">
  <div class="wrap">
    <h2>{heading}</h2>
    <p>{sub}</p>
    <form class="close-form" data-close-form action="{prefix}demo.html">
      <input type="email" name="email" placeholder="Work email" aria-label="Work email" required>
      <button type="submit" class="btn lg">Request a Demo</button>
    </form>
    <div class="alt">Prefer to explore first? <a href="{prefix}{alt_href}">{alt_text} →</a></div>
  </div>
</section>'''
