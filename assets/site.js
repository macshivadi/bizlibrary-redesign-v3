/* BizLibrary Shared Interactive Engine — Zero Dependencies */
(function () {
  'use strict';

  /* ---------- 1. Desktop Dropdowns ---------- */
  const navItems = document.querySelectorAll('.nav-item');
  navItems.forEach((item) => {
    const trigger = item.querySelector('.nav-trigger');
    if (!trigger) return;
    trigger.addEventListener('click', (e) => {
      e.preventDefault();
      const wasOpen = item.classList.contains('open');
      navItems.forEach((i) => i.classList.remove('open'));
      if (!wasOpen) item.classList.add('open');
      trigger.setAttribute('aria-expanded', String(!wasOpen));
    });
  });
  document.addEventListener('click', (e) => {
    if (!e.target.closest('.nav-item')) {
      navItems.forEach((i) => i.classList.remove('open'));
    }
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      navItems.forEach((i) => i.classList.remove('open'));
      closeDrawer();
    }
  });

  /* ---------- 2. Mobile Drawer ---------- */
  const menuBtn = document.querySelector('.menu-btn');
  const drawer = document.querySelector('.drawer');
  const backdrop = document.querySelector('.drawer-backdrop');
  const closeBtn = document.querySelector('.drawer-close');

  function openDrawer() {
    if (!drawer || !backdrop) return;
    drawer.classList.add('open');
    backdrop.classList.add('open');
    document.body.style.overflow = 'hidden';
  }
  function closeDrawer() {
    if (!drawer || !backdrop) return;
    drawer.classList.remove('open');
    backdrop.classList.remove('open');
    document.body.style.overflow = '';
  }
  if (menuBtn) menuBtn.addEventListener('click', openDrawer);
  if (closeBtn) closeBtn.addEventListener('click', closeDrawer);
  if (backdrop) backdrop.addEventListener('click', closeDrawer);

  document.querySelectorAll('.drawer-acc-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      btn.parentElement.classList.toggle('open');
    });
  });

  /* ---------- 3. Mobile Thumb-Zone Sticky CTA ---------- */
  const stickyBar = document.querySelector('.mobile-sticky-cta');
  if (stickyBar) {
    const toggleSticky = () => {
      if (window.scrollY > 360) stickyBar.classList.add('visible');
      else stickyBar.classList.remove('visible');
    };
    window.addEventListener('scroll', toggleSticky, { passive: true });
    toggleSticky();
  }

  /* ---------- 4. BizReady Interactive 60-Second Roleplay Demo ---------- */
  const rpRoot = document.querySelector('[data-bizready-demo]');
  if (rpRoot) {
    const scenarios = {
      coaching: {
        label: 'Scenario 01 · Giving difficult feedback',
        initials: 'MC',
        name: 'Maya Chen · Senior Account Lead',
        playbook: 'Company Playbook v2.4 Active',
        baseScore: 86,
        empathy: 94,
        ownership: 88,
        policy: 'Passed',
        nextTip: 'Close the loop: confirm a specific follow-up date and how Maya will hear about account changes first.',
        messages: [
          { who: 'ai', sender: 'Maya Chen', text: 'Honestly, I felt blindsided in the team meeting. Nobody told me the account was moving.' },
          { who: 'me', sender: 'You · Learner', text: "I hear you, Maya. I should have told you directly before the meeting. Can we walk through what happened and agree on how I'll keep you informed?" }
        ],
        suggestions: [
          "Let's set a weekly 15-minute account sync every Tuesday so you always hear changes directly from me first.",
          "I want to recognize the relationships you built on that account—let's document the transition plan together today.",
          "What would make the handoff feel fair and transparent to you this week?"
        ],
        replyMap: (txt) => {
          const lower = txt.toLowerCase();
          const hasAction = /tuesday|weekly|plan|together|document|sync|tomorrow|friday|check-in|handoff/.test(lower);
          const hasEmpathy = /hear|sorry|appreciate|recognize|fair|understand|thank|value/.test(lower);
          const emp = Math.min(99, 92 + (hasEmpathy ? 6 : 2));
          const own = Math.min(98, 88 + (hasAction ? 8 : 4));
          const score = Math.round((emp + own + 94) / 3);
          return {
            aiText: hasAction
              ? "That actually helps a lot. Having a Tuesday check-in and being part of the handoff plan makes me feel respected—I can pull my notes together before we meet."
              : "I appreciate you saying that. I just want to know how we'll prevent this next time—can we lock in a regular check-in before changes go to the broader team?",
            score,
            empathy: emp,
            ownership: own,
            policy: 'Passed',
            nextTip: hasAction
              ? 'Strong finish! You acknowledged impact, took ownership, and anchored a concrete follow-up cadence.'
              : 'Good empathy. Now commit to a specific day/time for the follow-up so the agreement is measurable.'
          };
        }
      },
      sales: {
        label: 'Scenario 02 · Enterprise pricing & ROI objection',
        initials: 'DR',
        name: 'David Reyes · VP of Operations',
        playbook: 'Enterprise Sales Playbook v3.1',
        baseScore: 81,
        empathy: 84,
        ownership: 82,
        policy: 'Passed',
        nextTip: 'Anchor on audit risk and ramp speed rather than discounting upfront.',
        messages: [
          { who: 'ai', sender: 'David Reyes', text: "Your platform looks clean, but we already have an LMS and a separate compliance vendor. Why would I add another line item this quarter?" },
          { who: 'me', sender: 'You · Learner', text: "Fair question, David. Most ops leaders we speak with aren't looking to add another tool—they're trying to consolidate licensing and cut manual compliance chasing." }
        ],
        suggestions: [
          "If we consolidate your compliance library and automate SCIM user sync, how many hours a month would your team save on audit prep?",
          "We can start with a focused BizReady pilot for one regional team so you see measurable ramp gains before any full rollout.",
          "What's your biggest bottleneck today—keeping content current, or proving frontline managers are actually ready?"
        ],
        replyMap: (txt) => {
          const lower = txt.toLowerCase();
          const hasValue = /audit|consolidat|pilot|hours|scim|ramp|roi|ready|bottleneck|save/.test(lower);
          const emp = Math.min(97, 85 + (hasValue ? 8 : 4));
          const own = Math.min(98, 84 + (hasValue ? 10 : 5));
          const score = Math.round((emp + own + 92) / 3);
          return {
            aiText: hasValue
              ? "Audit prep is definitely where we bleed time—our managers still chase completions in spreadsheets. If a focused pilot proves that out, I can take it to Finance."
              : "I hear you, though Finance will still ask what we can retire. Show me which manual workflow goes away in the first 30 days.",
            score,
            empathy: emp,
            ownership: own,
            policy: 'Passed',
            nextTip: hasValue
              ? 'Excellent discovery—you shifted the conversation from price to measurable operational savings.'
              : 'Quantify the operational pain: ask how many hours managers spend chasing overdue training each month.'
          };
        }
      },
      hr: {
        label: 'Scenario 03 · HR policy escalation & documentation',
        initials: 'KL',
        name: 'Kendra Lewis · Regional Shift Supervisor',
        playbook: 'HR Compliance & Conduct v4.0',
        baseScore: 84,
        empathy: 89,
        ownership: 85,
        policy: 'Passed',
        nextTip: 'Avoid promising confidentiality you cannot guarantee; explain the formal review steps clearly.',
        messages: [
          { who: 'ai', sender: 'Kendra Lewis', text: "An associate told me about inappropriate comments on the night shift, but they asked me not to tell HR. Should I just handle it informally myself?" },
          { who: 'me', sender: 'You · Learner', text: "Thank you for bringing this forward right away, Kendra. Even when someone asks to keep it quiet, our policy requires us to document and route harassment reports to HR immediately." }
        ],
        suggestions: [
          "Let's document the exact dates and witnesses objectively now, and I'll join you when we loop in HR so the associate feels supported.",
          "Explain to the associate that while we limit access to a need-to-know basis, we must act to keep the workplace safe and protect against retaliation.",
          "Do not confront the accused employee alone—let HR lead the formal intake steps today."
        ],
        replyMap: (txt) => {
          const lower = txt.toLowerCase();
          const hasPolicy = /document|hr|retaliation|safe|need-to-know|intake|witness|formal|policy/.test(lower);
          const emp = Math.min(98, 90 + (hasPolicy ? 6 : 3));
          const own = Math.min(99, 88 + (hasPolicy ? 9 : 4));
          const score = Math.round((emp + own + 96) / 3);
          return {
            aiText: hasPolicy
              ? "That makes total sense. I'll write down the factual timeline right now and meet with you and HR before the night shift starts."
              : "Okay, I just don't want the associate to feel betrayed. What exact language should I use when I tell them HR has to be involved?",
            score,
            empathy: emp,
            ownership: own,
            policy: 'Passed',
            nextTip: hasPolicy
              ? 'Policy-perfect response: clear non-retaliation framing, objective documentation, and immediate HR escalation.'
              : 'Coach Kendra on exact phrasing: emphasize workplace safety, need-to-know discretion, and strict anti-retaliation.'
          };
        }
      }
    };

    let currentKey = 'coaching';
    let turnCount = 0;

    const tabs = rpRoot.querySelectorAll('.rp-tab');
    const scLabel = rpRoot.querySelector('[data-rp-scenario]');
    const orbCore = rpRoot.querySelector('[data-rp-initials]');
    const pName = rpRoot.querySelector('[data-rp-name]');
    const pbBadge = rpRoot.querySelector('[data-rp-playbook]');
    const txEl = rpRoot.querySelector('[data-rp-tx]');
    const sugEl = rpRoot.querySelector('[data-rp-suggestions]');
    const inputEl = rpRoot.querySelector('[data-rp-input]');
    const sendBtn = rpRoot.querySelector('[data-rp-send]');
    const scoreNum = rpRoot.querySelector('[data-rp-score]');
    const scoreTitle = rpRoot.querySelector('[data-rp-score-title]');
    const scoreRing = rpRoot.querySelector('[data-rp-ring]');
    const empVal = rpRoot.querySelector('[data-rp-empathy]');
    const empBar = rpRoot.querySelector('[data-rp-empathy-bar]');
    const ownVal = rpRoot.querySelector('[data-rp-ownership]');
    const ownBar = rpRoot.querySelector('[data-rp-ownership-bar]');
    const polVal = rpRoot.querySelector('[data-rp-policy]');
    const nextTipEl = rpRoot.querySelector('[data-rp-next]');
    const timerEl = rpRoot.querySelector('[data-rp-timer]');

    function updateRubric(score, empathy, ownership, policy, nextTip) {
      if (scoreNum) scoreNum.textContent = String(score);
      if (scoreTitle) scoreTitle.textContent = 'Readiness score · ' + score + '/100';
      if (scoreRing) {
        const dash = Math.round((score / 100) * 251);
        scoreRing.setAttribute('stroke-dasharray', dash + ' 251');
      }
      if (empVal) empVal.textContent = empathy + '%';
      if (empBar) empBar.style.width = empathy + '%';
      if (ownVal) ownVal.textContent = ownership + '%';
      if (ownBar) ownBar.style.width = ownership + '%';
      if (polVal) polVal.textContent = policy;
      if (nextTipEl) nextTipEl.textContent = nextTip;
    }

    function renderScenario(key) {
      currentKey = key;
      turnCount = 0;
      const sc = scenarios[key];
      if (!sc) return;
      tabs.forEach((t) => t.classList.toggle('on', t.dataset.scenario === key));
      if (scLabel) scLabel.textContent = sc.label;
      if (orbCore) orbCore.textContent = sc.initials;
      if (pName) pName.textContent = sc.name;
      if (pbBadge) pbBadge.textContent = '✓ ' + sc.playbook;
      if (timerEl) timerEl.textContent = 'LIVE DEMO · 00:42';

      txEl.innerHTML = '';
      sc.messages.forEach((m) => appendBubble(m.who, m.sender, m.text));

      sugEl.innerHTML = '';
      sc.suggestions.forEach((s) => {
        const b = document.createElement('button');
        b.type = 'button';
        b.className = 'rp-chip';
        b.textContent = s;
        b.addEventListener('click', () => handleReply(s));
        sugEl.appendChild(b);
      });

      updateRubric(sc.baseScore, sc.empathy, sc.ownership, sc.policy, sc.nextTip);
    }

    function appendBubble(who, sender, text) {
      const div = document.createElement('div');
      div.className = 'bub ' + who;
      const span = document.createElement('span');
      span.className = 'who';
      span.textContent = sender;
      div.appendChild(span);
      div.appendChild(document.createTextNode(text));
      txEl.appendChild(div);
      txEl.scrollTop = txEl.scrollHeight;
    }

    function handleReply(text) {
      const cleaned = (text || '').trim();
      if (!cleaned) return;
      const sc = scenarios[currentKey];
      turnCount += 1;
      appendBubble('me', 'You · Learner', cleaned);
      if (inputEl) inputEl.value = '';
      const res = sc.replyMap(cleaned);
      const sec = 42 + turnCount * 11;
      const mm = String(Math.floor(sec / 60)).padStart(2, '0');
      const ss = String(sec % 60).padStart(2, '0');
      if (timerEl) timerEl.textContent = 'LIVE DEMO · ' + mm + ':' + ss;
      appendBubble('ai', sc.name.split(' · ')[0], res.aiText);
      updateRubric(res.score, res.empathy, res.ownership, res.policy, res.nextTip);
    }

    tabs.forEach((t) => {
      t.addEventListener('click', () => renderScenario(t.dataset.scenario));
    });
    if (sendBtn && inputEl) {
      sendBtn.addEventListener('click', () => handleReply(inputEl.value));
      inputEl.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') {
          e.preventDefault();
          handleReply(inputEl.value);
        }
      });
    }
    renderScenario('coaching');
  }

  /* ---------- 5. Developers Interactive API Explorer ---------- */
  const devRoot = document.querySelector('[data-api-explorer]');
  if (devRoot) {
    const endpoints = {
      courses: {
        reqTitle: 'REQUEST · CONTENT API v1.1',
        resTitle: 'RESPONSE · JSON:API',
        status: '200 OK',
        snippets: {
          curl: [
            '<span class="cmd">curl</span> <span class="flag">--request</span> GET \\',
            '  <span class="flag">--url</span> <span class="s">\'https://content-api.bizlibrary.com/latest/{billing_id}/courses?size=2\'</span> \\',
            '  <span class="flag">--header</span> <span class="s">\'x-api-key: $BIZLIBRARY_API_KEY\'</span> \\',
            '  <span class="flag">--header</span> <span class="s">\'Accept: application/json\'</span>',
            '',
            '<span class="c"># Search, filter, and facet your licensed catalog.</span>',
            '<span class="c"># Params: query, filterQuery, facet, sort, size, start, cursor.</span>'
          ].join('\n'),
          csharp: [
            '<span class="k">using var</span> client = <span class="k">new</span> HttpClient();',
            'client.DefaultRequestHeaders.Add(<span class="s">"x-api-key"</span>, Environment.GetEnvironmentVariable(<span class="s">"BIZLIBRARY_API_KEY"</span>));',
            '',
            '<span class="k">var</span> url = <span class="s">"https://content-api.bizlibrary.com/latest/{billing_id}/courses?size=2"</span>;',
            '<span class="k">var</span> res = <span class="k">await</span> client.GetAsync(url);',
            '<span class="k">var</span> json = <span class="k">await</span> res.Content.ReadAsStringAsync();'
          ].join('\n'),
          node: [
            '<span class="k">const</span> res = <span class="k">await</span> fetch(',
            '  <span class="s">\'https://content-api.bizlibrary.com/latest/{billing_id}/courses?size=2\'</span>,',
            '  {',
            '    headers: {',
            '      <span class="s">\'x-api-key\'</span>: process.env.BIZLIBRARY_API_KEY,',
            '      <span class="s">\'Accept\'</span>: <span class="s">\'application/json\'</span>',
            '    }',
            '  }',
            ');',
            '<span class="k">const</span> catalog = <span class="k">await</span> res.json();'
          ].join('\n')
        },
        response: [
          '<span class="c">{</span>',
          '  <span class="k">"data"</span>: [',
          '    <span class="c">{</span>',
          '      <span class="k">"type"</span>: <span class="s">"courses"</span>,',
          '      <span class="k">"id"</span>: <span class="s">"SVL_100000"</span>,',
          '      <span class="k">"links"</span>: <span class="c">{</span>',
          '        <span class="k">"self"</span>: <span class="s">"https://content-api.bizlibrary.com/latest/{billing_id}/courses/SVL_100000"</span>,',
          '        <span class="k">"poster"</span>: <span class="s">"https://content-api.bizlibrary.com/latest/{billing_id}/courses/SVL_100000/poster"</span>',
          '      <span class="c">}</span>,',
          '      <span class="k">"attributes"</span>: <span class="c">{</span>',
          '        <span class="k">"code"</span>: <span class="s">"SVL_100000"</span>,',
          '        <span class="k">"title"</span>: <span class="s">"Coaching for Performance"</span>,',
          '        <span class="k">"content_type"</span>: <span class="s">"Video Lesson"</span>,',
          '        <span class="k">"duration"</span>: <span class="n">5</span>,',
          '        <span class="k">"languages"</span>: [<span class="s">"English - US"</span>]',
          '      <span class="c">}</span>',
          '    <span class="c">}</span>',
          '  ]',
          '<span class="c">}</span>'
        ].join('\n')
      },
      launch: {
        reqTitle: 'REQUEST · CONTENT API v1.1',
        resTitle: 'RESPONSE · LAUNCH SESSION',
        status: '200 OK',
        snippets: {
          curl: [
            '<span class="cmd">curl</span> <span class="flag">--request</span> POST \\',
            '  <span class="flag">--url</span> <span class="s">\'https://content-api.bizlibrary.com/latest/{billing_id}/courses/SVL_100000/launch\'</span> \\',
            '  <span class="flag">--header</span> <span class="s">\'x-api-key: $BIZLIBRARY_API_KEY\'</span> \\',
            '  <span class="flag">--header</span> <span class="s">\'Content-Type: application/json\'</span> \\',
            '  <span class="flag">--data</span> <span class="s">\'{"learnerId":"usr_4821","registrationId":"reg_9042"}\'</span>'
          ].join('\n'),
          csharp: [
            '<span class="k">var</span> payload = <span class="k">new</span> { learnerId = <span class="s">"usr_4821"</span>, registrationId = <span class="s">"reg_9042"</span> };',
            '<span class="k">var</span> req = <span class="k">new</span> HttpRequestMessage(HttpMethod.Post,',
            '  <span class="s">"https://content-api.bizlibrary.com/latest/{billing_id}/courses/SVL_100000/launch"</span>);',
            'req.Headers.Add(<span class="s">"x-api-key"</span>, Environment.GetEnvironmentVariable(<span class="s">"BIZLIBRARY_API_KEY"</span>));',
            'req.Content = JsonContent.Create(payload);',
            '<span class="k">var</span> res = <span class="k">await</span> client.SendAsync(req);'
          ].join('\n'),
          node: [
            '<span class="k">const</span> res = <span class="k">await</span> fetch(',
            '  <span class="s">\'https://content-api.bizlibrary.com/latest/{billing_id}/courses/SVL_100000/launch\'</span>,',
            '  {',
            '    method: <span class="s">\'POST\'</span>,',
            '    headers: {',
            '      <span class="s">\'x-api-key\'</span>: process.env.BIZLIBRARY_API_KEY,',
            '      <span class="s">\'Content-Type\'</span>: <span class="s">\'application/json\'</span>',
            '    },',
            '    body: JSON.stringify({ learnerId: <span class="s">\'usr_4821\'</span>, registrationId: <span class="s">\'reg_9042\'</span> })',
            '  }',
            ');'
          ].join('\n')
        },
        response: [
          '<span class="c">{</span>',
          '  <span class="k">"data"</span>: <span class="c">{</span>',
          '    <span class="k">"type"</span>: <span class="s">"course_launches"</span>,',
          '    <span class="k">"id"</span>: <span class="s">"reg_9042"</span>,',
          '    <span class="k">"attributes"</span>: <span class="c">{</span>',
          '      <span class="k">"course_code"</span>: <span class="s">"SVL_100000"</span>,',
          '      <span class="k">"launch_url"</span>: <span class="s">"https://content-api.bizlibrary.com/latest/{billing_id}/launch/reg_9042"</span>,',
          '      <span class="k">"standard"</span>: <span class="s">"SCORM_1.2"</span>,',
          '      <span class="k">"expires_in_seconds"</span>: <span class="n">900</span>',
          '    <span class="c">}</span>',
          '  <span class="c">}</span>',
          '<span class="c">}</span>'
        ].join('\n')
      },
      scim: {
        reqTitle: 'REQUEST · SCIM API v1.2',
        resTitle: 'RESPONSE · SCIM 2.0 LIST',
        status: '200 OK',
        snippets: {
          curl: [
            '<span class="cmd">curl</span> <span class="flag">--request</span> POST \\',
            '  <span class="flag">--url</span> <span class="s">\'https://scim-api.bizlibrary.com/prod/{billing_id}/scim/v2/Users/.search\'</span> \\',
            '  <span class="flag">--header</span> <span class="s">\'x-api-key: $BIZLIBRARY_SCIM_KEY\'</span> \\',
            '  <span class="flag">--header</span> <span class="s">\'Content-Type: application/scim+json\'</span> \\',
            '  <span class="flag">--data</span> <span class="s">\'{"schemas":["urn:ietf:params:scim:api:messages:2.0:SearchRequest"],"filter":"active eq true","count":10}\'</span>'
          ].join('\n'),
          csharp: [
            '<span class="k">var</span> body = <span class="k">new</span> {',
            '  schemas = <span class="k">new</span>[] { <span class="s">"urn:ietf:params:scim:api:messages:2.0:SearchRequest"</span> },',
            '  filter = <span class="s">"active eq true"</span>,',
            '  count = <span class="n">10</span>',
            '};',
            '<span class="k">var</span> req = <span class="k">new</span> HttpRequestMessage(HttpMethod.Post,',
            '  <span class="s">"https://scim-api.bizlibrary.com/prod/{billing_id}/scim/v2/Users/.search"</span>);',
            'req.Headers.Add(<span class="s">"x-api-key"</span>, Environment.GetEnvironmentVariable(<span class="s">"BIZLIBRARY_SCIM_KEY"</span>));',
            'req.Content = JsonContent.Create(body);'
          ].join('\n'),
          node: [
            '<span class="k">const</span> res = <span class="k">await</span> fetch(',
            '  <span class="s">\'https://scim-api.bizlibrary.com/prod/{billing_id}/scim/v2/Users/.search\'</span>,',
            '  {',
            '    method: <span class="s">\'POST\'</span>,',
            '    headers: {',
            '      <span class="s">\'x-api-key\'</span>: process.env.BIZLIBRARY_SCIM_KEY,',
            '      <span class="s">\'Content-Type\'</span>: <span class="s">\'application/scim+json\'</span>',
            '    },',
            '    body: JSON.stringify({',
            '      schemas: [<span class="s">\'urn:ietf:params:scim:api:messages:2.0:SearchRequest\'</span>],',
            '      filter: <span class="s">\'active eq true\'</span>,',
            '      count: <span class="n">10</span>',
            '    })',
            '  }',
            ');'
          ].join('\n')
        },
        response: [
          '<span class="c">{</span>',
          '  <span class="k">"schemas"</span>: [<span class="s">"urn:ietf:params:scim:api:messages:2.0:ListResponse"</span>],',
          '  <span class="k">"totalResults"</span>: <span class="n">248</span>,',
          '  <span class="k">"itemsPerPage"</span>: <span class="n">10</span>,',
          '  <span class="k">"Resources"</span>: [',
          '    <span class="c">{</span>',
          '      <span class="k">"id"</span>: <span class="s">"usr_4821"</span>,',
          '      <span class="k">"userName"</span>: <span class="s">"sarah.m@acme-corp.com"</span>,',
          '      <span class="k">"active"</span>: <span class="n">true</span>,',
          '      <span class="k">"groups"</span>: [{ <span class="k">"display"</span>: <span class="s">"People Managers"</span> }]',
          '    <span class="c">}</span>',
          '  ]',
          '<span class="c">}</span>'
        ].join('\n')
      }
    };

    let activeEp = 'courses';
    let activeLang = 'curl';

    const epBtns = devRoot.querySelectorAll('.ep-btn');
    const langBtns = devRoot.querySelectorAll('.lang-btn');
    const reqTitleEl = devRoot.querySelector('[data-api-req-title]');
    const resTitleEl = devRoot.querySelector('[data-api-res-title]');
    const reqCodeEl = devRoot.querySelector('[data-api-req-code]');
    const resCodeEl = devRoot.querySelector('[data-api-res-code]');
    const copyBtn = devRoot.querySelector('[data-api-copy]');

    function renderApi() {
      const ep = endpoints[activeEp];
      if (!ep) return;
      epBtns.forEach((b) => b.classList.toggle('on', b.dataset.ep === activeEp));
      langBtns.forEach((b) => b.classList.toggle('on', b.dataset.lang === activeLang));
      if (reqTitleEl) reqTitleEl.textContent = ep.reqTitle;
      if (resTitleEl) resTitleEl.textContent = ep.resTitle;
      if (reqCodeEl) reqCodeEl.innerHTML = ep.snippets[activeLang];
      if (resCodeEl) resCodeEl.innerHTML = ep.response;
    }

    epBtns.forEach((b) => b.addEventListener('click', () => { activeEp = b.dataset.ep; renderApi(); }));
    langBtns.forEach((b) => b.addEventListener('click', () => { activeLang = b.dataset.lang; renderApi(); }));
    if (copyBtn) {
      copyBtn.addEventListener('click', () => {
        const plain = reqCodeEl ? reqCodeEl.textContent : '';
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(plain).catch(() => {});
        }
        copyBtn.textContent = 'Copied!';
        copyBtn.classList.add('copied');
        setTimeout(() => {
          copyBtn.textContent = 'Copy';
          copyBtn.classList.remove('copied');
        }, 1600);
      });
    }
    renderApi();
  }

  /* ---------- 6. Content Library & Customer Stories Filter ---------- */
  document.querySelectorAll('[data-filter-group]').forEach((group) => {
    const tabs = group.querySelectorAll('[data-filter-tab]');
    const items = group.querySelectorAll('[data-filter-item]');
    const searchInput = group.querySelector('[data-filter-search]');
    const countEl = group.querySelector('[data-filter-count]');
    let currentCat = 'all';

    function applyFilter() {
      const q = searchInput ? searchInput.value.trim().toLowerCase() : '';
      let visible = 0;
      items.forEach((item) => {
        const cat = (item.dataset.category || '').toLowerCase();
        const text = item.textContent.toLowerCase();
        const catMatch = currentCat === 'all' || cat === currentCat;
        const qMatch = !q || text.includes(q);
        const show = catMatch && qMatch;
        item.classList.toggle('hidden', !show);
        if (show) visible += 1;
      });
      if (countEl) countEl.textContent = 'Showing ' + visible + ' of ' + items.length + ' featured items';
    }

    tabs.forEach((t) => {
      t.addEventListener('click', () => {
        currentCat = t.dataset.filterTab;
        tabs.forEach((b) => b.classList.toggle('on', b === t));
        applyFilter();
      });
    });
    if (searchInput) searchInput.addEventListener('input', applyFilter);
  });

  /* ---------- 7. BizSkills Role-to-Skill Preview ---------- */
  const skillRoot = document.querySelector('[data-skills-mapper]');
  if (skillRoot) {
    const roleData = {
      manager: {
        role: 'First-Time People Manager',
        courses: '18 micro-courses · 2 BizReady roleplays',
        skills: [
          ['Coaching for Performance', '92% priority'],
          ['Giving Constructive Feedback', '90% priority'],
          ['Delegation & Accountability', '86% priority'],
          ['Preventing Workplace Harassment', 'Required']
        ]
      },
      sales: {
        role: 'Enterprise Account Executive',
        courses: '14 micro-courses · 3 BizReady roleplays',
        skills: [
          ['Executive Discovery & Value Framing', '95% priority'],
          ['Handling Price & Procurement Objections', '91% priority'],
          ['Multi-Stakeholder Negotiation', '85% priority'],
          ['Data Privacy & Security Basics', 'Required']
        ]
      },
      ops: {
        role: 'Operations & Plant Supervisor',
        courses: '22 micro-courses · 2 BizReady roleplays',
        skills: [
          ['OSHA Hazard Recognition & Lockout/Tagout', 'Required'],
          ['Shift Handoff & Frontline Communication', '89% priority'],
          ['Incident De-escalation & Documentation', '87% priority'],
          ['Lean Process Improvement', '80% priority']
        ]
      },
      hr: {
        role: 'HR Business Partner',
        courses: '16 micro-courses · 2 BizReady roleplays',
        skills: [
          ['Workplace Investigations & Policy Escalation', '94% priority'],
          ['Change Management & Manager Coaching', '88% priority'],
          ['Inclusive Hiring & Interviewing', '85% priority'],
          ['FMLA, ADA & Leave Compliance', 'Required']
        ]
      }
    };
    const rBtns = skillRoot.querySelectorAll('[data-role-btn]');
    const rTitle = skillRoot.querySelector('[data-role-title]');
    const rMeta = skillRoot.querySelector('[data-role-meta]');
    const rList = skillRoot.querySelector('[data-role-list]');

    function showRole(k) {
      const d = roleData[k];
      if (!d) return;
      rBtns.forEach((b) => b.classList.toggle('on', b.dataset.roleBtn === k));
      if (rTitle) rTitle.textContent = d.role;
      if (rMeta) rMeta.textContent = d.courses;
      if (rList) {
        rList.innerHTML = d.skills.map(([name, tag]) =>
          '<div class="sr"><span>' + name + '</span><span class="v ok">' + tag + '</span></div>'
        ).join('');
      }
    }
    rBtns.forEach((b) => b.addEventListener('click', () => showRole(b.dataset.roleBtn)));
    showRole('manager');
  }

  /* ---------- 8. Pricing Team-Size Estimator ---------- */
  const estRange = document.querySelector('[data-est-range]');
  if (estRange) {
    const seatsOut = document.querySelector('[data-est-seats]');
    const tierOut = document.querySelector('[data-est-tier]');
    const descOut = document.querySelector('[data-est-desc]');
    const updateEst = () => {
      const val = parseInt(estRange.value, 10);
      if (seatsOut) seatsOut.textContent = val >= 2500 ? '2,500+ learners' : val.toLocaleString() + ' learners';
      if (val < 250) {
        if (tierOut) tierOut.textContent = 'Recommended: Essentials';
        if (descOut) descOut.textContent = 'Fast launch with 13,000+ curated courses, automated compliance assignments, and dedicated onboarding.';
      } else if (val < 1000) {
        if (tierOut) tierOut.textContent = 'Recommended: Pro with BizReady';
        if (descOut) descOut.textContent = 'Adds BizReady AI roleplay practice, BizSkills role mapping, and quarterly readiness reviews.';
      } else {
        if (tierOut) tierOut.textContent = 'Recommended: Enterprise';
        if (descOut) descOut.textContent = 'Full Content API v1.1 + SCIM 2.0 identity sync, multi-audience governance, and Dedicated Client Experience Manager.';
      }
    };
    estRange.addEventListener('input', updateEst);
    updateEst();
  }

  /* ---------- 9. Demo, Contact & Closing CTA Forms ---------- */
  const params = new URLSearchParams(window.location.search);
  const prefillEmail = params.get('email');
  if (prefillEmail) {
    const emailField = document.querySelector('input[type="email"]');
    if (emailField) emailField.value = prefillEmail;
  }

  document.querySelectorAll('form[data-interactive-form]').forEach((form) => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const targetId = form.dataset.interactiveForm;
      const successBox = document.getElementById(targetId);
      const nameInput = form.querySelector('input[name="name"]');
      const emailInput = form.querySelector('input[name="email"]');
      if (successBox) {
        const who = nameInput && nameInput.value.trim() ? nameInput.value.trim() : 'there';
        const mail = emailInput && emailInput.value.trim() ? emailInput.value.trim() : 'your inbox';
        const msg = successBox.querySelector('[data-confirm-msg]');
        if (msg) {
          msg.textContent = 'Thanks, ' + who + '. We have routed your request and sent a confirmation note to ' + mail + '. A BizLibrary specialist will follow up within one business day.';
        }
        form.style.display = 'none';
        successBox.classList.add('show');
      }
    });
  });

  document.querySelectorAll('form[data-close-form]').forEach((form) => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const input = form.querySelector('input[type="email"]');
      const target = form.getAttribute('action') || 'demo.html';
      const val = input ? input.value.trim() : '';
      window.location.href = val ? target + '?email=' + encodeURIComponent(val) : target;
    });
  });
})();

/* Ask Libby: collapsed by default, never opens on load */
(function () {
  var root = document.querySelector('[data-libby]');
  if (!root) return;
  var toggle = root.querySelector('[data-libby-toggle]');
  var panel = root.querySelector('#libby-panel');
  var closeBtn = root.querySelector('[data-libby-close]');
  if (!toggle || !panel) return;

  function setOpen(open) {
    panel.hidden = !open;
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (open) {
      var first = panel.querySelector('a');
      if (first) first.focus({ preventScroll: true });
    }
  }
  setOpen(false);

  toggle.addEventListener('click', function () {
    setOpen(panel.hidden);
  });
  if (closeBtn) closeBtn.addEventListener('click', function () {
    setOpen(false);
    toggle.focus({ preventScroll: true });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && !panel.hidden) {
      setOpen(false);
      toggle.focus({ preventScroll: true });
    }
  });
  document.addEventListener('click', function (e) {
    if (!panel.hidden && !root.contains(e.target)) setOpen(false);
  });
})();
