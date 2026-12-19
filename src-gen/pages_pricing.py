"""Pricing page rebuilt from the live https://www.bizlibrary.com/products/pricing/ content."""
from layout import render_page, closing_cta, g2_badges

CHECK = '<span class="cmp-yes" aria-label="Included">✓</span>'
DASH = '<span class="cmp-no" aria-label="Not included">—</span>'

# (label, BizComply, BizEssentials) — straight from the live Compare Plans & Functionality table
COMPARE = [
    ("group", "Content"),
    ("Content library course access", "Up to 200", "13,800+"),
    ("Custom content curations/year", DASH, "2 per year"),
    ("Best-practice program curriculum", CHECK, CHECK),
    ("BizReady AI Roleplays", CHECK, CHECK),
    ("Multi-language support (33+)", DASH, CHECK),
    ("group", "Platform"),
    ("Branded site &amp; customizable homepage", CHECK, CHECK),
    ("Assignment &amp; user management", CHECK, CHECK),
    ("Admin dashboard with reporting", CHECK, CHECK),
    ("Custom learning initiatives &amp; qualifications", CHECK, CHECK),
    ("Pre-built learning paths", CHECK, CHECK),
    ("Off-the-shelf content customization", CHECK, CHECK),
    ("Hybrid classroom management", CHECK, CHECK),
    ("BizCreate AI content creation", '<span class="cmp-addon">Add-on (additional cost)</span>', CHECK),
    ("Direct-to-learner marketing program", DASH, CHECK),
    ("Personalized learner onboarding", DASH, CHECK),
    ("AI-powered recommendation engine", DASH, CHECK),
    ("AI-powered search experience", DASH, CHECK),
    ("BizConnect integration (*1 complimentary)", DASH, CHECK),
    ("group", "Service"),
    ("White glove implementation &amp; support", CHECK, CHECK),
    ("Dedicated Client Success Manager", CHECK, CHECK),
    ("Onboarded in 45 days or less", CHECK, CHECK),
    ("Strategic program support &amp; reviews", DASH, CHECK),
]

FAQS = [
    ("What is the average cost of an LMS?",
     "There can be quite a wide range when it comes to LMS pricing. Every provider has their own unique pricing model based on term length, user number, functionality, and features. A recent Capterra survey found that the typical LMS buyer is willing to pay between $15 and $40 per user per month."),
    ("How much does employee training cost?",
     "The cost of employee training varies based on organization size and priorities. A recent report by Training Magazine showed that companies across all sizes spent an average of $954 per employee per year. However, employee training is an investment — one that can return up to $7 for every dollar spent."),
    ("How do you calculate employee training cost?",
     "Employee training cost can be calculated in many ways. One popular method is dividing the total cost across the number of learners. It’s also important to measure ROI — try to include revenue saved by increased productivity, employee retention, and other benefits of investment in employee development."),
    ("How to estimate the cost of a training program?",
     "Estimating costs often depends on the scale and scope of the learning and development strategy. Some programs are short-term and singularly focused, such as mandatory compliance training. If you’re interested in a specific solution, many employee development providers will give you a free demo and explain pricing so you can make the best choice."),
    ("Do you offer content-only packages?",
     "Yes! We recommend coupling our extensive content library with our BizLMS platform for the best experience, however, content-only packages are available for each of our three plans — BizComply, BizEssentials, and BizSkills."),
    ("What does the implementation process look like?",
     "Every BizLibrary client receives white-glove implementation support and is onboarded in 45 days or less with little to no lift from your IT team. You’ll be paired with a dedicated Client Success Manager from day one."),
]

QUOTES = [
    ("BizLibrary is allowing us to complete employee compliance training virtually, but also offer professional development. The platform is intuitive and the content library is constantly growing.",
     "Dustin H.", "Learning &amp; Development Manager", "Enterprise (1000+ employees)"),
    ("Our company has tried several LMS platforms before turning to BizLibrary. From implementation to today, the folks at BizLibrary have been incredibly hands on, helpful, prompt, and friendly. We truly feel like a valued customer.",
     "Hannah M.", "Senior Training &amp; Recruiting Specialist", "Mid-Market Organization"),
    ("BizLibrary fan since 2018! The off-the-shelf content is new every week, and we've never had a problem pulling course records for audit purposes. Having a dedicated client relations manager is very helpful.",
     "Michelle M.", "Director of Training &amp; Development", "Mid-Market Organization"),
]


def _compare_rows() -> str:
    out = []
    for row in COMPARE:
        if row[0] == "group":
            out.append(f'<tr class="cmp-group"><th colspan="3" scope="colgroup">{row[1]}</th></tr>')
        else:
            label, a, b = row
            out.append(f'<tr><th scope="row">{label}</th><td>{a}</td><td>{b}</td></tr>')
    return "\n      ".join(out)


def _faqs() -> str:
    return "\n    ".join(
        f'<details class="faq"><summary>{q}<span class="faq-icon" aria-hidden="true"></span></summary><div class="faq-a"><p>{a}</p></div></details>'
        for q, a in FAQS
    )


def _quotes() -> str:
    return "\n      ".join(
        f'''<figure class="quote-card">
        <blockquote>“{q}”</blockquote>
        <figcaption><b>{who}</b><span>{role}</span><span>{org}</span></figcaption>
      </figure>'''
        for q, who, role, org in QUOTES
    )


