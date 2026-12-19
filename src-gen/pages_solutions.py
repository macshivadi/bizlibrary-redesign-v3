"""Use Cases (5), Industries (5), and Proof Hub (1) = 11 pages."""
from layout import render_page, proof_rail, closing_cta, logo_bar, g2_badges


def _solution_template(
    *,
    eyebrow: str,
    h1: str,
    sub: str,
    secondary_label: str,
    secondary_href: str,
    pillars: list,
    metrics: list,
    quote: str,
    cite: str,
    checklist_eyebrow: str,
    checklist_h2: str,
    checklist_p: str,
    checklist_title: str,
    checklist_items: list,
    cta_h2: str,
) -> str:
    p_html = "".join(
        f'<div class="step"><div class="n">0{i+1}</div><h3>{t}</h3><p>{d}</p></div>'
        for i, (t, d) in enumerate(pillars)
    )
    c_html = "".join(f"<li>{item}</li>" for item in checklist_items)
    return f'''
<section class="hero compact">
  <div class="wrap">
    <div class="eyebrow">{eyebrow}</div>
    <h1>{h1}</h1>
    <p class="sub">{sub}</p>
    <div class="cta-row">
      <a class="btn lg" href="../demo.html">Request a Demo</a>
      <a class="quiet" href="{secondary_href}">{secondary_label} <span class="arrow">→</span></a>
    </div>
  </div>
</section>

<section class="section" style="padding-top:16px">
  <div class="wrap">
    <div class="steps-grid">{p_html}</div>
  </div>
</section>

{proof_rail(metrics, quote, cite)}

<section class="section canvas">
  <div class="wrap">
    <div class="split">
      <div>
        <div class="eyebrow">{checklist_eyebrow}</div>
        <h2>{checklist_h2}</h2>
        <p>{checklist_p}</p>
        <a class="link" href="../products/bizready.html#roleplay-studio">Try the interactive BizReady demo →</a>
      </div>
      <div class="card">
        <span class="tag">Included in BizLibrary</span>
        <h3>{checklist_title}</h3>
        <ul class="check-list">{c_html}</ul>
      </div>
    </div>
  </div>
</section>

{closing_cta("../", heading=cta_h2)}
'''


