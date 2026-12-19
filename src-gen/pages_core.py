"""Core & Conversion pages (5): index, demo, pricing, why-bizlibrary, contact."""
from layout import render_page, proof_rail, closing_cta, logo_bar, g2_badges


def build_core_pages():
    pages = {}

    # 1. HOMEPAGE (index.html)
    home_body = f'''
<section class="hero">
  <div class="wrap">
    <div class="eyebrow">Learning Management System</div>
    <h1>One Platform to Reduce Risk, Ramp Faster, and Build Leaders</h1>
    <p class="sub">Stop stitching together vendors. BizLibrary gives you compliance, onboarding, and development in one place so you can focus on people, not tools.</p>
    <div class="cta-row">
      <a class="btn lg" href="demo.html">Book a Personalized Demo</a>
      <a class="quiet" href="products/bizready.html">See BizReady in action <span class="arrow">→</span></a>
    </div>
    <div class="trust-strip">
      <b>G2 Leader, Enterprise · Fall 2026</b>
      <span class="dot"></span>
      <span>Dedicated Client Experience Manager for every client</span>
    </div>

    <div class="stage-outer">
      <div class="stage-window">
        <div class="stage-chrome">
          <div class="chrome-lights"><i></i><i></i><i></i></div>
          <div class="chrome-url">app.bizlibrary.com/team-readiness</div>
          <div style="width:44px"></div>
        </div>
        <div class="app-shell">
          <aside class="app-side">
            <div class="sl"><img src="assets/bzl-wordmark.svg" alt="BizLibrary"></div>
            <div class="sitem on"><svg viewBox="0 0 24 24"><rect x="3" y="3" width="7" height="9" rx="1.5"/><rect x="14" y="3" width="7" height="5" rx="1.5"/><rect x="14" y="12" width="7" height="9" rx="1.5"/><rect x="3" y="16" width="7" height="5" rx="1.5"/></svg>Team Readiness</div>
            <div class="sitem"><svg viewBox="0 0 24 24"><path d="M4 5a2 2 0 0 1 2-2h13v18H6a2 2 0 0 1-2-2z"/><path d="M8 7h7"/></svg>Learning Paths</div>
            <div class="sitem"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="14" rx="2"/><path d="M10 9l5 2.5-5 2.5z"/></svg>Content Library</div>
            <div class="sitem"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/></svg>BizReady</div>
            <div class="grp">MANAGE</div>
            <div class="sitem"><svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 4.5a3.2 3.2 0 0 1 0 7"/></svg>People</div>
            <div class="sitem"><svg viewBox="0 0 24 24"><path d="M12 3l8 3v6c0 4.5-3.2 7.8-8 9-4.8-1.2-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg>Compliance</div>
            <div class="sitem"><svg viewBox="0 0 24 24"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>Reports</div>
            <div class="me"><div class="av">SM</div><div>Sarah M.<br><span style="color:var(--muted);font-size:11px;font-weight:500">HR Director</span></div></div>
          </aside>
          <div class="app-main">
            <div class="mtop">
              <div>
                <h3>Team Readiness</h3>
                <div class="d">All teams · Q4 2026 · 248 learners</div>
              </div>
              <div class="seg"><span class="on">Overview</span><span>By role</span><span>By location</span></div>
            </div>
            <div class="app-grid">
              <div>
                <div class="kpis">
                  <div class="kpi"><div class="l">Required training complete</div><div class="v">96%</div><div class="t">↑ 4 pts vs last quarter</div></div>
                  <div class="kpi"><div class="l">Active learning paths</div><div class="v">38</div><div class="t">12 roles covered</div></div>
                  <div class="kpi"><div class="l">Overdue assignments</div><div class="v">7</div><div class="t">↓ from 21</div></div>
                </div>
                <div class="app-panel">
                  <div class="ph"><b>Active learning paths</b><a href="products/bizlms.html"><span>View platform →</span></a></div>
                  <div class="prow"><div><div class="n">New Manager Foundations</div><div class="s">Leadership · 42 learners</div></div><div class="bar"><i style="width:88%"></i></div><div class="pct">88%</div><div class="st">On track</div></div>
                  <div class="prow"><div><div class="n">Annual Workplace Compliance</div><div class="s">Compliance · 248 learners</div></div><div class="bar"><i style="width:97%"></i></div><div class="pct">97%</div><div class="st">On track</div></div>
                  <div class="prow"><div><div class="n">Enterprise Discovery &amp; Value</div><div class="s">Sales · 36 learners</div></div><div class="bar"><i style="width:84%"></i></div><div class="pct">84%</div><div class="st">On track</div></div>
                  <div class="prow"><div><div class="n">Day-1 Onboarding Track</div><div class="s">All hires · 19 learners</div></div><div class="bar"><i style="width:92%"></i></div><div class="pct">92%</div><div class="st">On track</div></div>
                </div>
              </div>
              <div>
                <div class="score-card">
                  <div class="l">BizReady · Readiness Score</div>
                  <div class="ring">
                    <svg width="84" height="84" viewBox="0 0 96 96" aria-hidden="true"><circle cx="48" cy="48" r="40" stroke="rgba(218,228,231,.18)" stroke-width="8" fill="none"/><circle cx="48" cy="48" r="40" stroke="#00AB3F" stroke-width="8" fill="none" stroke-linecap="round" stroke-dasharray="211 251" transform="rotate(-90 48 48)"/><text x="48" y="55" text-anchor="middle" fill="#fff" font-family="Catamaran" font-weight="800" font-size="26">84</text></svg>
                    <div class="cap">Performance Coaching<br><b>Ready</b> · 3 of 4 scenarios passed</div>
                  </div>
                  <div class="sk">
                    <div class="skr"><span>Empathy &amp; clarity</span><span style="color:#fff">94%</span><div class="bar"><i style="width:94%"></i></div></div>
                    <div class="skr"><span>Policy alignment</span><span style="color:#fff">91%</span><div class="bar"><i style="width:91%"></i></div></div>
                    <div class="skr"><span>Next-step clarity</span><span style="color:#fff">78%</span><div class="bar"><i style="width:78%"></i></div></div>
                  </div>
                </div>
                <div class="chart-card">
                  <div class="ph2"><b>Skill gap by role</b><span>Target 85%</span></div>
                  <svg width="100%" height="110" viewBox="0 0 262 124" style="margin-top:6px" aria-hidden="true">
                    <line x1="0" y1="100" x2="262" y2="100" stroke="#DAE4E7"/>
                    <line x1="0" y1="28" x2="262" y2="28" stroke="#00AB3F" stroke-dasharray="3 4" opacity=".7"/>
                    <rect x="14" y="34" width="30" height="66" rx="4" fill="#1C4A53"/>
                    <rect x="66" y="46" width="30" height="54" rx="4" fill="#1C4A53"/>
                    <rect x="118" y="24" width="30" height="76" rx="4" fill="#00AB3F"/>
                    <rect x="170" y="54" width="30" height="46" rx="4" fill="#1C4A53"/>
                    <rect x="222" y="38" width="30" height="62" rx="4" fill="#1C4A53"/>
                    <g font-family="Open Sans" font-size="10" fill="#5C708A" text-anchor="middle"><text x="29" y="117">Mgr</text><text x="81" y="117">Sales</text><text x="133" y="117">HR</text><text x="185" y="117">Ops</text><text x="237" y="117">Lead</text></g>
                  </svg>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

{proof_rail(
    [("$800K", "Risk Mitigated · Manufacturing · 100-249 employees"), ("33%", "Productivity Improvement · Healthcare · 500-999 employees"), ("70%", "Internal Promotions · Financial Services · 250-499 employees")],
    "As a one-person HR department, I needed something that could run without me babysitting it. BizLibrary lets me set up training, assign it, and move on to the 47 other things on my plate. It's been a game-changer.",
    "Hannah M. · HR Manager (Team of One)"
)}

{logo_bar("", "Trusted by small HR teams doing big things")}

<section class="section">
  <div class="wrap">
    <div class="ch-head">
      <div>
        <div class="eyebrow">01 · Curated Content Library</div>
        <h2>Training employees actually complete.</h2>
      </div>
      <div>
        <p>Fresh, relevant training paired with practice exercises and feedback tools that reinforce learning and show up on the job. It's not just content, it's a complete learning experience.</p>
        <a class="link" href="products/content-libraries.html">Browse Our Content →</a>
      </div>
    </div>

    <div class="lib-box" data-filter-group>
      <div class="lib-top">
        <div class="pill-tabs">
          <button type="button" class="pill-tab on" data-filter-tab="all">All</button>
          <button type="button" class="pill-tab" data-filter-tab="leadership">Leadership</button>
          <button type="button" class="pill-tab" data-filter-tab="compliance">Compliance</button>
          <button type="button" class="pill-tab" data-filter-tab="hr">HR</button>
          <button type="button" class="pill-tab" data-filter-tab="sales">Sales</button>
        </div>
        <div class="lib-search">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#8AA0AA" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
          <input type="search" placeholder="Filter featured courses..." aria-label="Filter featured courses" data-filter-search>
        </div>
      </div>
      <div class="lessons-grid">
        <div class="lesson-card" data-filter-item data-category="leadership">
          <div class="lesson-thumb" style="background:var(--mint)"><span class="cat" style="color:var(--green)">Leadership</span><div class="tt" style="color:var(--teal)">Coaching for<br>Performance</div><div class="play" style="background:var(--teal)"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#fff"/></svg></div></div>
          <div class="lesson-meta"><div class="series">New Manager Series · Lesson 2 of 6</div><div class="row"><span class="fmt">Micro-video</span><span class="pill">5 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="compliance">
          <div class="lesson-thumb" style="background:var(--teal)"><span class="cat" style="color:#7FE0A3">Compliance</span><div class="tt" style="color:#fff">Preventing<br>Workplace Harassment</div><div class="play" style="background:#fff"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#1C4A53"/></svg></div></div>
          <div class="lesson-meta"><div class="series">Annual Compliance · Required</div><div class="row"><span class="fmt">Micro-video + quiz</span><span class="pill">7 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="hr">
          <div class="lesson-thumb" style="background:var(--mint2)"><span class="cat" style="color:var(--teal)">HR</span><div class="tt" style="color:var(--teal)">Difficult<br>Conversations</div><div class="play" style="background:var(--teal)"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#fff"/></svg></div></div>
          <div class="lesson-meta"><div class="series">People Leadership · Lesson 4</div><div class="row"><span class="fmt">Micro-video</span><span class="pill">6 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="sales">
          <div class="lesson-thumb" style="background:var(--midnight)"><span class="cat" style="color:#7FE0A3">Sales</span><div class="tt" style="color:#fff">Handling Price<br>Objections</div><div class="play" style="background:var(--sig)"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#0B2A1A"/></svg></div></div>
          <div class="lesson-meta"><div class="series">Sales Enablement · Lesson 3</div><div class="row"><span class="fmt">Micro-video + practice</span><span class="pill">5 min</span></div></div>
        </div>
      </div>
      <div class="lib-foot">
        <span data-filter-count>Showing 4 of 4 featured items</span>
        <span>Available in SCORM 1.2 · AICC · xAPI · Content API v1.1</span>
      </div>
    </div>
  </div>
</section>

<section class="section dark">
  <div class="wrap">
    <div class="split">
      <div>
        <div class="eyebrow on-dark">AI-Powered Solutions</div>
        <h2>AI that gives you time back every day</h2>
        <p>Smart content recommendations, custom content creation, practice roleplays, and multi-language support, all powered by AI so your team gets the right training without the manual work.</p>
        <div class="cta-row left">
          <a class="btn lg" href="products/bizready.html#roleplay-studio">Try the 60-Second Roleplay</a>
          <a class="quiet white" href="products/bizai.html">See Our Full Solution <span class="arrow">→</span></a>
        </div>
      </div>
      <div class="code-card" style="background:#122A34">
        <div class="h"><span style="color:#fff;font-weight:600">BizReady · Performance Coaching</span><span class="ok">Readiness 86/100</span></div>
        <div style="padding:20px;display:flex;flex-direction:column;gap:12px">
          <div class="bub ai" style="max-width:100%"><span class="who">Maya Chen · AI Persona</span>Honestly, I felt blindsided in the team meeting. Nobody told me the account was moving.</div>
          <div class="bub me" style="max-width:100%"><span class="who">You · Learner</span>I hear you, Maya. I should have told you directly before the meeting—can we walk through what happened?</div>
          <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:10px;padding-top:8px;border-top:1px solid var(--line-dark);font-family:var(--mono);font-size:11.5px;color:#DAE4E7">
            <div><span style="color:#7FE0A3;display:block;font-weight:700">94%</span>Empathy</div>
            <div><span style="color:#7FE0A3;display:block;font-weight:700">88%</span>Ownership</div>
            <div><span style="color:#7FE0A3;display:block;font-weight:700">Passed</span>Policy Check</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split">
      <div>
        <div class="eyebrow">03 · Open Enterprise APIs</div>
        <h2>Built to fit your learning and identity stack.</h2>
        <p>Sync licensed courses into any LMS via Content API v1.1 and automate Users, Groups, and Training History with SCIM API v1.2—no manual exports.</p>
        <div class="mini-apis">
          <div class="mini-api"><b>Content API v1.1</b><span>Catalog search, metadata sync, and secure SCORM/xAPI launch tokens.</span></div>
          <div class="mini-api"><b>SCIM API v1.2</b><span>Automated Users, Groups, and learner Training History queries.</span></div>
        </div>
        <a class="link" href="developers/index.html">Explore the Developers portal →</a>
      </div>
      <div class="code-card">
        <div class="h"><span class="get">GET</span><span class="m">/{{billing_id}}/courses?size=2</span><span class="ok">200 OK</span></div>
        <pre><span class="c">{{</span>
  <span class="k">"data"</span>: [
    <span class="c">{{</span>
      <span class="k">"type"</span>: <span class="s">"courses"</span>,
      <span class="k">"id"</span>: <span class="s">"SVL_100000"</span>,
      <span class="k">"attributes"</span>: <span class="c">{{</span>
        <span class="k">"code"</span>: <span class="s">"SVL_100000"</span>,
        <span class="k">"title"</span>: <span class="s">"Coaching for Performance"</span>,
        <span class="k">"content_type"</span>: <span class="s">"Video Lesson"</span>,
        <span class="k">"duration"</span>: <span class="n">5</span>
      <span class="c">}}</span>
    <span class="c">}}</span>
  ]
<span class="c">}}</span></pre>
      </div>
    </div>
  </div>
</section>

<section class="section trust-band">
  <div class="wrap trust-split">
    <div>
      <div class="eyebrow">Why BizLibrary</div>
      <h2>The partner that makes you look like a superstar</h2>
      <p>Most platforms hand you tools and walk away. We give you a system, a strategy, and a dedicated team so training actually works and your exec team takes notice.</p>
      <a class="link" href="why-bizlibrary.html">Why BizLibrary →</a>
    </div>
    {g2_badges("")}
  </div>
</section>

<section class="section canvas">
  <div class="wrap">
    <div class="sec-center">
      <div class="eyebrow">BizLibrary</div>
      <h2>...powering mission-critical people development</h2>
    </div>
    <div class="card-grid">
      <div class="card">
        <span class="tag">Use Case</span>
        <h3>Compliance &amp; Risk Mitigation</h3>
        <p>Run compliance programs that don't just check boxes – they change behavior.</p>
        <a class="card-link" href="solutions/compliance.html">Explore Compliance →</a>
      </div>
      <div class="card">
        <span class="tag">Use Case</span>
        <h3>Leadership Development</h3>
        <p>Create leaders that turn team eye-rolls into "I'm in."</p>
        <a class="card-link" href="solutions/leadership.html">Explore Leadership →</a>
      </div>
      <div class="card">
        <span class="tag">Use Case</span>
        <h3>Upskilling &amp; Reskilling</h3>
        <p>Upskill &amp; reskill learners at the speed of light without the admin acrobatics.</p>
        <a class="card-link" href="solutions/upskilling.html">Explore Upskilling →</a>
      </div>
    </div>
  </div>
</section>

{closing_cta("", heading="Small team. Big impact. Let's make it happen.", sub="Join thousands of growing companies that trust BizLibrary to power their people. Launch in days — not months — with a team that has your back.")}
'''
    pages["index.html"] = render_page(
        title="BizLibrary — Modern Workplace Learning, AI Roleplay & Enterprise APIs",
        description="One platform to reduce risk, ramp faster, and build leaders with 13,000+ courses, BizReady AI roleplay, and open Content & SCIM 2.0 APIs.",
        prefix="",
        active="platform",
        body_html=home_body,
    )

    # 2. REQUEST A DEMO (demo.html)
    demo_body = f'''
<section class="section canvas" style="padding-top:64px">
  <div class="wrap">
    <div class="demo-split">
      <div>
        <div class="eyebrow">Book a Demo</div>
        <h1 style="font-size:clamp(34px,4vw,52px);font-weight:800;margin-top:14px">Reduce Risk, Build Skills &amp; Prove Impact. All in One Place.</h1>
        <p style="font-size:17.5px;margin-top:18px;color:var(--ink)">Speak with a learning expert today.</p>

        <div style="margin-top:26px;display:flex;flex-wrap:wrap;gap:10px">
          <span class="badge">G2 Leader, Enterprise · Fall 2026</span>
          <span class="badge">Dedicated Client Experience Manager</span>
        </div>

        {g2_badges("", "Rated by customers on G2", "compact")}

        <h3 style="font-size:22px;margin-top:34px">What to Expect After Filling Out This Form...</h3>
        <ul class="timeline">
          <li><b>01</b><span>We'll schedule a call to learn more about your unique training priorities and how BizLibrary can support your goals - No obligation required</span></li>
          <li><b>02</b><span>A BizLibrary Solution Expert will lead you through a personalized demo of our training solution, from platform to content</span></li>
          <li><b>03</b><span>You'll receive immediate access to a curated playlist to share with your team, including key topics and learning styles</span></li>
          <li><b>04</b><span>BizLibrary will help your team launch in 45 days or less with white-glove implementation and ongoing support</span></li>
        </ul>
      </div>

      <div class="form-card">
        <form data-interactive-form="demo-confirm">
          <h2 style="font-size:28px;margin-bottom:6px">Book a Demo</h2>
          <p id="focus-note" hidden style="display:none;align-items:center;gap:8px;margin:0 0 18px;padding:8px 14px;border-radius:999px;background:#EAF6EE;border:1px solid #CFE8D8;color:#0B6B2C;font-size:13.5px;font-weight:600"><span aria-hidden="true" style="width:8px;height:8px;border-radius:50%;background:#00AB3F;flex:none"></span><span>Focus: <span data-focus-label></span></span></p>
          <p style="font-size:14px;color:var(--muted);margin-bottom:22px">Submit your email and a learning expert will reach out within one business day.</p>
          <div class="form-grid">
            <div class="field"><label for="d-name">Full name</label><input id="d-name" name="name" type="text" placeholder="Jordan Taylor" required></div>
            <div class="field"><label for="d-email">Work email</label><input id="d-email" name="email" type="email" placeholder="jordan@company.com" required></div>
          </div>
          <div class="form-grid">
            <div class="field"><label for="d-company">Company</label><input id="d-company" name="company" type="text" placeholder="Acme Manufacturing" required></div>
            <div class="field">
              <label for="d-size">Team size</label>
              <select id="d-size" name="size">
                <option value="100-249">100 – 249 learners</option>
                <option value="250-999" selected>250 – 999 learners</option>
                <option value="1000-2499">1,000 – 2,499 learners</option>
                <option value="2500+">2,500+ learners</option>
              </select>
            </div>
          </div>
          <div class="field">
            <label for="d-focus">Primary focus</label>
            <select id="d-focus" name="focus">
              <option>Full Platform (BizLMS + Content + BizReady)</option>
              <option>BizReady AI Roleplay Pilot</option>
              <option>Content API v1.1 / SCIM 2.0 Integration</option>
              <option>Compliance &amp; Audit Automation</option>
              <option>Leadership &amp; Manager Coaching</option>
            </select>
          </div>
          <div class="field"><label for="d-notes">Anything specific you want to see? (optional)</label><textarea id="d-notes" name="notes" placeholder="e.g., Syncing courses into our existing LMS, or OSHA training for 4 plants"></textarea></div>
          <button type="submit" class="btn lg" style="width:100%">Request a Demo</button>
        </form>
        <div id="demo-confirm" class="form-success" role="status">
          <h3>Demo request received</h3>
          <p data-confirm-msg></p>
          <div style="margin-top:18px;display:flex;gap:12px;flex-wrap:wrap">
            <a class="btn sm" href="products/bizready.html#roleplay-studio">Try BizReady while you wait</a>
            <a class="btn sm ghost-light" href="developers/index.html">Explore API Docs</a>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

{logo_bar("", "Trusted by 4,000+ organizations worldwide")}

{proof_rail(
    [("$800K", "Risk Mitigated · Compliance training that keeps people safe and your org protected."), ("25%", "More Internal Promotions · Upskilling and leadership development that grows your next generation of leaders."), ("+56", "Point Skill Jump · Monthly, measurable skill growth your leaders can actually see.")],
    "BizLibrary fan since 2018! BizLibrary is constantly growing with the industry! The off-the-shelf content is new every week, and we've never had a problem pulling course records for audit purposes. It's very easy from the learner perspective as well. Plus, having a dedicated client relations manager is very helpful -- we always have a specific person to reach out to if we have any questions or run into any trouble.",
    "Michelle M. · Director of T&amp;D"
)}
'''
    demo_body = demo_body + "<script>\n/* Pre-fill the demo request from ?focus= passed by the homepage buyer-intent chips. No copy changes. */\n(function(){\n  var f = new URLSearchParams(location.search).get('focus');\n  var map = {\n    compliance: {label: 'Compliance & Safety', option: 'Compliance & Audit Automation'},\n    onboarding: {label: 'Employee Onboarding'},\n    leadership: {label: 'Leadership Development', option: 'Leadership & Manager Coaching'},\n    upskilling: {label: 'Upskilling & Reskilling'}\n  };\n  if (!f || !map[f]) return;\n  var sel = document.getElementById('d-focus');\n  if (sel && map[f].option) {\n    Array.prototype.forEach.call(sel.options, function(o){ o.selected = (o.text === map[f].option); });\n  }\n  var note = document.getElementById('focus-note');\n  if (note) {\n    note.querySelector('[data-focus-label]').textContent = map[f].label;\n    note.hidden = false;\n    note.style.display = 'inline-flex';\n  }\n})();\n</script>\n"
    pages["demo.html"] = render_page(
        title="Request a Demo — BizLibrary",
        description="Schedule a 20-minute personalized BizLibrary walkthrough covering BizLMS, BizReady AI roleplay, Content Libraries, and enterprise APIs.",
        prefix="",
        active="",
        body_html=demo_body,
    )

    # 3. PRICING (pricing.html)
    pricing_body = f'''
<section class="hero compact">
  <div class="wrap">
    <div class="eyebrow">Transparent Enterprise Packaging</div>
    <h1>Simple tiers, tailored to your learner count.</h1>
    <p class="sub">Every plan includes unlimited access to curated micro-learning, hands-on onboarding, and a clear path to add BizReady AI roleplay or open APIs as you grow.</p>
  </div>
</section>

<section class="section" style="padding-top:20px">
  <div class="wrap">
    <div class="estimator">
      <div>
        <div class="eyebrow">Team-Size Estimator</div>
        <div class="est-val" data-est-seats style="margin-top:8px">500 learners</div>
        <input type="range" min="50" max="2500" step="50" value="500" aria-label="Estimated learner count" data-est-range>
        <div style="display:flex;justify-content:space-between;font-size:12px;color:var(--muted);margin-top:6px">
          <span>50</span><span>500</span><span>1,000</span><span>2,500+</span>
        </div>
      </div>
      <div class="est-rec">
        <div class="lbl">Suggested Package</div>
        <h4 data-est-tier>Recommended: Pro with BizReady</h4>
        <p data-est-desc>Adds BizReady AI roleplay practice, BizSkills role mapping, and quarterly readiness reviews.</p>
        <div style="margin-top:16px"><a class="btn sm" href="demo.html">Get a tailored seat quote</a></div>
      </div>
    </div>

    <div class="card-grid">
      <div class="card">
        <span class="tag">Core Learning</span>
        <h3>Essentials</h3>
        <p>Everything growing organizations need to automate compliance and launch modern micro-learning fast.</p>
        <ul class="check-list">
          <li>13,000+ curated micro-learning courses</li>
          <li>BizLMS with automated assignments &amp; reminders</li>
          <li>30-second compliance &amp; audit reporting</li>
          <li>Guided implementation &amp; live client support</li>
        </ul>
        <div style="margin-top:28px"><a class="btn ghost-light" style="width:100%" href="demo.html">Request Essentials Quote</a></div>
      </div>

      <div class="card featured">
        <span class="tag">Most Popular</span>
        <h3>Pro + BizReady</h3>
        <p>Combine curated learning with AI roleplay practice and role-based skills mapping so teams prove readiness.</p>
        <ul class="check-list">
          <li>Everything in Essentials</li>
          <li>BizReady AI roleplay grounded in your playbooks</li>
          <li>BizSkills (1,500+ skills across 500+ roles)</li>
          <li>BizAI learning path recommendations</li>
          <li>Dedicated Client Experience Manager</li>
        </ul>
        <div style="margin-top:28px"><a class="btn" style="width:100%" href="demo.html">Request Pro Quote</a></div>
      </div>

      <div class="card">
        <span class="tag">Multi-System Scale</span>
        <h3>Enterprise</h3>
        <p>Built for complex organizations integrating BizLibrary into existing LMS, HRIS, and identity infrastructure.</p>
        <ul class="check-list">
          <li>Everything in Pro + BizReady</li>
          <li>Content API v1.1 (catalog sync &amp; secure launch)</li>
          <li>SCIM API v1.2 (Users, Groups &amp; Training History)</li>
          <li>Multi-audience branding &amp; governance</li>
          <li>Solutions Engineering &amp; executive QBRs</li>
        </ul>
        <div style="margin-top:28px"><a class="btn ghost-light" style="width:100%" href="demo.html">Talk to Enterprise Sales</a></div>
      </div>
    </div>
  </div>
</section>

{closing_cta("", heading="Get a clean quote with zero surprises.", sub="Share your seat count and goals—we'll send a clear licensing breakdown after a brief walkthrough.")}
'''
    pages["pricing.html"] = render_page(
        title="Pricing & Enterprise Plans — BizLibrary",
        description="Compare BizLibrary Essentials, Pro with BizReady AI roleplay, and Enterprise plans with Content API v1.1 and SCIM 2.0.",
        prefix="",
        active="pricing",
        body_html=pricing_body,
    )

    # 4. WHY BIZLIBRARY (why-bizlibrary.html)
    why_body = f'''
<section class="hero compact">
  <div class="wrap">
    <div class="eyebrow">Why BizLibrary</div>
    <h1>Employee training software that helps small teams do big things.</h1>
    <p class="sub">Stay compliant and build skills without adding another full-time job to your plate. BizLibrary combines an easy-to-use platform, built-in content, and real support so you can launch training faster and prove that it's working.</p>
    <div class="cta-row">
      <a class="btn lg" href="demo.html">Book a Demo</a>
      <a class="quiet" href="customers/index.html">Success stories <span class="arrow">→</span></a>
    </div>
    <div class="trust-strip">
      <b>Trusted by 4,000+ organizations across manufacturing, healthcare, food service, and more.</b>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-center">
      <div class="eyebrow">Built for lean teams</div>
      <h2>For the HR team of one holding a clipboard in each hand</h2>
      <p>You're managing onboarding, keeping up with OSHA requirements, fielding manager complaints, and somehow also supposed to build a learning culture. We see you. BizLibrary is built for exactly this – a platform and a content library that does the heavy lifting so you don't have to.</p>
    </div>
    <div class="card-grid" style="margin-top:36px">
      <div class="card"><h3>Employee training that's ready on day one</h3><p>Skip the months of content-building and sending RFPs. Our library of thousands of short-form courses covers compliance, safety, leadership, and soft skills – ready to assign the moment you log in.</p></div>
      <div class="card"><h3>Reporting you can hand to your boss</h3><p>Track completion rates, engagement, and progress without living in spreadsheets. When audit season hits, your records are already in order.</p></div>
      <div class="card"><h3>Automation that runs the admin for you</h3><p>Set up recurring assignments, automatic reminders, and enrollment rules once – and let the platform handle the follow-through. Your to-do list just got shorter.</p></div>
      <div class="card"><h3>Flexible enough for your whole workforce</h3><p>Whether your people are at a desk, on a plant floor, or behind a counter, training needs to meet them where they are. Our platform supports desktop and mobile delivery so no one gets left out.</p></div>
      <div class="card"><h3>Prove the ROI without playing detective</h3><p>Need to justify the training budget? With built-in analytics and outcome tracking, you'll have the data to show what's working – and what's moving the needle on retention, safety, and performance.</p></div>
      <div class="card"><h3>A partner, not just a platform</h3><p>You get more than software. BizLibrary customers have access to dedicated support, strategic guidance, and a team that actually wants your training program to succeed.</p></div>
    </div>
  </div>
</section>

<section class="section canvas">
  <div class="wrap">
    <div class="sec-center">
      <h2>What's the best employee training platform for busy HR teams?</h2>
      <p>The best employee training platform for busy HR teams brings the essentials together: built-in content, easy assignments, automated reminders, and clear reporting.</p>
    </div>
    <div class="card-grid" style="margin-top:36px">
      <div class="card"><span class="tag">Content Library</span><h3>Built-in content that takes the blank page off your desk</h3><p>One of the biggest barriers to employee training isn't willpower – it's the sheer amount of work it takes to build and maintain a content library. BizLibrary has a continuously updated library of short-form video courses covering compliance, safety, leadership, communication, and professional skills – so you can launch training faster without building everything yourself.</p><a class="card-link" href="products/content-libraries.html">Explore the content library →</a></div>
      <div class="card"><span class="tag">LMS Platform</span><h3>Assign, track, and report without rebuilding your process every week</h3><p>Our staff training software is designed for people who didn't join the field to be Head Software Operator. Set up learning paths, assign courses to individuals or whole departments, and track who's completed what – all from a dashboard that doesn't require a manual to understand.</p><a class="card-link" href="products/bizlms.html">See the platform features →</a></div>
      <div class="card"><span class="tag">Learning Paths</span><h3>Give employees a clear path forward – and a reason to stay.</h3><p>Turnover is expensive. And one of the most consistent reasons employees leave? They don't see a future at their company. BizLibrary lets you build structured learning paths tied to roles, career tracks, and skill development – so employees know exactly what growth looks like at your organization.</p></div>
      <div class="card"><span class="tag">Custom Content</span><h3>Your training. Your policies. All in one place.</h3><p>Off-the-shelf content covers a lot of ground, but some training has to come from you – your SOPs, your culture, your way of doing things. BizLibrary lets you build and upload your own videos, documents, and SCORM content right alongside our library courses.</p></div>
      <div class="card"><span class="tag">BizReady AI Practice</span><h3>Practice that builds real-world skills - directly in your workforce training software</h3><p>BizReady's AI Roleplay helps employees build real skills through guided, realistic practice sessions. Learners can rehearse difficult conversations, strengthen coaching and leadership skills, and apply policies in scenarios that feel relevant to their day-to-day work. It’s a safe space to practice, problem-solve, and think critically before the stakes are real. The result: more confident employees, better conversations, and skills that actually stick.</p><a class="card-link" href="products/bizready.html">Explore BizReady →</a></div>
      <div class="card"><span class="tag">Why invest</span><h3>Why Invest in Employee Training Software?</h3><p>Training is easier to defend when you can connect it to outcomes your business already cares about. Employee training software can help small teams:</p><ul class="check-list"><li>Reduce manual admin work</li><li>Improve compliance visibility</li><li>Support onboarding consistency</li><li>Build leadership and workplace skills</li><li>Increase employee engagement</li><li>Strengthen retention and internal mobility</li></ul><p style="margin-top:12px">In other words: fewer loose ends, better records, and a training program that doesn't live entirely in your inbox.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-center">
      <div class="eyebrow">Success stories</div>
      <h2>Real teams. Real results. Real numbers.</h2>
      <p>These aren't cherry-picked edge cases. They're organizations that look a lot like yours – with limited bandwidth, high stakes, and a need for training that actually delivers.</p>
    </div>
    <div class="card-grid" style="margin-top:36px">
      <div class="card"><span class="tag">Manufacturing • 200+ employees</span><h3>Intek Plastics</h3><p><b>$800K+</b> saved annually across overtime &amp; audit fines</p><p>By moving training into employees' shifts and keeping safety compliance current year-round, Intek Plastics eliminated overtime training costs and audit penalties – while achieving a 100% safety scorecard year after year.</p><a class="card-link" href="customers/index.html">Read the full story →</a></div>
      <div class="card"><span class="tag">Food Service • Multi-location</span><h3>Condado Tacos</h3><p><b>70%</b> internal promotion rate from hourly to salaried roles</p><p>In an industry where turnover is the norm, Condado Tacos made it the exception. Their Managers in Training program – powered by BizLibrary soft skills content – helped frontline employees grow into leadership roles from within.</p><a class="card-link" href="customers/index.html">Read the full story →</a></div>
      <div class="card"><span class="tag">Food &amp; Beverage • 200 employees</span><h3>Milo's Tea Company</h3><p><b>96%</b> of leaders said the program advanced their career</p><p>Milo's Tea Company launched a blended leadership program using BizLibrary content and virtual coaching circles. The result: 120 leaders engaged, 97% positive experience ratings, and a pipeline of confident managers ready to grow the business.</p><a class="card-link" href="customers/index.html">Read the full story →</a></div>
    </div>
  </div>
</section>

<section class="section canvas">
  <div class="wrap">
    <div class="split">
      <div>
        <div class="eyebrow">Cut the data duplication</div>
        <h2>Integrations that close the loop</h2>
        <p>When BizLibrary integrates with your HRIS, employee information flows where it needs to go. Learner records can stay current, assignments can reflect role or team changes, reporting is easier to trust – and you only enter information once.</p>
        <a class="link" href="developers/index.html">Explore the Developers portal →</a>
      </div>
      <div class="card">
        <ul class="pill-list">
          <li>BambooHR</li><li>Rippling</li><li>ADP</li><li>UKG</li><li>Paylocity</li><li>Microsoft Teams</li><li>Slack</li><li>Salesforce</li><li>SSO / SAML</li><li>SCORM / AICC</li><li>Zoom</li><li>+ Many more</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section trust-band">
  <div class="wrap trust-split">
    <div>
      <div class="eyebrow">Recognized on G2</div>
      <h2>Our Reputation in the Training Industry</h2>
      <p>Major industry players like Brandon Hall, Training Industry, G2, and more recognize excellence in our products and services through new awards every year.</p>
      <a class="link" href="customers/index.html">Explore Client Success Stories →</a>
    </div>
    {g2_badges("")}
  </div>
</section>

{closing_cta("", heading="Your employees deserve training that doesn't feel like homework.", sub="And you deserve a platform that actually makes your job easier. Let's figure out if BizLibrary is the right fit for your team.")}
'''
    pages["why-bizlibrary.html"] = render_page(
        title="Why BizLibrary — Curated Learning, BizReady & Dedicated Partnership",
        description="Discover why enterprise L&D teams choose BizLibrary: 13,000+ curated courses, BizReady AI roleplay, Dedicated Client Experience Managers, and open APIs.",
        prefix="",
        active="",
        body_html=why_body,
    )

    # 5. CONTACT (contact.html)
    contact_body = f'''
<section class="hero compact">
  <div class="wrap">
    <div class="eyebrow">BizLibrary</div>
    <h1>Contact Us</h1>
  </div>
</section>

<section class="section" style="padding-top:16px">
  <div class="wrap">
    <div class="card-grid" style="margin-bottom:56px">
      <div class="card">
        <h3>I want to speak with a learning expert about how BizLibrary can help my organization</h3>
        <a class="card-link" href="demo.html">Book a Demo →</a>
      </div>
      <div class="card" id="support">
        <h3>I’m a current client and need help from Technical Support</h3>
        <a class="card-link" href="https://support.bizlibrary.com/hc/en-us" target="_blank" rel="noopener">Contact Support →</a>
      </div>
      <div class="card">
        <h3>I have a question about webinars or recertification credits</h3>
        <a class="card-link" href="mailto:events@bizlibrary.com">Contact Marketing →</a>
        <p style="margin-top:8px;font-size:14px;color:var(--muted)">Contact Marketing at events@bizlibrary.com</p>
      </div>
    </div>

    <div class="demo-split" id="contact-form">
      <div>
        <div class="eyebrow">Direct Message</div>
        <h2 style="font-size:38px;margin-top:12px">Contact Us</h2>
        <p style="font-size:16.5px;margin-top:14px;color:var(--ink)">Looking to partner with BizLibrary or need client support? Connect with our Partnership Team or Client Services today!</p>
        <ul class="check-list" style="margin-top:24px">
          <li>Headquarters: St. Louis, Missouri (serving clients nationwide &amp; globally)</li>
          <li>Dedicated Client Experience Manager assigned to every client</li>
          <li>Solutions Engineering support for Content API &amp; SCIM 2.0</li>
        </ul>
      </div>
      <div class="form-card">
        <form data-interactive-form="contact-confirm">
          <div class="form-grid">
            <div class="field"><label for="c-name">Full name</label><input id="c-name" name="name" type="text" placeholder="Alex Morgan" required></div>
            <div class="field"><label for="c-email">Work email</label><input id="c-email" name="email" type="email" placeholder="alex@company.com" required></div>
          </div>
          <div class="field">
            <label for="c-queue">Department</label>
            <select id="c-queue" name="queue">
              <option>Sales &amp; Product Demo</option>
              <option>Client Support &amp; Portal Access</option>
              <option>API / Developer Access (Content API &amp; SCIM 2.0)</option>
              <option>Partnerships &amp; Press</option>
            </select>
          </div>
          <div class="field"><label for="c-msg">How can we help?</label><textarea id="c-msg" name="msg" placeholder="Tell us a bit about your question or integration..." required></textarea></div>
          <button type="submit" class="btn lg" style="width:100%">Send Message</button>
        </form>
        <div id="contact-confirm" class="form-success" role="status">
          <h3>Message routed</h3>
          <p data-confirm-msg></p>
        </div>
      </div>
    </div>
  </div>
</section>
'''
    pages["contact.html"] = render_page(
        title="Contact BizLibrary — Sales, Support & API Inquiries",
        description="Contact BizLibrary Sales, Client Support, or Solutions Engineering for Content API and SCIM 2.0 integrations.",
        prefix="",
        active="",
        body_html=contact_body,
    )

    return pages