def build_pricing() -> str:
    body = f'''
<section class="hero compact">
  <div class="wrap">
    <div class="eyebrow">Pricing</div>
    <h1>Pre-built Solutions for Every Team</h1>
    <p class="sub">Start with BizComply for audit-ready compliance, or choose BizEssentials to go beyond compliance with onboarding, upskilling, and leadership development - all in one platform built for small teams.</p>
    <div class="cta-row">
      <a class="btn lg" href="demo.html">Book a Demo</a>
      <span class="quiet" style="cursor:default">Speak with a learning expert today</span>
    </div>
  </div>
</section>

<section class="section" style="padding-top:20px">
  <div class="wrap">
    <div class="plan-grid">
      <div class="card plan">
        <h2 class="plan-name">BizComply</h2>
        <p>For organizations focused on risk mitigation and building safe, inclusive workplaces.</p>
        <dl class="plan-specs">
          <div><dt>Content</dt><dd>200 curated courses with best-practice program curriculum</dd></div>
          <div><dt>Platform</dt><dd>BizLMS with branded site, assignment management &amp; reporting</dd></div>
          <div><dt>Service</dt><dd>Dedicated Client Success Manager, onboarded in 45 days</dd></div>
        </dl>
        <div class="plan-note">Content-only plan variation available</div>
        <div class="plan-cta"><a class="btn ghost-light" href="demo.html">Book a Demo</a></div>
      </div>

      <div class="card plan featured">
        <span class="tag plan-flag">Most Popular</span>
        <h2 class="plan-name">BizEssentials</h2>
        <p>For organizations delivering multiple training programs with role-specific upskilling.</p>
        <dl class="plan-specs">
          <div><dt>Content</dt><dd>Unlimited access to 13,800+ courses, including titles supporting 33+ languages</dd></div>
          <div><dt>Platform</dt><dd>BizLMS + AI module with personalized recommendations</dd></div>
          <div><dt>Service</dt><dd>Strategic program support &amp; recurring program reviews</dd></div>
        </dl>
        <div class="plan-note">Content-only plan variation available</div>
        <div class="plan-cta"><a class="btn" href="demo.html">Book a Demo</a></div>
      </div>
    </div>

    <div class="addons">
      <div class="eyebrow">Optional AI Add-ons</div>
      <div class="addon-card">
        <div>
          <h3><a href="products/bizskills.html">BizSkills</a> - AI Powered Personalized Upskilling Module</h3>
          <p>Automatically connects job roles, required skills, and curated learning content to deliver personalized development paths at scale.</p>
        </div>
      </div>
      <p class="addons-terms">Flexible 1–3 year contract terms available, with discounts for longer partnerships</p>
    </div>
  </div>
</section>

<section class="section canvas">
  <div class="wrap">
    <div class="sec-center">
      <h2>Compare Plans &amp; Functionality</h2>
    </div>
    <div class="cmp-wrap">
      <table class="cmp">
        <thead>
          <tr><th scope="col"><span class="sr-only">Functionality</span></th><th scope="col">BizComply</th><th scope="col">BizEssentials</th></tr>
        </thead>
        <tbody>
      {_compare_rows()}
        </tbody>
      </table>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-center">
      <div class="eyebrow">Trusted by 4,000+ organizations worldwide</div>
      <h2>Real Results from Real Organizations</h2>
      <p>Cut the training chaos and spend more time driving measurable business outcomes.</p>
    </div>
    <div class="results-grid">
      <div class="result"><div class="v">$800K</div><div class="k">Risk Mitigated</div><p>Compliance training that keeps people safe and your organization protected from costly violations.</p></div>
      <div class="result"><div class="v">25%</div><div class="k">More Internal Promotions</div><p>Upskilling and leadership development that grows your next generation of leaders from within.</p></div>
      <div class="result"><div class="v">+56pt</div><div class="k">Skill Score Jump</div><p>Monthly, measurable skill growth your leaders can actually see and track across teams.</p></div>
    </div>
    <div class="sec-center" style="margin-top:32px"><a class="link" href="customers/index.html">Explore Client Success Stories →</a></div>
  </div>
</section>

<section class="section canvas">
  <div class="wrap">
    <div class="sec-center">
      <div class="eyebrow">What our clients say</div>
      <h2>Trusted by L&amp;D Leaders Everywhere</h2>
      <div class="g2-score"><b>4.6</b><span>on G2 · 139+ reviews on G2</span></div>
    </div>
    <div class="quote-grid">
      {_quotes()}
    </div>
  </div>
</section>

<section class="section trust-band">
  <div class="wrap trust-split">
    <div>
      <h2>Our Reputation in the Training Industry</h2>
      <p>Major industry players like Brandon Hall, Training Industry, G2, and more recognize excellence in our products and services through new awards every year.</p>
    </div>
    {g2_badges("", "Recognized on G2")}
  </div>
</section>

<section class="section">
  <div class="wrap faq-wrap">
    <div class="sec-center">
      <h2>Frequently Asked Questions</h2>
      <p>Everything you need to know about our pricing and packages.</p>
    </div>
    {_faqs()}
  </div>
</section>

{closing_cta("", heading="Request a Custom Quote", sub="No hidden implementation fees. Scalable per-user licensing with 1, 2, or 3-year terms. Submit your email and a learning expert will reach out within one business day.")}
'''
    return render_page(
        title="Pricing — Pre-built Solutions for Every Team | BizLibrary",
        description="Start with BizComply for audit-ready compliance, or choose BizEssentials to go beyond compliance with onboarding, upskilling, and leadership development.",
        prefix="",
        active="pricing",
        body_html=body,
    )