def build_solution_pages():
    pages = {}

    use_cases = [
        (
            "solutions/compliance.html",
            "Compliance Training Software for HR Teams | BizLibrary",
            "An all-in-one compliance training solution with audit-ready reporting, automated assignments, and state-specific courses, built for HR teams who own training alongside everything else.",
            dict(
                eyebrow="Compliance Training Platform",
                h1="Compliance Training Software Without the Chaos",
                sub="An all-in-one compliance training solution with audit-ready reporting, automated assignments, and state-specific courses, built for HR teams who own training alongside everything else.",
                secondary_label="Browse Compliant Courses",
                secondary_href="../products/content-libraries.html",
                pillars=[
                    ("Tracking compliance in spreadsheets", "When auditors ask for proof, you shouldn't need a full day to find it. Manual tracking creates risk and eats your time."),
                    ("Chasing employees to complete training", "Sending reminder emails, following up with managers, and still getting low completion rates — it's exhausting."),
                    ("Juggling multiple vendors and systems", "One vendor for safety, another for harassment, a spreadsheet for tracking — fragmented tools mean fragmented compliance."),
                ],
                metrics=[("$800K", "Risk Mitigated · Manufacturing client"), ("30s", "Audit Report Pull · vs. a full day manually"), ("100%", "Completion Rates · With automated reminders")],
                quote="We went from tracking compliance in spreadsheets to having everything automated. I pulled an audit report in 30 seconds last month—something that used to take me a full day. And our team actually completes their training now.",
                cite="Michelle M. · Director of Training &amp; Development",
                checklist_eyebrow="Expert-Built Content",
                checklist_h2="Workplace Compliance Training Courses. One Platform.",
                checklist_p="Our expert-developed compliance training courses are updated as regulations change. They cover anti-harassment, cybersecurity, workplace safety, HR law, and the industry mandates your auditors ask about.",
                checklist_title="Anti-Harassment · State-compliant harassment prevention training with content meeting requirements in all 50 states.",
                checklist_items=[
                    "Sexual harassment",
                    "Workplace bullying",
                    "Bystander intervention",
                    "Manager obligations",
                    "Cybersecurity &amp; Data Privacy: phishing awareness, data protection, safe internet usage",
                    "Workplace Safety &amp; OSHA: OSHA compliance, hazard recognition, emergency planning",
                ],
                cta_h2="Running HR Compliance Training for Employees Made Simple.",
                cta_sub="Small HR teams are being asked to do big things. Stay compliant. Reduce risk. Support your people—all without adding headcount.",
            ),
        ),
        (
            "solutions/onboarding.html",
            "Build Your Onboarding Experience with BizLibrary",
            "Create a Wow-Worthy Onboarding Experience with BizLibrary.",
            dict(
                eyebrow="Employee Onboarding",
                h1="Create a Wow-Worthy Onboarding Experience",
                sub="The first few weeks at a new job can set the tone for an employee’s entire tenure. Our comprehensive approach to this crucial time will help you give new hires a customized onboarding experience they'll brag to their friends about.",
                secondary_label="Explore Our Content Library",
                secondary_href="../products/content-libraries.html",
                pillars=[
                    ("Before They’re Hired", "Positioning your company as the best choice. Highlighting your benefits."),
                    ("Before They Start", "Welcoming them to the team. Beginning their learning journey. Announcing their arrival."),
                    ("Their First Day", "Introductory methods for remote, on-site, and hybrid teams. Elected benefits walk-through."),
                ],
                metrics=[("First Week", "Learning the company lingo · Managing their managers: defining the 1:1"), ("First Month", "Meeting their team · Job-specific training · Software &amp; technical training"), ("Six Months &amp; Beyond", "Check-in with the new hire &amp; their manager · Celebrating milestones")],
                quote="One of the things that really got us with the BizLibrary partnership is there was such an amazing implementation team and ongoing level of support that we had never experienced before with any other vendor that we had worked with.",
                cite="Michelle Matsche · Challenge Unlimited",
                checklist_eyebrow="Onboarding",
                checklist_h2="Retain Employees with a Personalized Onboarding Experience",
                checklist_p="We'll help you welcome your new hires in a way they'll remember.",
                checklist_title="Custom-made Experiences",
                checklist_items=[
                    "Create a personalized experience within your onboarding program by tailoring our content library for your brand mission, vision, and values. Or – upload your own custom content to BizLMS for easy on-demand delivery.",
                    "Centralized Training: Use BizLMS’s hybrid classroom feature to streamline and centralize training delivery, tracking, and reporting for your onboarding program, wherever your new hires are located.",
                    "Built-in Progress: Create curated content paths with learning initiatives and track progress as your new employees complete onboarding, whether it’s their first day or six months into their new role.",
                    "Results Right Away: Our seasoned Implementation and Client Success Teams will help you build a custom onboarding program from our best practice blueprints (including pre-written templates and activities), so you can successfully launch in less than 90 days.",
                ],
                cta_h2="Get Started with BizLibrary",
                cta_sub="Don't wait to retain new employees and create lasting connections!",
            ),
        ),
        (
            "solutions/leadership.html",
            "Develop Leaders at Every Level with BizLibrary",
            "Programs designed to develop & retain top talent with content created and delivered by experts.",
            dict(
                eyebrow="Leadership Development",
                h1="Develop Leaders at Every Level",
                sub="Programs designed to develop &amp; retain top talent with content created and delivered by experts",
                secondary_label="Explore Our Content",
                secondary_href="../products/content-libraries.html",
                pillars=[
                    ("Leading Self", "Retain and engage high potentials while providing them a career path to management"),
                    ("Leading Others", "Help team members move from individual contributor to management by building their confidence to lead others"),
                    ("Leading Leaders", "Upskill your seasoned leaders in the most essential and in-demand skills for a modern workforce"),
                ],
                metrics=[("Leading Self", "High potentials"), ("Leading Others", "Individual contributor to management"), ("Leading Leaders", "Seasoned leaders")],
                quote="Our leaders are now being provided with the development they need to do their jobs",
                cite="Edie I. · Manager of Training &amp; Organizational Development · Mid-Market (51 - 1000 employees)",
                checklist_eyebrow="Leadership Development",
                checklist_h2="Set a New Leadership Baseline",
                checklist_p="Build a deep bench of leaders with programs designed around core leadership skillsets and content delivered by experts",
                checklist_title="Core leadership skillsets",
                checklist_items=[
                    "Engagement &amp; Motivation",
                    "Coaching &amp; Counseling",
                    "New Manager Effectiveness",
                    "Leading Innovation &amp; Creativity",
                    "Team Building",
                    "Remote &amp; Hybrid Leadership",
                    "Communication for Leaders",
                    "Performance Coaching &amp; Conflict Resolution",
                    "Leading Change",
                ],
                cta_h2="Get Started with BizLibrary",
                cta_sub="Cohort-Based, Expert-Led Learning Academies. BizAcademy gives leaders and managers the expertise they need to inspire teams, excel as a leader, and drive a culture of growth.",
            ),
        ),
        (
            "solutions/sales-enablement.html",
            "Sales & Customer Service Training Programs with BizLibrary",
            "Retain Your Reps & Create an A+ Customer Experience.",
            dict(
                eyebrow="Sales &amp; Customer Service",
                h1="Retain Your Reps &amp; Create an A+ Customer Experience",
                sub="Sales and customer service representatives experience some of the highest turnover rates in any job category. Coaching employees to perform under pressure and giving them opportunities to develop their careers can be a hard thing to pull off – but with BizLibrary, it’s never been easier.",
                secondary_label="Meet BizSkills",
                secondary_href="../products/bizskills.html",
                pillars=[
                    ("Soft Skills for Sales", "Active listening, handling rejection, prospect research, relationship-building, negotiation, and more!"),
                    ("Hard Skills for Sales", "Building product/service value propositions, how to qualify prospects, sales funnel knowledge, outlining the sales process to prospects, giving a demo, and more!"),
                    ("Creating the Customer Spark", "Patience within difficult conversations, communicating efficiently, attention to detail, maintaining positivity, demonstrating empathy, and more!"),
                ],
                metrics=[("Keeping the Customer", "Software knowledge · De-escalation and escalation strategy techniques · Opening &amp; closing a support case"), ("Coaching Reps", "Supporting &amp; motivating employees · Providing constructive feedback · Troubleshooting &amp; problem-solving"), ("1500", "Off-the-shelf skills linked to your roles by BizSkills")],
                quote="As a sales organization, we have an intense focus on sales. All things sales. It's very important... BizLibrary's job is to get the best training experience for everyone that [they] work with.",
                cite="Marshall Fields · ViaMedia",
                checklist_eyebrow="Sales &amp; Customer Service",
                checklist_h2="Develop Your Employees’ Potential into High Performance",
                checklist_p="Build a sales and customer service culture that rocks.",
                checklist_title="Expert-led Content by Sales &amp; Customer Service Legends",
                checklist_items=[
                    "Whether you’re training an entire call center of newbies or refreshing best practices for your seasoned front-line staff, BizLibrary’s expert-led content from names like Simon T. Bailey, Shep Hyken, and Jim Cathcart will help you create customer service excellence at scale.",
                    "Customized Learning Plans Specific to Your Employees: Provide turn-key role-specific training plans to your learners that can be customized to their current position and their development goals.",
                    "Dispersed Workforce? No Problem: Leverage our on-demand content and BizLMS’s hybrid classroom functionality to train your remote and hybrid employees.",
                    "Quick Implementation to See Results Right Away: launch in less than 90 days.",
                ],
                cta_h2="Get Started with BizLibrary",
                cta_sub="Get the step-by-step playbook on building a training program that develops confident representatives.",
            ),
        ),
        (
            "solutions/upskilling.html",
            "Employee Development | BizLibrary",
            "One platform for all of your training needs.",
            dict(
                eyebrow="Employee Development Platform",
                h1="One platform for all of your training needs",
                sub="Centralize your LMS, content library, and reporting in one place — so HR can automate tracking, streamline assignments, and prove impact without juggling tools.",
                secondary_label="Explore BizLMS",
                secondary_href="../products/bizlms.html",
                pillars=[
                    ("Training scattered across locations and teams", "Different sites, departments, and managers all run training their own way — so consistency, quality, and the employee experience suffer."),
                    ("A patchwork of disconnected systems", "LMS in one place, content in another, spreadsheets tracking the rest. Nothing talks to each other, and nothing tells the full story."),
                    ("Manual assignments, follow-ups, and reminders", "HR spends the day chasing completions and stitching reports together instead of focusing on the work that actually moves the business."),
                ],
                metrics=[("50%", "Less Time Spent Managing Onboarding"), ("40%", "Promoted From Within"), ("2x", "Faster Time to Productivity")],
                quote="I wear a lot of hats and don't have time to build training from scratch. BizLibrary gives me ready-to-go content that's actually good, and a system simple enough that I'm not spending hours figuring it out.",
                cite="Dustin H. · Learning &amp; Development Manager",
                checklist_eyebrow="One Platform",
                checklist_h2="One system to run onboarding, development and leadership training",
                checklist_p="BizLibrary helps growing teams replace disconnected tools with one easier way to assign, track, manage, and improve learning. Built for lean HR teams that need visibility, consistency, and results without adding complexity.",
                checklist_title="Built for lean HR teams",
                checklist_items=[
                    "Centralized onboarding and training management: Assign, track, and manage training in one place across roles, teams, and locations.",
                    "Role-based learning paths: Build structured development journeys based on job role, career stage, or team need.",
                    "Leadership development built in: Support first-time and emerging managers with training that improves confidence and effectiveness.",
                    "Reporting that shows business impact: Track progress, completion, engagement, and development activity without manual work.",
                ],
                cta_h2="Too many tools. Too much chaos.",
                cta_sub="Managing training across multiple locations, teams, and systems gets messy fast. You need one platform that brings it all together — and scales with you as your company and needs grow.",
            ),
        ),
    ]

    for path, title, desc, cfg in use_cases:
        cta_sub = cfg.pop("cta_sub", None)
        body = _solution_template(**cfg)
        if cta_sub:
            body = body.replace(closing_cta("../", heading=cfg["cta_h2"]), closing_cta("../", heading=cfg["cta_h2"], sub=cta_sub))
        pages[path] = render_page(
            title=title,
            description=desc,
            prefix="../",
            active="solutions",
            body_html=body,
        )

    industries = [
        (
            "industries/manufacturing.html",
            "Manufacturing Industry Page | BizLibrary",
            "Train for Safety. Develop for Performance.",
            dict(
                eyebrow="Manufacturing Training Platform",
                h1="Train for Safety. Develop for Performance.",
                sub="Standardize safety training, develop frontline skills, and get employees job-ready faster – all in one system built for lean HR teams supporting manufacturing.",
                secondary_label="View Our Content",
                secondary_href="../products/content-libraries.html",
                pillars=[
                    ("Workplace Safety &amp; Compliance", "Stay audit-ready with OSHA-aligned training that covers OSHA 10/30, hazard communication, fire suppression, PPE, process safety management, and more – all built by 200+ subject matter experts and aligned with OSHA, EPA, DOT, and NEC standards."),
                    ("Industrial Skills &amp; Onboarding", "Close skill gaps fast with scenario-based courses in 5S methodology, electrical safety, hydraulics, pneumatics, PLC's, and equipment reliability – available in 40+ languages for your entire workforce."),
                    ("Leadership &amp; Retention", "When experienced workers retire, who's ready to lead? Build the next generation with structured career pathing, first-time manager and supervisor development, and continuous improvement training – all on-demand and built around production schedules."),
                ],
                metrics=[("Reduce incidents", "and improve safety outcomes"), ("Build skills", "communication, leadership, and problem-solving"), ("New hires", "Get new hires productive faster")],
                quote="Trusted by manufacturing teams who need to do more with less",
                cite="Built for the Floor · Training That Looks Like Your Floor, Not a Corporate Office",
                checklist_eyebrow="Why Manufacturing Teams Choose BizLibrary",
                checklist_h2="Purpose-built for manufacturing",
                checklist_p="With built-in flexibility for classroom, mobile, and on-the-floor delivery, BizLibrary was built for the way manufacturers actually train.",
                checklist_title="1,000+ Manufacturing Courses",
                checklist_items=[
                    "Compliance Made Simple: Automated tracking across all sites.",
                    "Skills on the Floor: Training that meets workers where they are.",
                    "Mobile-First Delivery: QR-code enabled content meets learners on the floor, in the breakroom, and in team huddles.",
                    "Group &amp; Classroom Support: Facilitator mode supports shift-based group learning with built-in tracking and completion records.",
                    "OSHA &amp; HR Compliance: OSHA 10/30 certification, documented completion records, and automated compliance tracking across all sites.",
                    "Multi-Site Consistency: Whether you have 3 plants or 30, train every shift, every site, the same way – every time.",
                ],
                cta_h2="Get a personalized demo built around your training needs!",
                cta_sub="Courses filmed in real manufacturing environments – so your team sees situations they actually face on the job.",
            ),
        ),
        (
            "industries/healthcare.html",
            "Online Training Solutions for Your Healthcare Organization",
            "BizLibrary for Healthcare Organizations.",
            dict(
                eyebrow="BizLibrary for Healthcare Organizations",
                h1="Engaging and Comprehensive Online Training to Overcome Tough Business Challenges",
                sub="Even the best-run healthcare organizations face serious challenges that slow business growth and put a strain on daily operations. From productivity and employee turnover to developing current and future leaders, BizLibrary’s modern learning solutions can help you handle your everyday training needs and tackle your toughest business challenges.",
                secondary_label="Browse Library",
                secondary_href="../products/content-libraries.html",
                pillars=[
                    ("Improve Productivity", "Healthcare and hospital workers face a variety of factors throughout their day that lower productivity, from miscommunications between employees to lack of proficiency with new software. Microlearning videos can deliver quick and effective training to remedy issues like these."),
                    ("Retain Talent", "Turnover often results from employees being enticed away by competing healthcare companies. Providing high-quality, always-on development opportunities is a major factor in improving employee engagement and preventing people from taking their talent to a company that invests more in their growth."),
                    ("Develop Leadership", "Your employees may have the education to handle everyday challenges of working in healthcare, but they often lack the leadership skills that any organization needs for ongoing success. Online leadership and management training helps current and future leaders learn skills to work through daunting issues and steer the organization."),
                ],
                metrics=[("HR Compliance", "Key healthcare topic area"), ("Workplace Safety", "Key healthcare topic area"), ("Leadership and Management", "Key healthcare topic area")],
                quote="Whether it’s keeping hospital administrators up-to-date on HIPAA and HR compliance, helping doctors improve empathy and bedside manner, or training nurses how to improve communication skills, our on-demand training videos and courses fit right into the busy schedules and critical processes within your healthcare organization.",
                cite="The BizLibrary Solution",
                checklist_eyebrow="The BizLibrary Difference",
                checklist_h2="Key Healthcare Topic Areas",
                checklist_p="BizLibrary’s content library covers a variety of training and development topics needed by employees working in hospitals and healthcare, including HR compliance, workplace safety, communication skills, leadership and management, and soft skills.",
                checklist_title="Wide Range of Content",
                checklist_items=[
                    "Proactive healthcare organizations combine job-specific training with the soft skills that allow employees to bring more personable care to patients.",
                    "Variety of Formats: interactive video, microlearning, in-depth video courses, elearning courses, and ebooks.",
                    "Reinforcement: Research shows that approximately 70% of training is forgotten within 24 hours of the training event, so BizLibrary provides built-in learning reinforcement.",
                    "True Partnership: all our clients are paired with a Client Success Manager who helps identify specific challenges and align training to alleviate them.",
                ],
                cta_h2="Ready to experience a modern learning solution for your healthcare organization?",
                cta_sub="BizLibrary’s modern training solutions are designed to help you impact these challenges through high-quality content, easy-to-use learning technology, and a strategic partnership with experienced training experts.",
            ),
        ),
        (
            "industries/financial-services.html",
            "Financial Services Industry Page | BizLibrary",
            "All Your Financial Services Training. In One Platform.",
            dict(
                eyebrow="Financial Services Training Solution",
                h1="All Your Financial Services Training. In One Platform.",
                sub="Simplify compliance training, accelerate onboarding, and develop the next generation of bank, credit union, and financial services leaders — all from one LMS built for regulated industries.",
                secondary_label="See Our Content",
                secondary_href="../products/content-libraries.html",
                pillars=[
                    ("Simplify Compliance Training", "Replace fragmented compliance vendors with one platform. Assign, track, and prove completion of AML, BSA, fair lending, and cybersecurity training across every branch."),
                    ("Onboard New Employees Faster", "Get tellers, lenders, and member service reps to confident, compliant productivity in weeks, not months — with structured role-based learning paths."),
                    ("Develop Frontline Leaders", "Build branch managers and team leads who can coach, retain talent, and deliver consistent member experiences across every location."),
                ],
                metrics=[("Stay audit-ready", "with automated compliance tracking"), ("Train faster", "tellers, lenders, and frontline staff"), ("Build leaders", "retain talent, and automate career pathing")],
                quote="Trusted by regulated financial services organizations across the U.S.",
                cite="Built for the Branch · Compliance Training That Looks Like Financial Services — Not a Generic Office",
                checklist_eyebrow="Why BizLibrary",
                checklist_h2="A learning management system built for you",
                checklist_p="Built for the compliance and growth needs of mid-market financial services organizations.",
                checklist_title="Stay Audit-Ready Year-Round",
                checklist_items=[
                    "Mobile + Branch Delivery: Reach tellers, lenders, and remote staff on any device — at the branch, in the back office, or on the go between meetings.",
                    "Examiner &amp; Audit-Ready: Automated assignments, certifications, and documented completion records give you what you need for FFIEC, NCUA, OCC, FDIC, and SOC audits.",
                    "Built for Regulated Industries: Compliance training platform aligned to BSA/AML, OFAC, GLBA, fair lending, UDAAP, Reg E/CC/Z, SEC, FINRA, and state-level requirements.",
                    "Multi-Branch Consistency: Whether you have 5 branches or 500, deliver the same standardized training across every location, role, and shift.",
                ],
                cta_h2="Get a personalized demo built around your training needs!",
                cta_sub="Courses from BizLibrary Productions and OnCourse Learning built around the regulations, conversations, and risk scenarios your bank, credit union, or financial institution actually faces.",
            ),
        ),
        (
            "industries/retail.html",
            "Retail Trade | BizLibrary",
            "Retail Employee Training Built for the Sales Floor.",
            dict(
                eyebrow="Retail Trade Training Solution",
                h1="Retail Employee Training Built for the Sales Floor.",
                sub="Onboard frontline associates faster, reduce turnover, and develop better store managers — all from one mobile-first retail learning platform built for multi-location teams.",
                secondary_label="Request a Demo",
                secondary_href="../demo.html",
                pillars=[
                    ("Mobile Learning Built for Retail", "Reach frontline associates without corporate email — through mobile-responsive courses, QR codes at the time clock, text-message reminders, and kiosk access. Learning happens between customers, in the back room, or on personal devices."),
                    ("Onboarding &amp; Frontline Skills", "Get cashiers, sales associates, stock teams, and customer service reps productive faster with role-based learning paths covering customer service, cash handling, loss prevention, product knowledge, and retail safety."),
                    ("Store Manager Development", "Most retail managers are promoted from within. Build first-time manager confidence with training on coaching, delegation, performance conversations, accountability, and conflict resolution — all on demand."),
                ],
                metrics=[("5–10 minute", "Train associates between customers — in 5–10 minute increments"), ("Reduce turnover", "with faster, more confident onboarding"), ("Every location", "Deliver consistent training across every location")],
                quote="Trusted by retail and consumer goods organizations across the U.S.",
                cite="Built for the Sales Floor · Retail Staff Training That Looks Like Your Store — Not a Corporate Classroom",
                checklist_eyebrow="Why BizLibrary",
                checklist_h2="A retail LMS for chains, franchises, and specialty retailers",
                checklist_p="Built for the onboarding, retention, and compliance needs of multi-location retail organizations.",
                checklist_title="Retail compliance training, customer service, and leadership — in one platform",
                checklist_items=[
                    "Mobile + Kiosk Delivery: Reach associates without corporate email — on personal devices, store tablets, kiosks, or QR codes at the time clock. No app required.",
                    "Multi-Location Consistency: Whether you run 10 stores or 1,000, deliver standardized learning across every location, region, and franchise — with centralized reporting.",
                    "Multi-State Compliance: Harassment prevention, workplace violence, safety, and labor training kept current across every state you operate in — automatic content updates.",
                    "Customization Without IDs: Upload SOPs, add company videos, modify quizzes, and create location-specific learning — no instructional designers required.",
                ],
                cta_h2="Get a personalized demo built around your training needs!",
                cta_sub="Courses built around the customers, conversations, and pressure points your associates, cashiers, and store managers actually face every shift.",
            ),
        ),
        (
            "industries/public-sector.html",
            "Workplace Safety Training | BizLibrary",
            "Keep Your Employees Safe with BizLibrary.",
            dict(
                eyebrow="Workplace Safety",
                h1="Keep Your Employees Safe with BizLibrary",
                sub="We know that tracking and administering vital safety training can be a slow and difficult process - but it doesn't have to be. With a combination of engaging, interactive microlearning and an LMS that provides top of the line reporting capabilities, BizLibrary can help you administer and track all your workplace safety training at the click of a button.",
                secondary_label="Browse Our Library",
                secondary_href="../products/content-libraries.html",
                pillars=[
                    ("Engaging Microlearning Content", "Forget the long and boring training videos of the past – our interactive microlearning content helps your team stay focused and engaged for maximum retention. Our variety of formats and producer partners, including Vector Solutions, ensures that your team has multiple training options."),
                    ("Robust Reporting Capabilities", "BizLMS’s comprehensive reporting dashboards empower administrators to reach 100% compliance on important safety training topics. Use BizLMS to assign, schedule, track, and deliver training, plus much more – all within a single platform."),
                    ("Hybrid Training Facilitation", "Get all your learners in the same room – from anywhere in the world. Our Hybrid Classroom’s attendance tracking, video and audio capabilities, polls, and other features give administrators all the tools they need to manage both virtual and in-person training directly from BizLMS."),
                ],
                metrics=[("Safety Processes", "Emergency planning · Crisis management · Accident reporting"), ("General Safety", "Fire protection · First aid · OSHA / OHSA Compliance"), ("Safety for Construction", "Electrocution hazards · Ladder safety · PPE in construction environments")],
                quote="This [BizLibrary partnership] helped employees with their job performance, maintaining certifications, and retaining their knowledge. We also had employees looking at OSHA trainings or other trainings that they weren’t currently assigned to, but they were going on their own and looking to educate themselves.",
                cite="Anthony Billy · Navajo Tribal Utility Authority",
                checklist_eyebrow="Industry-Specific Safety Content",
                checklist_h2="How BizLibrary Helps Prevent Workplace Accidents While Reducing Costs",
                checklist_p="Work hand-in-hand with the BizLibrary Content Team to take advantage of our industry-specific safety content and specialty libraries. BizLibrary is also capable of custom-producing content specific to your business, policies, and/or equipment. Our Content Team fulfills over 100 client requests a year!",
                checklist_title="Key Topic Areas for Workplace Safety Training Programs",
                checklist_items=[
                    "Safety for Manufacturing: Creating a safe industrial workplace, slips, trips, and falls, hazard recognition",
                    "Safety for Construction: Electrocution hazards, ladder safety, PPE in construction environments",
                    "Safety for Healthcare: Lab safety, bloodborne pathogens, PPE, patient handling",
                    "Safety for Restaurants and Hospitals: Food handling safety, Hazard Analysis Critical Control Points (HACCP)",
                ],
                cta_h2="Get Started with BizLibrary",
                cta_sub="Check out our comprehensive Safety program playbook.",
            ),
        ),
    ]

    for path, title, desc, cfg in industries:
        cta_sub = cfg.pop("cta_sub", None)
        body = _solution_template(**cfg)
        if cta_sub:
            body = body.replace(closing_cta("../", heading=cfg["cta_h2"]), closing_cta("../", heading=cfg["cta_h2"], sub=cta_sub))
        pages[path] = render_page(
            title=title,
            description=desc,
            prefix="../",
            active="industries",
            body_html=body,
        )

    customers_body = f'''
<section class="hero compact">
  <div class="wrap">
    <div class="eyebrow">Success Stories</div>
    <h1>Successful BizLibrary Clients Solving Real-world L&amp;D Problems</h1>
    <p class="sub">Still not convinced? Explore stories of measurable ROI, heard directly from our clients...</p>
  </div>
</section>

{proof_rail(
    [("$800K", "Risk Mitigated"), ("25%", "More Internal Promotions"), ("+56pt", "Skill Score Jump")],
    "We went from tracking compliance in spreadsheets to having everything automated. I pulled an audit report in 30 seconds last month—something that used to take me a full day. And our team actually completes their training now.",
    "Michelle M. · Director of Training &amp; Development"
)}

{logo_bar("../", "Featured clients")}

<section class="section">
  <div class="wrap">
    <div class="card-grid two">
      <div class="card"><span class="tag">Client Story</span><h3>Condado Tacos Shares How They Increase Internal Promotions with Training</h3><a class="card-link" href="https://www.bizlibrary.com/clients/success-stories/" target="_blank" rel="noopener">Read the Story →</a></div>
      <div class="card"><span class="tag">Client Story</span><h3>Balanced Body Leverages BizLMS to Roll Out Hybrid Leadership Program</h3><a class="card-link" href="https://www.bizlibrary.com/clients/success-stories/" target="_blank" rel="noopener">Read the Story →</a></div>
      <div class="card"><span class="tag">Client Story</span><h3>ePlus Provides New Development Opportunities with BizSkills</h3><a class="card-link" href="https://www.bizlibrary.com/clients/success-stories/" target="_blank" rel="noopener">Read the Story →</a></div>
      <div class="card"><span class="tag">Client Story</span><h3>Martin Engineering Drives Learning with New Leadership Program</h3><a class="card-link" href="https://www.bizlibrary.com/clients/success-stories/" target="_blank" rel="noopener">Read the Story →</a></div>
      <div class="card"><span class="tag">Client Story</span><h3>Milo’s Tea Company Introduces Leadership Program to Fuel Growth</h3><a class="card-link" href="https://www.bizlibrary.com/clients/success-stories/" target="_blank" rel="noopener">Read the Story →</a></div>
      <div class="card"><span class="tag">Client Story</span><h3>Fujifilm Fills Skill Gaps with a Robust Learning Program</h3><a class="card-link" href="https://www.bizlibrary.com/clients/success-stories/" target="_blank" rel="noopener">Read the Story →</a></div>
      <div class="card"><span class="tag">Client Story</span><h3>Together Credit Union Transforms Its Leaders with a People-First Mindset Training Program</h3><a class="card-link" href="https://www.bizlibrary.com/clients/success-stories/" target="_blank" rel="noopener">Read the Story →</a></div>
      <div class="card"><span class="tag">Client Story</span><h3>Challenge Unlimited Delivers a High Quality and Consistent Learning Experience</h3><a class="card-link" href="https://www.bizlibrary.com/clients/success-stories/" target="_blank" rel="noopener">Read the Story →</a></div>
      <div class="card"><span class="tag">Client Story</span><h3>Intek Plastics Retain Their Employees with Career Pathing Program</h3><a class="card-link" href="https://www.bizlibrary.com/clients/success-stories/" target="_blank" rel="noopener">Read the Story →</a></div>
      <div class="card"><span class="tag">Client Story</span><h3>Navajo Tribal Utility Authority Improves Customer Service and Safety Standards</h3><a class="card-link" href="https://www.bizlibrary.com/clients/success-stories/" target="_blank" rel="noopener">Read the Story →</a></div>
      <div class="card"><span class="tag">Client Story</span><h3>City of Cleveland Modernizes Their Workforce with Online L&amp;D Programs</h3><a class="card-link" href="https://www.bizlibrary.com/clients/success-stories/" target="_blank" rel="noopener">Read the Story →</a></div>
      <div class="card"><span class="tag">Client Story</span><h3>Viamedia Prioritizes Skills Development to Create a Culture of Continuous Learning</h3><a class="card-link" href="https://www.bizlibrary.com/clients/success-stories/" target="_blank" rel="noopener">Read the Story →</a></div>
    </div>
  </div>
</section>

<section class="section canvas">
  <div class="wrap">
    <div class="sec-center">
      <div class="eyebrow">What our clients say</div>
      <h2>Trusted by L&amp;D Leaders Everywhere</h2>
    </div>
    <div class="quote-grid">
      <figure class="quote-card"><blockquote>“BizLibrary is allowing us to complete employee compliance training virtually, but also offer professional development. The platform is intuitive and the content library is constantly growing.”</blockquote><figcaption><b>Dustin H.</b><span>Learning &amp; Development Manager</span><span>Enterprise (1000+ employees)</span></figcaption></figure>
      <figure class="quote-card"><blockquote>“Our company has tried several LMS platforms before turning to BizLibrary. From implementation to today, the folks at BizLibrary have been incredibly hands on, helpful, prompt, and friendly. We truly feel like a valued customer.”</blockquote><figcaption><b>Hannah M.</b><span>Senior Training &amp; Recruiting Specialist</span><span>Mid-Market Organization</span></figcaption></figure>
      <figure class="quote-card"><blockquote>“BizLibrary fan since 2018! The off-the-shelf content is new every week, and we've never had a problem pulling course records for audit purposes. Having a dedicated client relations manager is very helpful.”</blockquote><figcaption><b>Michelle M.</b><span>Director of Training &amp; Development</span><span>Mid-Market Organization</span></figcaption></figure>
    </div>
  </div>
</section>

{closing_cta("../", heading="Talk with a BizRep to get started today!", sub="Join thousands of growing companies that trust BizLibrary to power their people. Launch in days — not months — with a team that has your back.")}
'''
    pages["customers/index.html"] = render_page(
        title="Customer Stories & Outcomes — BizLibrary",
        description="Explore verified BizLibrary customer outcomes across compliance automation, BizReady AI roleplay, and enterprise API integrations.",
        prefix="../",
        active="customers",
        body_html=customers_body,
    )

    return pages
