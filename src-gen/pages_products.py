"""Product & Developer pages (6): bizlms, bizready, content-libraries, bizskills, bizai, developers."""
from layout import render_page, proof_rail, closing_cta, logo_bar, g2_badges


def build_product_pages():
    pages = {}

    # 6. BizLMS (products/bizlms.html)
    bizlms_body = f'''
<section class="hero compact">
  <div class="wrap">
    <div class="eyebrow">BizLMS · Learning Management System</div>
    <h1>Small teams can make a big difference with BizLMS</h1>
    <p class="sub">Run compliance, onboarding, and employee development without building a bigger training team. BizLMS combines an easy-to-use business learning management system, ready-made training content, and AI-powered tools with people who help you put them to work.</p>
    <div class="cta-row">
      <a class="btn lg" href="../demo.html">Get a Personalized Demo</a>
      <a class="quiet" href="content-libraries.html">Explore Content Libraries <span class="arrow">→</span></a>
    </div>
  </div>
</section>

<section class="section product-shot" style="padding-top:8px">
  <div class="wrap">
    <div class="stage-outer shot-frame">
      <div class="stage-window">
        <div class="stage-chrome">
          <div class="chrome-lights"><i></i><i></i><i></i></div>
          <div class="chrome-url">app.bizlibrary.com/dashboard</div>
          <div style="width:44px"></div>
        </div>
        <img src="../assets/brand/product/bizlms-admin-dashboard.png" alt="BizLMS admin dashboard showing assignment status, active learners, approvals, leaderboard, and top topics by launches" width="613" height="408" decoding="async">
      </div>
    </div>
    <p class="shot-caption">Reporting and insights with the Admin Dashboard: see the whole story, at a glance.</p>
  </div>
</section>

<section class="section" style="padding-top:16px">
  <div class="wrap">
    <div class="steps-grid">
      <div class="step">
        <div class="n">REDUCE RISK</div>
        <h3>Reduce risk</h3>
        <p>Deliver required training, automate recurring assignments, and maintain clear completion records for audits and internal reporting.</p>
      </div>
      <div class="step">
        <div class="n">RAMP EMPLOYEES FASTER</div>
        <h3>Ramp employees faster</h3>
        <p>Launch structured onboarding and digital employee training with ready-made content, learning paths, and reporting already in place.</p>
      </div>
      <div class="step">
        <div class="n">BUILD SKILLS AND LEADERS</div>
        <h3>Build skills and leaders</h3>
        <p>Create role-relevant development plans, strengthen manager capability, and help employees prepare for what comes next.</p>
      </div>
    </div>
  </div>
</section>

{proof_rail(
    [("13,000<em>+</em>", "Courses · Ready-made content for compliance, safety, leadership, professional skills, and more."), ("500<em>+</em>", "Job Roles · Role-based learning support for scalable employee development."), ("1,500<em>+</em>", "Skills · Mapped skills and content that make personalized development easier.")],
    "We went from tracking compliance in spreadsheets to having everything automated. I pulled an audit report in 30 seconds last month—something that used to take me a full day. And our team actually completes their training now.",
    "Michelle M. · Director of Training &amp; Development"
)}

<section class="section canvas">
  <div class="wrap">
    <div class="split">
      <div>
        <div class="eyebrow">Reporting and compliance</div>
        <h2>Stay ready for the audit — not scrambling before it</h2>
        <p>Required training is only useful when you can prove who completed it, when they completed it, and what still needs attention. For safety and compliance teams, BizLMS makes training records easier to access and required learning easier to manage across office, field, frontline, and remote employees.</p>
        <a class="link" href="../solutions/compliance.html">Explore Compliance Training →</a>
      </div>
      <div class="card">
        <ul class="check-list">
          <li>Track recurring requirements and certifications</li>
          <li>Identify overdue training at a glance</li>
          <li>Monitor completions in real time</li>
          <li>Report progress by person, team, role, or program</li>
          <li>Maintain centralized learner records</li>
          <li>Give leaders visibility without rebuilding reports in Excel</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-center">
      <div class="eyebrow">How BizLMS works</div>
      <h2>From training need to measurable progress</h2>
    </div>
    <div class="steps-grid steps-5">
      <div class="step"><div class="n">01</div><h3>Choose or create training</h3><p>Search thousands of ready-made courses, upload your own materials, or turn company knowledge into custom training with BizCreate.</p></div>
      <div class="step"><div class="n">02</div><h3>Assign the right learning</h3><p>Build learning initiatives for employees, teams, roles, or locations. Automate recurring assignments and recertifications.</p></div>
      <div class="step"><div class="n">03</div><h3>Reach employees wherever they work</h3><p>Deliver self-paced, virtual, in-person, and blended learning through one consistent experience. Support office, frontline, hybrid, and remote employees with flexible online employee training.</p></div>
      <div class="step"><div class="n">04</div><h3>Help employees apply what they learn</h3><p>Use role-based development, personalized recommendations, and AI-powered practice to move beyond passive course completion.</p></div>
      <div class="step"><div class="n">05</div><h3>Track progress and report results</h3><p>Monitor completion, identify gaps, maintain training records, and give leadership a clearer view of program performance.</p></div>
    </div>
  </div>
</section>

<section class="section canvas">
  <div class="wrap">
    <div class="sec-center">
      <div class="eyebrow">Solutions and pricing</div>
      <h2>Choose the right LMS for your business</h2>
      <p>BizLibrary offers two core solutions based on the programs your organization needs to run. Content-only options are available for BizComply and BizEssentials. Flexible one-, two-, and three-year terms are available, with discounts for longer partnerships.</p>
    </div>
    <div class="card-grid">
      <div class="card">
        <h3>BizComply</h3>
        <p>Build a stronger compliance program — for organizations focused on required training, risk reduction, and safer, more inclusive workplaces.</p>
        <ul class="check-list">
          <li>200 curated compliance courses</li>
          <li>Best-practice program curriculum</li>
          <li>BizLMS administration, assignments, and reporting</li>
          <li>Platform branding</li>
          <li>Dedicated Client Success Manager</li>
          <li>White-glove implementation, onboarding in 45 days or less</li>
        </ul>
      </div>
      <div class="card featured">
        <span class="tag">Most Popular</span>
        <h3>BizEssentials</h3>
        <p>Bring compliance and employee development together — for organizations managing onboarding, leadership development, professional skills, and role-specific upskilling.</p>
        <ul class="check-list">
          <li>13,000+ courses</li>
          <li>Titles supporting 60+ languages</li>
          <li>BizLMS administration and reporting</li>
          <li>AI-powered tools and personalized recommendations</li>
          <li>Dedicated Client Success Manager</li>
          <li>Strategic program support and recurring reviews</li>
          <li>White-glove implementation</li>
        </ul>
      </div>
      <div class="card">
        <h3>BizSkills Add-On</h3>
        <p>Scale personalized employee development — add role-based skill mapping, development plans, and personalized learning recommendations to BizEssentials.</p>
        <ul class="check-list">
          <li>Role-based skill mapping</li>
          <li>Personalized development plans</li>
          <li>Personalized learning recommendations</li>
          <li>Manager development framework</li>
          <li>Career pathing and internal mobility</li>
        </ul>
      </div>
    </div>
    <div class="sec-center" style="margin-top:32px"><a class="link" href="../pricing.html">Compare LMS Plans and Pricing →</a></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split">
      <div>
        <div class="eyebrow">Integrations</div>
        <h2>Does BizLMS integrate with our HRIS?</h2>
        <p>BizLMS supports HRIS synchronization, SSO, SCIM, APIs, and integrations with major HR and identity platforms.</p>
        <a class="link" href="../developers/index.html">Explore the Developers Portal →</a>
      </div>
      <div class="card">
        <span class="tag">Support</span>
        <h3>What support is included?</h3>
        <p>Customers receive a dedicated Client Success Manager and ongoing support. BizEssentials also includes strategic program support and recurring business reviews.</p>
        <p style="margin-top:12px">BizLibrary's white-glove onboarding process is designed to get customers launched in 45 days or less, with little to no IT lift.</p>
      </div>
    </div>
  </div>
</section>

{closing_cta("../", heading="Find the right LMS for your business", sub="See how BizLMS can help your team reduce risk, ramp employees faster, deliver effective online employee training, and build the skills your organization needs.", alt_text="Explore Customer Stories", alt_href="customers/index.html")}
'''
    pages["products/bizlms.html"] = render_page(
        title="BizLMS — Enterprise Learning Management System | BizLibrary",
        description="Automate role-based assignments, compliance tracking, and executive analytics with BizLMS.",
        prefix="../",
        active="platform",
        body_html=bizlms_body,
    )

    # 7. BizReady (products/bizready.html) — WITH WORKING INTERACTIVE 60-SEC ROLEPLAY DEMO
    bizready_body = f'''
<section class="dark-hero">
  <div class="wrap">
    <div class="top">
      <div class="eyebrow on-dark">AI-Powered Learning</div>
      <h1>Because Practice Makes Ready</h1>
      <p class="sub">BizReady transforms passive video learning into active practice with AI-powered coaching and roleplays that turn knowledge into real-world skills</p>
      <div class="cta-row">
        <a class="btn lg" href="#roleplay-studio">Try a 60-Second Roleplay</a>
        <a class="quiet white" href="../demo.html">Book a Demo <span class="arrow">→</span></a>
      </div>
    </div>

    <div class="rp-shell" id="roleplay-studio" data-bizready-demo>
      <div class="rp-tabs" role="tablist" aria-label="Roleplay scenarios">
        <button type="button" class="rp-tab on" data-scenario="coaching">Performance Coaching</button>
        <button type="button" class="rp-tab" data-scenario="sales">Enterprise Sales Objection</button>
        <button type="button" class="rp-tab" data-scenario="hr">HR Policy Escalation</button>
        <div class="right"><i></i>Interactive demo · no sign-up</div>
      </div>
      <div class="rp-stage">
        <div class="rp-studio">
          <div class="rp-sh">
            <span class="live"><i></i><span data-rp-timer>LIVE DEMO · 00:42</span></span>
            <span class="sc" data-rp-scenario>Scenario 01 · Giving difficult feedback</span>
          </div>
          <div class="rp-persona">
            <div class="rp-orb"><div class="core" data-rp-initials>MC</div></div>
            <div>
              <div class="nm" data-rp-name>Maya Chen · Senior Account Lead</div>
              <div class="rl">AI persona · interactive practice</div>
            </div>
            <div class="wave" aria-hidden="true">
              <i style="height:6px"></i><i style="height:12px"></i><i style="height:18px"></i><i style="height:10px"></i><i style="height:21px"></i><i style="height:14px"></i><i style="height:18px"></i><i style="height:8px"></i><i style="height:14px"></i><i style="height:6px"></i>
            </div>
          </div>

          <div class="rp-tx" data-rp-tx aria-live="polite"></div>

          <div class="rp-suggestions" data-rp-suggestions aria-label="Suggested replies"></div>

          <div class="rp-input-row">
            <input type="text" data-rp-input placeholder="Type your reply or click a suggestion above..." aria-label="Type your roleplay reply">
            <button type="button" class="rp-send" data-rp-send>Send reply</button>
          </div>
        </div>

        <div class="rp-rub">
          <div class="rh">
            <b>Coaching Rubric</b>
            <span class="pb-pill" data-rp-playbook>✓ Company Playbook v2.4 Active</span>
          </div>
          <div class="scorebox">
            <svg width="84" height="84" viewBox="0 0 96 96" aria-hidden="true">
              <circle cx="48" cy="48" r="40" stroke="#E1EAE6" stroke-width="8" fill="none"/>
              <circle data-rp-ring cx="48" cy="48" r="40" stroke="#00AB3F" stroke-width="8" fill="none" stroke-linecap="round" stroke-dasharray="216 251" transform="rotate(-90 48 48)"/>
              <text data-rp-score x="48" y="56" text-anchor="middle" fill="#1C4A53" font-family="Catamaran" font-weight="800" font-size="28">86</text>
            </svg>
            <div class="cap">
              <b data-rp-score-title>Readiness score · 86/100</b>
              Updated live after each turn, scored against your playbook.
            </div>
          </div>
          <div class="sig-list">
            <div class="t">Real-time evaluation</div>
            <div class="sr"><span>Empathy &amp; Clarity</span><span class="v" data-rp-empathy>94%</span><div class="bar"><i data-rp-empathy-bar style="width:94%"></i></div></div>
            <div class="sr"><span>Ownership &amp; Accountability</span><span class="v" data-rp-ownership>88%</span><div class="bar"><i data-rp-ownership-bar style="width:88%"></i></div></div>
            <div class="sr"><span>Policy Alignment</span><span class="v ok" data-rp-policy>Passed</span></div>
          </div>
          <div class="next-box">
            <div class="t">Recommended next step</div>
            <p data-rp-next>Close the loop: confirm a specific follow-up date and how Maya will hear about account changes first.</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-center">
      <div class="eyebrow">Seamless Integration</div>
      <h2>From Watching to Doing in Seconds</h2>
      <p>BizReady extends your existing BizLibrary lessons with AI-powered coaching and practice and no separate tools or complex setup is required.</p>
    </div>
    <div class="steps-grid steps-4">
      <div class="step"><div class="n">01</div><h3>Watch the Lesson</h3><p>Employees complete a BizLibrary video lesson on a skill like coaching, feedback, or customer service.</p></div>
      <div class="step"><div class="n">02</div><h3>Practice with AI Coaching</h3><p>Immediately after, they enter realistic AI-powered coaching scenarios to apply what they learned.</p></div>
      <div class="step"><div class="n">03</div><h3>Get Personalized Coaching</h3><p>The AI coach provides instant, personalized feedback on their responses and technique.</p></div>
      <div class="step"><div class="n">04</div><h3>Build Confidence</h3><p>Repeat until confident. Track progress and demonstrate skill mastery.</p></div>
    </div>
  </div>
</section>

{proof_rail(
    [("75%", "Retention with practice"), ("6x", "More learning gains"), ("60%", "Faster to competency")],
    "It feels like practicing with a real person, incredibly realistic and engaging.",
    "What Learners Are Saying About BizReady"
)}

<section class="section canvas">
  <div class="wrap">
    <div class="sec-center">
      <h2>Powerful Capabilities</h2>
      <p>BizReady gives organizations AI-powered coaching and practice at scale, while building stronger people skills without requiring exhaustive 1:1 coaching time.</p>
    </div>
    <div class="card-grid">
      <div class="card"><h3>Realistic AI Conversations</h3><p>Lifelike coaching scenarios that mirror real workplace conversations employees face every day.</p></div>
      <div class="card"><h3>AI-Powered Coaching</h3><p>Intelligent coaching provides immediate, personalized feedback on communication, technique, and approach.</p></div>
      <div class="card"><h3>Progress Tracking</h3><p>Detailed analytics show skill development over time for individuals and teams.</p></div>
      <div class="card"><h3>Safe Practice Space</h3><p>Employees can practice difficult conversations without real-world consequences.</p></div>
      <div class="card"><h3>Seamless Integration</h3><p>Works alongside your existing BizLibrary content to reinforce learning immediately.</p></div>
      <div class="card"><h3>Scalable Training</h3><p>Deploy consistent, high-quality practice experiences across your entire organization.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-center">
      <div class="eyebrow">Real-World Practice</div>
      <h2>Practice the Conversations That Matter Most</h2>
      <p>AI coaching adapts to each learner's responses, providing personalized guidance that builds real skills through realistic practice.</p>
    </div>
    <div class="card-grid">
      <div class="card"><h3>Customer Service</h3><p>Practice handling complaints, de-escalation, and delivering exceptional service.</p><ul class="check-list"><li>Handling difficult customers</li><li>Product troubleshooting</li><li>Service recovery</li></ul></div>
      <div class="card"><h3>Leadership &amp; Management</h3><p>Build confidence in coaching, feedback, and difficult conversations.</p><ul class="check-list"><li>Performance reviews</li><li>Giving constructive feedback</li><li>Conflict resolution</li></ul></div>
      <div class="card"><h3>Compliance &amp; Safety</h3><p>Reinforce critical procedures through realistic practice scenarios.</p><ul class="check-list"><li>Safety protocols</li><li>Policy enforcement</li><li>Incident reporting</li></ul></div>
      <div class="card"><h3>Sales Enablement</h3><p>Master objection handling, discovery calls, and closing techniques.</p><ul class="check-list"><li>Cold calling</li><li>Objection handling</li><li>Negotiation skills</li></ul></div>
      <div class="card"><h3>Communication Skills</h3><p>Improve presentation, negotiation, and interpersonal communication.</p><ul class="check-list"><li>Active listening</li><li>Delivering bad news</li><li>Cross-team collaboration</li></ul></div>
      <div class="card"><h3>HR &amp; People Ops</h3><p>Practice sensitive conversations around policies, benefits, and employee relations.</p><ul class="check-list"><li>Exit interviews</li><li>Benefits explanation</li><li>Policy clarification</li></ul></div>
    </div>
  </div>
</section>

{closing_cta("../", heading="Bridge the Gap Between Learning and Performance", sub="See how BizLibrary provides a holistic approach to learning and development with BizReady AI-powered coaching and practice.", alt_text="Explore BizReady API roadmap", alt_href="developers/index.html#ecosystem")}
'''
    pages["products/bizready.html"] = render_page(
        title="BizReady — AI Roleplay & Readiness Coaching | BizLibrary",
        description="Practice performance coaching, sales objections, and HR escalations with BizReady AI roleplay grounded in your playbooks.",
        prefix="../",
        active="bizready",
        body_html=bizready_body,
        dark_nav=True,
        sticky_mode="bizready",
    )

    # 8. Content Libraries (products/content-libraries.html)
    content_body = f'''
<section class="hero compact">
  <div class="wrap">
    <div class="eyebrow">BizLibrary Content Library</div>
    <h1>The off-the-shelf training library people love to learn from.</h1>
    <p class="sub">Get 13,000+ expertly curated employee training courses, backed by in-house production, trusted producer partners, and tools that help you find the right content faster.</p>
    <div class="cta-row">
      <a class="btn lg" href="../demo.html">Get a Product Tour</a>
      <a class="quiet" href="../developers/index.html">Integrate via Content API <span class="arrow">→</span></a>
    </div>
  </div>
</section>

<section class="section" style="padding-top:16px">
  <div class="wrap">
    <div class="lib-box" data-filter-group>
      <div class="lib-top">
        <div class="pill-tabs">
          <button type="button" class="pill-tab on" data-filter-tab="all">All Categories</button>
          <button type="button" class="pill-tab" data-filter-tab="leadership">Leadership</button>
          <button type="button" class="pill-tab" data-filter-tab="compliance">Compliance</button>
          <button type="button" class="pill-tab" data-filter-tab="hr">HR</button>
          <button type="button" class="pill-tab" data-filter-tab="sales">Sales</button>
          <button type="button" class="pill-tab" data-filter-tab="it">IT &amp; Cybersecurity</button>
          <button type="button" class="pill-tab" data-filter-tab="safety">Workplace Safety</button>
        </div>
        <div class="lib-search">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#8AA0AA" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
          <input type="search" placeholder="Search courses..." aria-label="Search courses" data-filter-search>
        </div>
      </div>

      <div class="lessons-grid three">
        <div class="lesson-card" data-filter-item data-category="leadership">
          <div class="lesson-thumb" style="background:var(--mint)"><span class="cat" style="color:var(--green)">Leadership</span><div class="tt" style="color:var(--teal)">Coaching for Performance</div><div class="play" style="background:var(--teal)"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#fff"/></svg></div></div>
          <div class="lesson-meta"><div class="series">SVL_100000 · New Manager Series</div><div class="row"><span class="fmt">Video Lesson</span><span class="pill">5 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="compliance">
          <div class="lesson-thumb" style="background:var(--teal)"><span class="cat" style="color:#7FE0A3">Compliance</span><div class="tt" style="color:#fff">Preventing Workplace Harassment</div><div class="play" style="background:#fff"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#1C4A53"/></svg></div></div>
          <div class="lesson-meta"><div class="series">State-Specific · Annual Compliance</div><div class="row"><span class="fmt">Video + Quiz</span><span class="pill">7 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="hr">
          <div class="lesson-thumb" style="background:var(--mint2)"><span class="cat" style="color:var(--teal)">HR</span><div class="tt" style="color:var(--teal)">Navigating Difficult Conversations</div><div class="play" style="background:var(--teal)"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#fff"/></svg></div></div>
          <div class="lesson-meta"><div class="series">People Leadership · Core Track</div><div class="row"><span class="fmt">Video + Roleplay</span><span class="pill">6 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="sales">
          <div class="lesson-thumb" style="background:var(--midnight)"><span class="cat" style="color:#7FE0A3">Sales</span><div class="tt" style="color:#fff">Handling Price Objections</div><div class="play" style="background:var(--sig)"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#0B2A1A"/></svg></div></div>
          <div class="lesson-meta"><div class="series">Enterprise Sales Enablement</div><div class="row"><span class="fmt">Video + Practice</span><span class="pill">5 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="it">
          <div class="lesson-thumb" style="background:var(--teal)"><span class="cat" style="color:#7FE0A3">IT &amp; Cybersecurity</span><div class="tt" style="color:#fff">Phishing &amp; Social Engineering Defense</div><div class="play" style="background:#fff"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#1C4A53"/></svg></div></div>
          <div class="lesson-meta"><div class="series">Security Awareness · Required</div><div class="row"><span class="fmt">Interactive Lesson</span><span class="pill">4 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="safety">
          <div class="lesson-thumb" style="background:var(--mint)"><span class="cat" style="color:var(--green)">Workplace Safety</span><div class="tt" style="color:var(--teal)">OSHA Lockout / Tagout Essentials</div><div class="play" style="background:var(--teal)"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#fff"/></svg></div></div>
          <div class="lesson-meta"><div class="series">Plant &amp; Field Safety · OSHA</div><div class="row"><span class="fmt">Micro-video + Check</span><span class="pill">6 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="leadership">
          <div class="lesson-thumb" style="background:var(--mint2)"><span class="cat" style="color:var(--teal)">Leadership</span><div class="tt" style="color:var(--teal)">Delegation &amp; Clear Accountability</div><div class="play" style="background:var(--teal)"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#fff"/></svg></div></div>
          <div class="lesson-meta"><div class="series">Manager Accelerator · Lesson 3</div><div class="row"><span class="fmt">Video Lesson</span><span class="pill">5 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="compliance">
          <div class="lesson-thumb" style="background:var(--midnight)"><span class="cat" style="color:#7FE0A3">Compliance</span><div class="tt" style="color:#fff">HIPAA &amp; Patient Privacy Basics</div><div class="play" style="background:var(--sig)"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#0B2A1A"/></svg></div></div>
          <div class="lesson-meta"><div class="series">Healthcare Compliance Track</div><div class="row"><span class="fmt">Video + Quiz</span><span class="pill">6 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="safety">
          <div class="lesson-thumb" style="background:var(--teal)"><span class="cat" style="color:#7FE0A3">Workplace Safety</span><div class="tt" style="color:#fff">Hazard Communication &amp; SDS</div><div class="play" style="background:#fff"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#1C4A53"/></svg></div></div>
          <div class="lesson-meta"><div class="series">Frontline Safety · OSHA</div><div class="row"><span class="fmt">Micro-video</span><span class="pill">5 min</span></div></div>
        </div>
      </div>

      <div class="lib-foot">
        <span data-filter-count>Showing 9 of 9 featured items</span>
        <span>Multilingual captions · SCORM 1.2 · AICC · xAPI · Content API v1.1</span>
      </div>
    </div>
  </div>
</section>

<section class="section canvas">
  <div class="wrap">
    <div class="sec-center">
      <h2>Browse employee training courses by topic</h2>
      <p>Find the right training for every need on your list. One week, you may be focused on compliance. The next, a new manager needs support, a safety issue needs attention, or a team needs stronger communication skills. BizLibrary brings those needs together in one place, with content organized by topic and subtopic so you can move from a broad goal to a focused set of courses in just a few clicks. Get a content sample by exploring our playlists!</p>
    </div>
    <div class="card-grid">
      <div class="card"><h3>Compliance and HR</h3><p>Cover harassment prevention, employment law, ethics, cybersecurity awareness, workplace conduct, and workplace violence prevention with current, practical content.</p></div>
      <div class="card"><h3>Leadership and management</h3><p>Support new managers, experienced leaders, and future leaders with training on coaching, feedback, delegation, performance, communication, and team development.</p></div>
      <div class="card"><h3>Workplace and professional skills</h3><p>Help employees strengthen the skills they use every day, including communication, collaboration, time management, customer service, and emotional intelligence.</p></div>
      <div class="card"><h3>Safety and industry training</h3><p>Deliver workplace safety, OSHA, technical, and industry-specific training through BizLibrary content and specialist producer partners.</p></div>
      <div class="card"><h3>Technology and emerging skills</h3><p>Keep teams moving with training on software, digital tools, AI, cybersecurity, and other rapidly changing workplace capabilities.</p></div>
      <div class="card"><h3>Health wellness, and workplace culture</h3><p>Support healthier, more respectful workplaces with content on wellbeing, inclusion, conflict, resilience, and employee experience.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-center">
      <h2>The library gets better every month, not just bigger.</h2>
      <p>While other libraries count courses, we make every course count. New titles arrive every month. Aging content is reviewed every quarter. Learner ratings, client feedback, workplace trends, and legal changes all shape what stays, what improves, and what gets replaced.</p>
    </div>
    <div class="steps-grid steps-4" style="margin-top:36px">
      <div class="step"><div class="n">IN-HOUSE PRODUCTION</div><h3>Made in-house. Built with real expertise.</h3><p>Our professional production team works with subject matter experts to create original training based on client requests, workplace trends, emerging needs, and changing regulations. Because the team is in-house, BizLibrary can respond quickly to create credible, practical training that doesn't compromise quality or consistency.</p></div>
      <div class="step"><div class="n">ACTIVE CURATION</div><h3>The specialist depth your industry needs, without patching in specialist providers</h3><p>Trusted producer partners like Jeff Havens, 30 Minute Mentors, Skillsoft, ClickSafety, and Vector Solutions bring deep expertise across technical training and industry-specific needs. Thanks to our partnerships, the collection is able to provide deeply specific and relevant training across multiple industry verticals as if you'd chosen a specialist provider outright—in addition to providing excellent professional development content that a specialist wouldn't offer.</p></div>
      <div class="step"><div class="n">PRODUCER PARTNERSHIPS</div><h3>Every course earns its keep.</h3><p>BizLibrary watches what learners rate, what clients request, what workplaces need, and what laws change. Courses that stay relevant, useful, and well-loved remain in the library. Aging, underused, or lower-rated titles are reviewed every quarter, and when something retires, we recommend a stronger replacement so your programs keep moving.</p></div>
      <div class="step"><div class="n">LEARNING IN THE FLOW OF WORK</div><h3>Built for the workday, not a training marathon.</h3><p>BizLibrary content is designed to be concise, on-demand, mobile-friendly, and easy to fit into a busy schedule. With microlearning videos, interactive eLearning courses, quizzes, and downloadable support materials, employees can learn what they need and put it to use without stepping away from the job for hours at a time.</p></div>
    </div>
  </div>
</section>

<section class="section canvas">
  <div class="wrap">
    <div class="sec-center">
      <h2>Off-the-shelf, customized, or custom training— all in one place</h2>
      <p>Start with ours. Make it yours. Practice it for real. BizLibrary gives you a practical path for off-the-shelf training courses and custom employee training that's uniquely your organization's. 13,000+ ready-to-use courses, customized lessons, original content built from your own materials, and AI-powered roleplay helps employees practice what they learn.</p>
    </div>
    <div class="steps-grid steps-4" style="margin-top:36px">
      <div class="step"><div class="n">01</div><h3>Off-the-shelf training</h3><p>Launch quickly with curated courses and ready-made programs across compliance, leadership, safety, workplace skills, technology, and more.</p></div>
      <div class="step"><div class="n">02</div><h3>Customizable BizLibrary content</h3><p>Adapt BizLibrary-produced lessons to reflect your policies, culture, branding, and goals. Update titles and descriptions, add support materials, and tailor interactions and quiz questions.</p></div>
      <div class="step"><div class="n">03</div><h3>Original training with BizCreate</h3><p>Turn your policies, scripts, presentations, and web content into branded training without starting from a blank page or relying on a full production team.</p></div>
      <div class="step"><div class="n">04</div><h3>Built-in BizReady roleplays</h3><p>Move employees from watching to doing with realistic workplace scenarios, immediate feedback, and a safe place to build confidence before applying the skill on the job.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-center">
      <h2>Great content should show up in the way people work.</h2>
      <p>The value of a content library is not measured by how many courses it holds. It shows up when managers communicate better, employees apply new skills, compliance programs stay on track, and lean HR and L&amp;D teams can support more of the business without adding more vendors or more work.</p>
    </div>
    <div class="card-grid two" style="margin-top:36px">
      <div class="card">
        <span class="tag">Business Impact</span>
        <h3>Intek Plastics</h3>
        <p><b>$860k+</b> saved annually through accessible training and stronger audit readiness</p>
        <p>$60k saved by fitting training into employees' existing shifts instead of paying overtime. $800k+ in audit fines avoided annually by keeping employees current on safety, compliance, and quality-control training. 100% safety scorecard achieved year after year</p>
      </div>
      <div class="card">
        <span class="tag">Leadership in Action</span>
        <h3>Milo's Tea Company</h3>
        <p><b>97%</b> rated the experience positively</p>
        <p>Milo's combined on-demand learning, microlearning, peer Coaching Circles, and practical commitments to help leaders apply what they learned to delegation, strategic thinking, team relationships, and day-to-day management.</p>
      </div>
    </div>
  </div>
</section>

{closing_cta("../", heading="Give your people training they will use—and your team a content partner that helps make it work.", sub="See how BizLibrary brings together 13,000+ expertly curated courses, in-house production, trusted producer partners, customization, content guidance, and realistic practice in one connected online employee training experience.")}
'''
    pages["products/content-libraries.html"] = render_page(
        title="Content Libraries — 13,000+ Micro-Learning Courses | BizLibrary",
        description="Browse BizLibrary's 13,000+ curated micro-learning courses across Leadership, Compliance, HR, Sales, IT & Cybersecurity, and Workplace Safety.",
        prefix="../",
        active="platform",
        body_html=content_body,
    )

    # 9. BizSkills (products/bizskills.html)
    bizskills_body = f'''
<section class="hero compact">
  <div class="wrap">
    <div class="eyebrow">Meet BizSkills</div>
    <h1>The workforce upskilling platform that takes the guesswork out of personalized skills development</h1>
    <p class="sub">BizSkills brings skills management and training together in one place. Track the skills your people have, see the ones they need, and give every employee a personalized development plan, without building it all by hand.</p>
    <div class="cta-row">
      <a class="btn lg" href="../demo.html">Get a Product Tour</a>
      <a class="quiet" href="../pricing.html">Explore Pricing <span class="arrow">→</span></a>
    </div>
  </div>
</section>

<section class="section canvas" data-skills-mapper>
  <div class="wrap">
    <div class="split">
      <div>
<div class="eyebrow">Roles, skills, and training, already connected</div>
        <h2>Competency Management Without the Manual Mapping</h2>
        <p>Mapping every role to the right skills, and every skill to the right training, can take months. BizSkills does that work for you from day one.</p>
        <div class="pill-tabs" style="margin-top:24px">
          <button type="button" class="pill-tab on" data-role-btn="manager">People Manager</button>
          <button type="button" class="pill-tab" data-role-btn="sales">Enterprise AE</button>
          <button type="button" class="pill-tab" data-role-btn="ops">Plant Supervisor</button>
          <button type="button" class="pill-tab" data-role-btn="hr">HR Business Partner</button>
        </div>
      </div>
      <div class="card">
        <span class="tag">Role Blueprint</span>
        <h3 data-role-title>First-Time People Manager</h3>
        <p style="font-size:13.5px;color:var(--muted);margin-top:4px" data-role-meta>18 micro-courses · 2 BizReady roleplays</p>
        <div class="sig-list" data-role-list style="margin-top:16px"></div>
      </div>
    </div>
  </div>
</section>

{proof_rail(
    [("500<em>+</em>", "Job Roles · Choose from off-the-shelf job roles, customize them, or build your own from scratch."), ("1,500<em>+</em>", "Skills · Every role is already mapped to the skills it needs, using real labor market data from Lightcast."), ("9,000<em>+</em>", "Courses · Each skill connects to BizLibrary's award-winning content, so employees always know what to learn next.")],
    "[BizSkills] is an answer for my prayers because they've had career pathing on my plate for two years now, but I have zero time to work on career pathing.",
    "Sr. Compensation &amp; HR Specialist"
)}

<section class="section">
  <div class="wrap">
    <div class="sec-center">
      <div class="eyebrow">Built for everyone who grows</div>
      <h2>One Platform, Three Ways to Grow</h2>
    </div>
    <div class="steps-grid" style="margin-top:36px">
      <div class="step"><div class="n">01 · FOR HR AND L&amp;D LEADERS</div><h3>Launch a Skills Program Without Starting From Scratch</h3><p>Use BizSkills’ ready-made libraries as they are, or make them your own. Type in a job title and Skills Genie builds a custom role from real job postings across the web.</p><ul class="check-list"><li>500+ pre-built job roles</li><li>1,500+ customizable skills</li><li>Custom roles and skills</li><li>Skills Genie role builder</li><li>Insights Dashboard and reporting</li></ul></div>
      <div class="step"><div class="n">02 · FOR EMPLOYEES</div><h3>Career Pathing Employees Can Steer Themselves</h3><p>With Skill Interests, employees can explore skills beyond their current role, right from their homepage. Role Matches shows how their skills compare to other roles in your organization, with a percentage match and the exact skills they’d need to get there.</p><ul class="check-list"><li>Skill Interests</li><li>Self-ratings and re-ratings</li><li>Role Matches with percentage scores</li><li>Personalized content recommendations</li></ul></div>
      <div class="step"><div class="n">03 · FOR MANAGERS</div><h3>See Your Team's Strengths and Spot Internal Talent</h3><p>Managers rate their team’s skills, see where employees want to grow, and find internal candidates for open roles before posting them externally.</p><ul class="check-list"><li>Manager skill ratings</li><li>Visibility into employee skill interests</li><li>Internal candidate matching</li><li>Support for succession planning</li></ul></div>
    </div>
  </div>
</section>

<section class="section canvas">
  <div class="wrap">
    <div class="sec-center">
      <div class="eyebrow">Time: saved. Plan: made.</div>
      <h2>Upskilling Software That Gives HR Its Time Back</h2>
      <p>Personalized development used to mean endless spreadsheets and plans that were outdated before they were finished. BizSkills keeps it running for you.</p>
    </div>
    <div class="card-grid four" style="margin-top:36px">
      <div class="card"><h3>Skip the curriculum building</h3><p>Pre-mapped roles, skills, and content mean you can launch a skills program right away.</p></div>
      <div class="card"><h3>Personalize at scale</h3><p>Give every employee a plan that fits their role and skill level, without writing each one yourself.</p></div>
      <div class="card"><h3>Boost engagement and performance</h3><p>Employees get training that's relevant to their actual job, so they're more likely to use it.</p></div>
      <div class="card"><h3>Keep your best people</h3><p>When employees can see a future at your company, they're less likely to look for one somewhere else.</p></div>
    </div>
  </div>
</section>

{closing_cta("../", heading="See How BizSkills Fits Your Organization", sub="The workforce upskilling platform that takes the guesswork out of personalized skills development.")}
'''
    pages["products/bizskills.html"] = render_page(
        title="BizSkills — 1,500+ Skills Mapped to 500+ Roles | BizLibrary",
        description="Close workforce skill gaps with BizSkills: 1,500+ workplace skills mapped to 500+ job roles and 13,000+ curated courses.",
        prefix="../",
        active="platform",
        body_html=bizskills_body,
    )

    # 10. BizAI (products/bizai.html)
    bizai_body = f'''
<section class="hero compact">
  <div class="wrap">
    <div class="eyebrow">Meet BizAI</div>
    <h1>Prepare Your People for an AI-Powered Workplace</h1>
    <p class="sub">BizAI brings practical artificial intelligence into the flow of learning—helping your organization build AI fluency, create relevant training, personalize each learner's experience, and turn knowledge into workplace performance. AI education for your workforce. AI-powered tools throughout your learning experience.</p>
    <div class="cta-row">
      <a class="btn lg" href="../demo.html">Book a Demo</a>
      <a class="quiet" href="bizlms.html">Explore the BizLibrary Platform <span class="arrow">→</span></a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-center">
      <div class="eyebrow">AI readiness starts with your people</div>
      <h2>Help Every Learner Build the Skills to Work Confidently With AI</h2>
      <p>AI is changing how work gets done, but giving people access to new tools is not the same as preparing them to use those tools well. BizLibrary helps organizations build AI fluency across the workforce—from foundational understanding and practical application to responsible use, critical thinking, human judgment, and leadership in an AI-powered workplace.</p>
    </div>
    <div class="card-grid" style="margin-top:36px">
      <div class="card"><h3>Understand AI</h3><p>Help learners understand foundational AI concepts, capabilities, limitations, risks, and responsible-use principles.</p></div>
      <div class="card"><h3>Apply AI at Work</h3><p>Build the practical skills to identify useful applications, improve productivity, evaluate outputs, and work more effectively alongside AI.</p></div>
      <div class="card"><h3>Lead With Human Judgment</h3><p>Strengthen the critical thinking, communication, ethical decision-making, adaptability, and leadership skills that become even more important as AI adoption grows.</p></div>
    </div>
  </div>
</section>

<section class="section canvas">
  <div class="wrap">
    <div class="sec-center">
      <div class="eyebrow">More capacity for small teams</div>
      <h2>Deliver a Modern Learning Experience Without Adding More Manual Work</h2>
      <p>AI should not become another complicated tool for HR and L&amp;D teams to manage. It should make learning easier to create, easier to find, more relevant to each learner, and more likely to translate into workplace performance.</p>
    </div>
    <div class="card-grid four" style="margin-top:36px">
      <div class="card"><h3>Fill training gaps faster</h3><p>Create organization-specific content when off-the-shelf courses don't cover the need.</p></div>
      <div class="card"><h3>Make learning more relevant to each person</h3><p>Use roles, interests, and goals to guide learners toward useful content.</p></div>
      <div class="card"><h3>Reduce the time learners spend searching</h3><p>Intent-based search and recommendations shorten the path to the right course.</p></div>
      <div class="card"><h3>Scale practice and development</h3><p>Give more learners a place to rehearse conversations without scheduling facilitators.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-center">
      <div class="eyebrow">A better learner experience</div>
      <h2>Help Every Learner Find the Right Next Step</h2>
      <p>BizAI works inside BizLMS to make learning more relevant from the first login. Easy onboarding captures each learner's role, preferences, interests, and development goals. From there, intelligent recommendations and AI-powered search make it easier to discover useful content without sorting through the entire library.</p>
    </div>
    <div class="card-grid four" style="margin-top:36px">
      <div class="card"><h3>Easy Learner Onboarding</h3><p>A simple onboarding experience captures the information needed to personalize learning without creating extra administrative work.</p></div>
      <div class="card"><h3>Personalized Homepage</h3><p>Surface relevant courses, assigned training, interests, and development opportunities in one focused learner experience.</p></div>
      <div class="card"><h3>AI-Powered Search</h3><p>Help learners find relevant courses and resources using natural, intent-based searches rather than relying only on exact keywords.</p></div>
      <div class="card"><h3>Recommendations Engine</h3><p>Update recommendations as learners engage with the platform, complete content, and refine their interests and goals.</p></div>
    </div>
    <p style="text-align:center;margin-top:24px;color:var(--muted);font-size:14px">These learner experience capabilities are part of BizLMS. They are separate from BizSkills role-based skills development.</p>
  </div>
</section>

<section class="section canvas">
  <div class="wrap">
    <div class="sec-center">
      <div class="eyebrow">Practical AI throughout learning</div>
      <h2>Create, Develop, and Practice in One Connected Experience</h2>
    </div>
    <div class="card-grid" style="margin-top:36px">
      <div class="card">
        <span class="tag">01 · Create relevant training with BizCreate</span>
        <h3>Turn Internal Knowledge Into Training Faster</h3>
        <p>Use AI-assisted course creation to transform scripts, webpages, PowerPoints, policies, processes, and internal expertise into professional video lessons. Refine each scene, customize narration and visuals, generate captions, and publish directly through BizLMS.</p>
        <ul class="check-list"><li>AI-assisted lesson generation</li><li>Voice narration and visuals</li><li>Publishing through BizLMS</li><li>Scene organization and editing</li><li>Automated captions</li></ul>
        <p style="margin-top:14px;font-size:14px;color:var(--muted)">Built into BizLMS and included with BizEssentials and higher tiers.</p>
      </div>
      <div class="card">
        <span class="tag">02 · Turn learning into performance with BizReady</span>
        <h3>Practice Important Conversations Before They Count</h3>
        <p>BizReady gives learners a safe place to apply what they learned through realistic AI-powered conversations. Learners receive immediate, personalized feedback and can repeat scenarios until they build confidence.</p>
        <ul class="check-list"><li>Coaching and feedback</li><li>Conflict resolution</li><li>Sales conversations</li><li>HR-related issues</li><li>Performance conversations</li><li>Customer service</li><li>Leadership communication</li><li>Compliance and safety conversations</li></ul>
        <p style="margin-top:14px;font-size:14px;color:var(--muted)">Connected to BizLibrary learning content.</p>
        <a class="card-link" href="bizready.html">Explore BizReady →</a>
      </div>
      <div class="card">
        <span class="tag">03 · Build role-based skills with BizSkills</span>
        <h3>Connect Learning to the Skills of Each Role</h3>
        <p>Go beyond general recommendations with structured skills development. BizSkills connects job roles, required skills, proficiency ratings, development priorities, and mapped learning content so organizations can build clearer development and career pathways.</p>
        <ul class="check-list"><li>Job-role and skills mapping</li><li>Learner and manager skill ratings</li><li>Skill interests and role matching</li><li>Dynamic skill recommendations</li><li>Personalized development plans</li><li>Skills and organizational insights</li></ul>
        <p style="margin-top:14px;font-size:14px;color:var(--muted)">Available as an add-on and designed to connect with BizLMS.</p>
        <a class="card-link" href="bizskills.html">Explore BizSkills →</a>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-center">
      <div class="eyebrow">AI woven into BizLMS</div>
      <h2>One Connected Learning Experience</h2>
      <p>BizAI is not another standalone system for administrators or learners to manage. Its capabilities work throughout BizLMS and the BizLibrary experience—making training easier to create, learning easier to discover, and development more personalized.</p>
    </div>
    <div class="steps-grid steps-5" style="margin-top:36px">
      <div class="step"><div class="n">1</div><h3>Onboard</h3><p>Capture learner roles, interests, preferences, and development goals through a simple onboarding experience.</p></div>
      <div class="step"><div class="n">2</div><h3>Discover</h3><p>Surface relevant recommendations and help learners find content faster with AI-powered search.</p></div>
      <div class="step"><div class="n">3</div><h3>Learn</h3><p>Deliver assigned, recommended, and self-directed learning in a modern BizLMS experience.</p></div>
      <div class="step"><div class="n">4</div><h3>Practice</h3><p>Use BizReady to apply learning through realistic AI-powered conversations and coaching.</p></div>
      <div class="step"><div class="n">5</div><h3>Improve</h3><p>Continue refining recommendations, building skills, and developing confidence over time.</p></div>
    </div>
  </div>
</section>

{closing_cta("../", heading="See How BizAI Fits Your Organization", sub="BizAI brings practical artificial intelligence into the flow of learning—helping your organization build AI fluency, create relevant training, personalize each learner's experience, and turn knowledge into workplace performance.")}
'''
    pages["products/bizai.html"] = render_page(
        title="BizAI — Practical AI for Learning Paths & Coaching | BizLibrary",
        description="Practical, governed AI across BizLibrary: smart learning path assembly, contextual recommendations, and playbook-grounded BizReady roleplay.",
        prefix="../",
        active="platform",
        body_html=bizai_body,
    )

    # 11. DEVELOPERS / API PORTAL (developers/index.html) — VERIFIED LIVE SPECS + INTERACTIVE EXPLORER
    dev_body = '''
<section class="dev-hero">
  <div class="wrap-wide">
    <div>
      <div class="eyebrow">BizLibrary Developers</div>
      <h1>Build BizLibrary directly into your learning stack.</h1>
      <p class="sub">Integrate 13,000+ courses into any LMS via Content API v1.1 and automate Users, Groups, and Training History with SCIM API v1.2.</p>
      <div class="cta-row left">
        <a class="btn lg" href="../demo.html">Request API Access</a>
        <a class="quiet" href="#api-pillars">Explore API Specs <span class="arrow">→</span></a>
      </div>
      <div class="hchips">
        <span>Content API v1.1</span>
        <span>SCIM API v1.2</span>
        <span>x-api-key</span>
        <span>JSON:API</span>
      </div>
    </div>

    <div class="explorer" data-api-explorer>
      <div class="ex-top">
        <div class="eps" role="tablist" aria-label="API endpoints">
          <button type="button" class="ep-btn on" data-ep="courses"><b class="g">GET</b>/{billing_id}/courses</button>
          <button type="button" class="ep-btn" data-ep="launch"><b class="p">POST</b>/{billing_id}/courses/{code}/launch</button>
          <button type="button" class="ep-btn" data-ep="scim"><b class="p">POST</b>/{billing_id}/scim/v2/Users/.search</button>
        </div>
      </div>
      <div class="ex-body">
        <div class="pane">
          <div class="pane-head">
            <span data-api-req-title>REQUEST · CONTENT API v1.1</span>
            <div class="pane-controls">
              <div class="langs" role="tablist" aria-label="Code language">
                <button type="button" class="lang-btn on" data-lang="curl">cURL</button>
                <button type="button" class="lang-btn" data-lang="csharp">C#</button>
                <button type="button" class="lang-btn" data-lang="node">Node.js</button>
              </div>
              <button type="button" class="copy-btn" data-api-copy>Copy</button>
            </div>
          </div>
          <pre data-api-req-code></pre>
        </div>
        <div class="pane">
          <div class="pane-head">
            <span data-api-res-title>RESPONSE · JSON:API</span>
            <span class="ok">200 OK</span>
          </div>
          <pre data-api-res-code></pre>
        </div>
      </div>
      <div class="ex-foot">
        <span><b>Content API:</b> https://content-api.bizlibrary.com/latest</span>
        <span><b>SCIM 2.0:</b> https://scim-api.bizlibrary.com/prod</span>
      </div>
    </div>
  </div>
</section>

<section class="section" id="api-pillars">
  <div class="wrap">
    <div class="ch-head">
      <div>
        <div class="eyebrow">Two core APIs · Available now</div>
        <h2>Everything you need to connect learning and identity.</h2>
      </div>
      <div>
        <p>Two focused production APIs cover the jobs enterprise engineering teams ask for most: syncing BizLibrary content into your LMS, and keeping users, groups, and training history in sync.</p>
      </div>
    </div>

    <div class="pgrid">
      <div class="pillar">
        <div class="pillar-top">
          <h3>Content API v1.1</h3>
          <span class="badge">Available now</span>
        </div>
        <div class="base-url">Base URL · <b>https://content-api.bizlibrary.com/latest</b></div>
        <div class="base-url">Auth · <b>x-api-key</b> header · Format · <b>JSON:API</b></div>
        <p>Search and filter your licensed catalog, fetch course metadata and poster artwork, generate secure launch sessions, and track learner registrations.</p>
        <ul class="eplist">
          <li><span class="m">GET</span><div><span class="p">/{billing_id}/courses</span><span class="d">Search, filter, facet, and paginate licensed courses</span></div></li>
          <li><span class="m">POST</span><div><span class="p">/{billing_id}/courses/{code}/launch</span><span class="d">Create a secure course launch session for a learner</span></div></li>
          <li><span class="m">GET</span><div><span class="p">/{billing_id}/courses/{code}/launch_link/{standard}</span><span class="d">Retrieve SCORM / xAPI launch links and poster assets</span></div></li>
          <li><span class="m">GET · POST</span><div><span class="p">/{billing_id}/registrations &amp; /export</span><span class="d">Inspect registrations and export catalog packages</span></div></li>
        </ul>
        <div style="margin-top:22px">
          <a class="quiet" href="https://content-api.bizlibrary.com/latest/document/index.html" target="_blank" rel="noopener">Open Content API Swagger docs <span class="arrow">→</span></a>
        </div>
      </div>

      <div class="pillar">
        <div class="pillar-top">
          <h3>SCIM API v1.2</h3>
          <span class="badge">Available now</span>
        </div>
        <div class="base-url">Base URL · <b>https://scim-api.bizlibrary.com/prod</b></div>
        <div class="base-url">Auth · <b>x-api-key</b> header, or <b>Authorization</b> on <b>/oauth/</b> routes</div>
        <p>Manage Users and Groups from your identity provider, and query learner Training History—including in-progress and completed course statuses.</p>
        <ul class="eplist">
          <li><span class="m">GET · POST</span><div><span class="p">/{billing_id}/scim/v2/{resource_type}</span><span class="d">List or create Users and Groups</span></div></li>
          <li><span class="m">POST</span><div><span class="p">/{billing_id}/scim/v2/{resource_type}/.search</span><span class="d">Query Users, Groups, and Training History</span></div></li>
          <li><span class="m">GET · PUT · PATCH</span><div><span class="p">/{billing_id}/scim/v2/{resource_type}/{id}</span><span class="d">Read or update user and group records</span></div></li>
          <li><span class="m">GET</span><div><span class="p">/{billing_id}/scim/v2/ServiceProviderConfig</span><span class="d">Plus ResourceTypes and Schemas discovery</span></div></li>
        </ul>
        <div class="idp-row">
          <span class="lbl">Resources</span>
          <span class="b">Users</span>
          <span class="b">Groups</span>
          <span class="b">Training History</span>
        </div>
        <div style="margin-top:22px">
          <a class="quiet" href="https://scim-api.bizlibrary.com/prod/about/index.html?urls.primaryName=scim-api-dev" target="_blank" rel="noopener">Open SCIM API Swagger docs <span class="arrow">→</span></a>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section canvas" id="ecosystem">
  <div class="wrap">
    <div class="ch-head" style="margin-bottom:24px">
      <div>
        <div class="eyebrow">Expanding API ecosystem</div>
        <h2>A platform built to grow.</h2>
      </div>
      <div>
        <p>The same authentication, security, and developer experience will extend to the next set of BizLibrary APIs.</p>
      </div>
    </div>
    <div class="eco-grid">
      <div class="eco-card">
        <div class="top"><h3>BizReady API</h3><span class="badge soon">Coming soon</span></div>
        <p>Trigger AI roleplay scenarios from your own workflows and retrieve objective readiness scores for learners and teams.</p>
        <a class="notify" href="../contact.html#contact-form">Join the early-access list →</a>
      </div>
      <div class="eco-card">
        <div class="top"><h3>Analytics &amp; Reporting APIs</h3><span class="badge soon">Coming soon</span></div>
        <p>Pull completions, progress, and skills data into your BI tools, and keep learning data flowing into the systems your leaders already use.</p>
        <a class="notify" href="../contact.html#contact-form">Join the early-access list →</a>
      </div>
    </div>
  </div>
</section>

<section class="dev-bar">
  <div class="wrap">
    <div class="lbl">Built for developers</div>
    <div class="items">
      <span>REST · JSON</span>
      <span>API Key (x-api-key) &amp; OAuth 2.0</span>
      <span>SCIM 2.0 Standard (RFC 7644)</span>
      <span>OpenAPI / Swagger Docs</span>
    </div>
  </div>
</section>

<section class="close-cta">
  <div class="wrap">
    <h2>Start building in minutes.</h2>
    <p>Request your Billing ID and API Key, then explore every endpoint in the interactive Swagger docs.</p>
    <div class="cta-row">
      <a class="btn lg" href="../demo.html">Request API Access</a>
      <a class="btn lg ghost" href="../contact.html#contact-form">Talk to Solutions Engineering</a>
    </div>
  </div>
</section>
'''
    pages["developers/index.html"] = render_page(
        title="BizLibrary Developers — Content API v1.1 & SCIM API v1.2",
        description="Build BizLibrary into your learning and identity stack with Content API v1.1, SCIM API v1.2, and upcoming BizReady & Reporting APIs.",
        prefix="../",
        active="developers",
        body_html=dev_body,
    )

    return pages
