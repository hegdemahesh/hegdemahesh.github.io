"""
Resume Generator for Maheshchandra Hegde
Generates:
1. CV_maheshchandra_hegde.html (Clean HTML5 print source)
2. CV_maheshchandra_hegde.pdf (2-Page A4 Vector PDF via Headless Edge/Chrome)
3. CV_maheshchandra_hegde.docx (2-Page A4 Native Microsoft Word via python-docx)
4. preview_page_1.png, preview_page_2.png (Rendered PNG previews via PyMuPDF)

Positioning: Principal Technology Architect | Consulting CTO | Spatial AI & Enterprise Systems
Target: Remote consulting, fractional CTO advisory, enterprise architecture & strategic partnerships
"""

import glob
import os
import subprocess
import pymupdf
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_PATH = os.path.join(SCRIPT_DIR, "CV_maheshchandra_hegde.html")
PDF_PATH = os.path.join(SCRIPT_DIR, "CV_maheshchandra_hegde.pdf")
DOCX_PATH = os.path.join(SCRIPT_DIR, "CV_maheshchandra_hegde.docx")


# ==============================================================================
# 1. HTML, VECTOR PDF & PREVIEW GENERATOR
# ==============================================================================
def generate_html_and_pdf():
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Maheshchandra Hegde — Principal Technology Architect &amp; Consulting CTO</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
  @page {
    size: A4 portrait;
    margin: 10.5mm 12.5mm 10.5mm 12.5mm;
  }
  * {
    box-sizing: border-box;
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
  }
  body {
    font-family: 'Plus Jakarta Sans', 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    color: #1e293b;
    line-height: 1.42;
    font-size: 9pt;
    font-weight: 400;
    margin: 0;
    padding: 0;
    background: #ffffff;
  }
  code {
    font-family: inherit;
    font-weight: 500;
  }
  a {
    color: #0369a1;
    text-decoration: none;
    font-weight: 500;
  }
  a:hover {
    text-decoration: underline;
  }

  /* HEADER */
  .header-card {
    border-bottom: 2px solid #0369a1;
    padding-bottom: 7px;
    margin-bottom: 8px;
  }
  .header-top {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    gap: 12px;
  }
  .header-card h1 {
    font-size: 19pt;
    font-weight: 700;
    margin: 0;
    color: #0f172a;
    letter-spacing: -0.4px;
  }
  .header-badge {
    font-size: 8pt;
    font-weight: 600;
    color: #0369a1;
    background: #e0f2fe;
    padding: 2px 8px;
    border-radius: 3px;
    white-space: nowrap;
  }
  .header-headline {
    font-size: 10.3pt;
    font-weight: 600;
    color: #0369a1;
    margin: 2px 0 4px 0;
  }
  .header-meta {
    font-size: 8.3pt;
    color: #475569;
    line-height: 1.45;
  }
  .header-meta strong {
    font-weight: 600;
    color: #0f172a;
  }

  /* SECTION TITLES */
  h2.section-title {
    color: #0f172a;
    font-size: 9.6pt;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.65px;
    border-bottom: 1.5px solid #0369a1;
    padding-bottom: 2.5px;
    margin-top: 10px;
    margin-bottom: 6px;
    page-break-after: avoid;
  }

  /* SUMMARY */
  .summary-text {
    font-size: 8.9pt;
    color: #334155;
    line-height: 1.44;
    margin: 0 0 7px 0;
    text-align: left;
  }
  .summary-text strong {
    font-weight: 600;
    color: #0f172a;
  }

  /* SKILLS MATRIX */
  .skills-container {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 6px 10px;
    margin-bottom: 8px;
  }
  .skill-group {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-left: 3px solid #0369a1;
    border-radius: 4px;
    padding: 5.5px 8.5px;
    page-break-inside: avoid;
  }
  .skill-group strong {
    display: block;
    font-size: 8.6pt;
    font-weight: 700;
    color: #0f172a;
    margin-bottom: 2px;
  }
  .skill-group span {
    font-size: 8.2pt;
    color: #334155;
    line-height: 1.35;
    display: block;
  }

  /* EXPERIENCE ITEMS */
  .exp-item {
    margin-bottom: 8px;
    page-break-inside: avoid;
  }
  .exp-header {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    gap: 8px;
    margin-bottom: 1.5px;
  }
  .exp-role {
    font-size: 9.4pt;
    font-weight: 700;
    color: #0f172a;
  }
  .exp-company {
    font-size: 9.4pt;
    font-weight: 600;
    color: #0369a1;
  }
  .exp-tenure {
    font-size: 8.3pt;
    font-weight: 500;
    color: #475569;
    white-space: nowrap;
  }
  .exp-subhead {
    font-size: 8.2pt;
    color: #475569;
    margin-bottom: 3px;
  }
  ul.exp-bullets {
    margin: 2px 0 4px 14px;
    padding: 0;
  }
  ul.exp-bullets li {
    font-size: 8.7pt;
    color: #334155;
    line-height: 1.4;
    margin-bottom: 2.5px;
  }
  ul.exp-bullets li strong {
    font-weight: 600;
    color: #0f172a;
  }

  /* COMPACT PRIOR ROLES */
  .compact-list {
    margin: 3px 0 6px 14px;
    padding: 0;
  }
  .compact-list li {
    font-size: 8.55pt;
    color: #334155;
    line-height: 1.4;
    margin-bottom: 3.5px;
  }
  .compact-list li strong {
    font-weight: 600;
    color: #0f172a;
  }

  /* EDUCATION & AWARDS */
  .two-col-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
  }
  .edu-card, .award-card {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 4px;
    padding: 6px 9px;
    margin-bottom: 5px;
    page-break-inside: avoid;
  }
  .edu-card h4, .award-card h4 {
    margin: 0 0 2px 0;
    font-size: 8.7pt;
    color: #0f172a;
    font-weight: 700;
  }
  .edu-card p, .award-card p {
    margin: 0;
    font-size: 8.2pt;
    color: #475569;
    line-height: 1.36;
  }

  .page-break {
    page-break-before: always;
  }
</style>
</head>
<body>

<!-- HEADER -->
<header class="header-card">
  <div class="header-top">
    <h1>MAHESHCHANDRA HEGDE</h1>
    <span class="header-badge">20+ Years Experience · Remote Consulting &amp; Architecture</span>
  </div>
  <div class="header-headline">Principal Technology Architect | Consulting CTO | Spatial AI &amp; Enterprise Systems</div>
  <div class="header-meta">
    <strong>Bengaluru, India</strong> &nbsp;|&nbsp;
    <span>+91 9535253329</span> &nbsp;|&nbsp;
    <a href="mailto:hid.mahesh@gmail.com">hid.mahesh@gmail.com</a><br>
    Portfolio: <a href="https://hegdemahesh.in" target="_blank">hegdemahesh.in</a> &nbsp;|&nbsp;
    Studio: <a href="https://technoyana.in" target="_blank">technoyana.in</a> &nbsp;|&nbsp;
    3D AI: <a href="https://srushtilabs.com" target="_blank">srushtilabs.com</a> &nbsp;|&nbsp;
    EdTech AI: <a href="https://ebodhya.in" target="_blank">ebodhya.in</a> &nbsp;|&nbsp;
    LinkedIn: <a href="https://www.linkedin.com/in/maheshchandrahegde/" target="_blank">linkedin.com/in/maheshchandrahegde</a>
  </div>
</header>

<!-- EXECUTIVE SUMMARY -->
<section>
  <h2 class="section-title">Executive Profile</h2>
  <p class="summary-text">
    <strong>Principal Technology Architect and Consulting CTO</strong> with <strong>20+ years</strong> of hands-on experience designing distributed cloud platforms, enterprise web architectures, and production AI/3D systems. Combining an <strong>M.S. in Computing (Human Interface Design, UK)</strong> with a <strong>B.E. in Electronics &amp; Communication</strong>, I partner with global teams and startups on <strong>remote architectural consulting, fractional CTO leadership, and end-to-end product delivery</strong>—spanning RAG &amp; agentic AI workflows, containerized microservices, high-throughput telemetry (60 FPS clinical &amp; stadium systems), and spatial 3D pipelines.
  </p>
</section>

<!-- CORE COMPETENCIES -->
<section>
  <h2 class="section-title">Enterprise Architecture &amp; Technical Capabilities</h2>
  <div class="skills-container">
    <div class="skill-group">
      <strong>System Design &amp; Enterprise Architecture</strong>
      <span>HLD/LLD, Distributed Systems, Microservices, Micro-Frontends, Load Balancing, Message Queues &amp; Async Workers, Event-Driven Architecture, Strangler-Fig Modernization</span>
    </div>
    <div class="skill-group">
      <strong>AI Leadership &amp; Generative AI Engineering</strong>
      <span>AI Strategy &amp; Roadmaps, RAG Pipelines, Vector Databases, Agentic Workflows, Structured Tool-Calling &amp; Guardrails, Prompt Chaining, Generative 3D &amp; Parametric CAD AI</span>
    </div>
    <div class="skill-group">
      <strong>Cloud, Containerization &amp; Performance</strong>
      <span>Docker &amp; Multi-Stage Containerization, AWS (EC2, ECS, S3, CloudFront), GCP/Firebase, CI/CD (GitHub Actions, GitLab CI), Performance Profiling, Web Workers, Zero-Leak Uptime, Offline PWAs</span>
    </div>
    <div class="skill-group">
      <strong>Full-Stack, Data &amp; Spatial 3D</strong>
      <span>TypeScript, React, Next.js, Angular, LitElement Web Components, Node.js (Express, NestJS), Python, PostgreSQL, MongoDB, GraphQL, gRPC, Three.js / WebGL, Blender Automation, WCAG 2.1/2.2 AA, RBAC/MFA</span>
    </div>
  </div>
</section>

<!-- CURRENT LEADERSHIP & CONSULTING VENTURES -->
<section>
  <h2 class="section-title">Current Leadership, Ventures &amp; Strategic Partnerships</h2>

  <div class="exp-item">
    <div class="exp-header">
      <div>
        <span class="exp-role">Founder &amp; Principal Technology Architect</span> —
        <span class="exp-company">Technoyana Digital Transformation Services Pvt. Ltd.</span>
      </div>
      <span class="exp-tenure">Apr 2025 – Present · Founding: May 2021 – Oct 2023</span>
    </div>
    <div class="exp-subhead">Bengaluru &amp; Sirsi, India · Revived Operations (Apr 2025 – Present) &amp; Founding Phase (May 2021 – Oct 2023) (<a href="https://technoyana.in" target="_blank">technoyana.in</a>) · Elastic Distributed Consultant Model</div>
    <ul class="exp-bullets">
      <li>Operate an independent engineering practice and product lab leveraging an <strong>elastic talent network of 20+ senior IT consultants</strong> engaged on demand (non-employee contractor model) alongside an academic R&amp;D Center of Excellence with <strong>RVCE &amp; RVITM</strong>.</li>
      <li><strong>SrushtiLabs — Aksham3D (<a href="https://srushtilabs.com/aksham3d/" target="_blank">srushtilabs.com/aksham3d/</a>)</strong>: Architected an AI modular 3D asset &amp; mesh platform featuring automated Blender remeshing, automated PBR baking (<em>Chitra PBR</em>), and game-ready <code>glTF</code>/<code>FBX</code> export for Unreal Engine, Unity, and WebGL—compressing environment blockout, retopology, and PBR texturing from multi-hour manual workflows into minutes (<strong>~5–10× faster game &amp; visualization prototyping</strong>) and cutting browser WebGL memory by <strong>~80%</strong> via object pooling and resource disposal.</li>
      <li><strong>SrushtiLabs — Ayam3D (<a href="https://ayam3d.in" target="_blank">ayam3d.in</a>)</strong>: Built a deterministic parametric AI CAD &amp; constraint modeling engine converting text prompts and sketches into exact B-Rep solids, feature trees, and engineering <code>STEP</code> files in seconds, eliminating polygon cleanup overhead.</li>
      <li><strong>Twitan Sports SaaS (<a href="https://twitan.com" target="_blank">twitan.com</a>) &amp; Industrial Systems</strong>: Delivered <strong>Shutlify</strong> (Badminton OS) and <strong>Twicket</strong> with offline-first IndexedDB write-ahead logging and async sync ensuring <strong>100% courtside scoring continuity</strong> at venues like HBL Sirsi; engineered CNC machine controller UIs, CAD/CAM toolpath automation, real-time WebGL 3D digital twins, and escrow-backed settlement apps.</li>
    </ul>
  </div>

  <div class="exp-item">
    <div class="exp-header">
      <div>
        <span class="exp-role">Consulting CTO &amp; Equity Technical Partner (Part-Time)</span> —
        <span class="exp-company">eBodhya Technologies Private Limited</span>
      </div>
      <span class="exp-tenure">2026 – Present</span>
    </div>
    <div class="exp-subhead">Bengaluru, India · Strategic Partnership via Technoyana (<a href="https://ebodhya.in" target="_blank">ebodhya.in</a>) · Active Development &amp; Initial Client Onboarding</div>
    <ul class="exp-bullets">
      <li>Partnering on a part-time equity and revenue-share basis (non-salaried consulting model) to architect an AI-powered <strong>Academic Operating System</strong> across CBSE, ICSE/ISC, and IB curricula—unifying 5 modules: <strong>Content Studio, Educator Workspace, Academic Analytics, Remediation System, and Group Management</strong>—currently onboarding its initial cohort of institutional clients.</li>
      <li>Architected curriculum-aligned <strong>RAG pipelines, vector databases, and agentic AI workflows</strong> with structured schema guardrails, rubric-based evaluation, and teacher-in-the-loop approval; engineered containerized microservices, async job queues, load-balanced APIs, and CI/CD automation.</li>
    </ul>
  </div>
</section>

<div class="page-break"></div>

<!-- ENTERPRISE & CONSULTING EXPERIENCE -->
<section>
  <h2 class="section-title">Enterprise &amp; Consulting Experience</h2>

  <div class="exp-item">
    <div class="exp-header">
      <div>
        <span class="exp-role">Senior Technical Lead (React / Node.js)</span> —
        <span class="exp-company">Cyient Limited / Philips Healthcare</span>
      </div>
      <span class="exp-tenure">Nov 2023 – Mar 2025</span>
    </div>
    <div class="exp-subhead">Bengaluru, India · Philips IntelliSpace Critical Care &amp; Anesthesia (ICCA) · Full-Time Enterprise Engagement</div>
    <ul class="exp-bullets">
      <li>Led web-tier architecture for Philips ICCA clinical software deployed in 24/7 hospital ICUs and anesthesia departments globally.</li>
      <li>Offloaded 50Hz streaming patient telemetry into <strong>Web Workers</strong> with virtualized canvas rendering, sustaining a locked <strong>60 FPS and zero memory leaks</strong> under continuous bedside operation while enforcing MFA, RBAC, XSS prevention, and strict HIPAA/PHI compliance.</li>
    </ul>
  </div>

  <div class="exp-item">
    <div class="exp-header">
      <div>
        <span class="exp-role">Associate Project Manager &amp; Senior Systems Analyst</span> —
        <span class="exp-company">UST Global / Cisco Systems</span>
      </div>
      <span class="exp-tenure">Feb 2015 – Feb 2019</span>
    </div>
    <div class="exp-subhead">Bengaluru, India &amp; Global Stadium Deployments · Cisco Stadium Vision Director (4 Years Dedicated Tenure)</div>
    <ul class="exp-bullets">
      <li>Executed a 4-year incremental <strong>Strangler-Fig modernization</strong> of Cisco Stadium Vision Director from Adobe Flash/Flex to modular Angular and React micro-frontends via inter-runtime bridges—delivering sprint-by-sprint upgrades with <strong>zero downtime</strong> across international sporting venues.</li>
      <li>Managed cross-functional agile squads and earned three consecutive <strong>UST Global Certificates of Excellence (2015, 2016, 2018)</strong>.</li>
    </ul>
  </div>

  <h2 class="section-title">Selected Prior Roles (2011 – 2020)</h2>
  <ul class="compact-list">
    <li><strong>Ness Digital Engineering — Development Lead</strong> (Oct 2019 – Apr 2020): Architected an Angular/TypeScript/Node.js entertainment management SPA on AWS with WCAG 2.1 AA compliance and automated CI/CD production delivery.</li>
    <li><strong>Moonraft Innovation Labs (UST Global) — User Interface Architect</strong> (May 2019 – Jul 2019): Engineered a cross-framework npm UI Design System (LitElement Web Components, React, Angular) eliminating squad duplication, plus an Ionic/Angular guest app for TLC Group of Hotels.</li>
    <li><strong>InnoBrik Software Technologies — Co-Founder &amp; Technical Leader</strong> (Feb 2011 – Jan 2015): Co-founded startup practice, directing product architecture, technology evaluation, and full-cycle web/mobile delivery for early-stage ventures.</li>
    <li><strong>ThoughtFocus Technologies — UI Architect &amp; Tech Lead</strong> (Oct 2011 – Mar 2014): Architected an interactive 3D Aftermarket Parts Explorer spanning millions of industrial SKUs, rapid prototyping pipelines, and dairy logistics apps.</li>
  </ul>

  <h2 class="section-title">Earlier Foundational Experience (2004 – 2011)</h2>
  <ul class="compact-list">
    <li><strong>Independent Consultant — Cisco Systems &amp; Vodafone</strong> (Apr 2008 – Feb 2011): Built the Cisco Campus Unified BMS Facility Dashboard (AHUs, chillers, power telemetry), earning a <strong>Cisco Certificate of Appreciation (2010)</strong>, plus Vodafone network dashboards.</li>
    <li><strong>CAE Simulation Technologies — Visual Database Developer</strong> (Sep 2007 – Apr 2008): Engineered synthetic 3D terrain models and procedural runway textures for military/civil flight simulators at locked 60 FPS budgets.</li>
    <li><strong>Cognizant Technology Solutions — Programmer Analyst Trainee</strong> (Apr 2004 – Dec 2004): Maintained mainframe, COBOL, and DB2 systems for the DUNSLINK commercial credit platform.</li>
  </ul>
</section>

<!-- EDUCATION & AWARDS -->
<section>
  <div class="two-col-grid">
    <div>
      <h2 class="section-title">Education</h2>
      <div class="edu-card">
        <h4>Master of Science (M.S.) in Computing</h4>
        <p><strong>Robert Gordon University</strong>, Aberdeen, Scotland, UK (2005 – 2006) · Specialization: Human Interface Design &amp; Development</p>
      </div>
      <div class="edu-card">
        <h4>Bachelor of Engineering (B.E.) in ECE</h4>
        <p><strong>Bapuji Institute of Engineering &amp; Technology (BIET)</strong>, Davanagere, India (1999 – 2003) · Electronics &amp; Communication</p>
      </div>
    </div>
    <div>
      <h2 class="section-title">Key Honors &amp; Recognition</h2>
      <div class="award-card">
        <h4>UST Global Certificates of Excellence (2015, 2016, 2018)</h4>
        <p>Triple recognition for technical leadership, zero-downtime modernization, and client delivery on Cisco Stadium Vision.</p>
      </div>
      <div class="award-card">
        <h4>Cisco Certificate of Appreciation (2010)</h4>
        <p>Awarded for UX design and engineering excellence on the Cisco Campus Unified BMS Facility Dashboard.</p>
      </div>
    </div>
  </div>
</section>

</body>
</html>
"""
    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Generated HTML at: {HTML_PATH}")

    browser_exe = None
    for candidate in [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    ]:
        if os.path.exists(candidate):
            browser_exe = candidate
            break

    if not browser_exe:
        print("[WARN] No headless Edge/Chrome found. PDF skipped.")
        return

    cmd = [
        browser_exe,
        "--headless",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={PDF_PATH}",
        HTML_PATH,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if os.path.exists(PDF_PATH) and os.path.getsize(PDF_PATH) > 0:
        print(f"[OK] Generated PDF ({os.path.getsize(PDF_PATH)} bytes) at: {PDF_PATH}")
        render_pdf_previews()
    else:
        print("[ERROR] PDF generation failed:", res.stderr)


def render_pdf_previews():
    for stale in glob.glob(os.path.join(SCRIPT_DIR, "preview_page_*.png")):
        os.remove(stale)

    doc = pymupdf.open(PDF_PATH)
    page_count = len(doc)
    print(f"[OK] PDF page count: {page_count}")
    matrix = pymupdf.Matrix(2.0, 2.0)
    for idx, page in enumerate(doc, start=1):
        pix = page.get_pixmap(matrix=matrix, alpha=False)
        out_png = os.path.join(SCRIPT_DIR, f"preview_page_{idx}.png")
        pix.save(out_png)
        print(f"[OK] Rendered preview: {out_png}")
    doc.close()


# ==============================================================================
# 2. MICROSOFT WORD (.DOCX) GENERATOR (A4, NO PHOTO, 2-PAGE COMPACT)
# ==============================================================================
def set_cell_margins(cell, top=60, bottom=60, left=80, right=80):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for side, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def add_heading_with_bottom_border(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(7)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text.upper())
    run.bold = True
    run.font.name = "Segoe UI"
    run.font.size = Pt(9.5)
    run.font.color.rgb = RGBColor(15, 23, 42)

    pPr = p._p.get_or_add_pPr()
    pBdr = parse_xml(
        r'<w:pBdr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        r'<w:bottom w:val="single" w:sz="10" w:space="3" w:color="0369A1"/>'
        r"</w:pBdr>"
    )
    pPr.append(pBdr)
    return p


def add_bullet_item(doc, title, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_before = Pt(0.5)
    p.paragraph_format.space_after = Pt(1.8)
    p.paragraph_format.line_spacing = 1.12
    if title:
        r_title = p.add_run(title)
        r_title.bold = True
        r_title.font.name = "Segoe UI"
        r_title.font.size = Pt(8.6)
        r_title.font.color.rgb = RGBColor(15, 23, 42)
    if text:
        r_text = p.add_run(text)
        r_text.font.name = "Segoe UI"
        r_text.font.size = Pt(8.6)
        r_text.font.color.rgb = RGBColor(51, 65, 85)


def add_job_header(doc, role, company, tenure, subhead):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(5)
    p.paragraph_format.space_after = Pt(0.5)
    p.paragraph_format.keep_with_next = True

    r1 = p.add_run(f"{role} — ")
    r1.bold = True
    r1.font.name = "Segoe UI"
    r1.font.size = Pt(9.2)
    r1.font.color.rgb = RGBColor(15, 23, 42)

    r2 = p.add_run(company)
    r2.bold = True
    r2.font.name = "Segoe UI"
    r2.font.size = Pt(9.2)
    r2.font.color.rgb = RGBColor(3, 105, 161)

    r3 = p.add_run(f"  ({tenure})")
    r3.font.name = "Segoe UI"
    r3.font.size = Pt(8.3)
    r3.font.color.rgb = RGBColor(71, 85, 105)

    if subhead:
        p_sub = doc.add_paragraph()
        p_sub.paragraph_format.space_before = Pt(0)
        p_sub.paragraph_format.space_after = Pt(1.5)
        p_sub.paragraph_format.keep_with_next = True
        r_sub = p_sub.add_run(subhead)
        r_sub.font.name = "Segoe UI"
        r_sub.font.size = Pt(8.1)
        r_sub.italic = True
        r_sub.font.color.rgb = RGBColor(71, 85, 105)


def generate_docx():
    doc = Document()

    # A4 Portrait (8.27 x 11.69 in), compact margins
    for section in doc.sections:
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)
        section.top_margin = Inches(0.42)
        section.bottom_margin = Inches(0.42)
        section.left_margin = Inches(0.5)
        section.right_margin = Inches(0.5)

    # HEADER (No Photo)
    p_name = doc.add_paragraph()
    p_name.paragraph_format.space_before = Pt(0)
    p_name.paragraph_format.space_after = Pt(1)
    r_name = p_name.add_run("MAHESHCHANDRA HEGDE")
    r_name.font.name = "Segoe UI"
    r_name.font.size = Pt(18)
    r_name.bold = True
    r_name.font.color.rgb = RGBColor(15, 23, 42)
    r_badge = p_name.add_run("   [20+ Years Experience · Remote Consulting & Architecture]")
    r_badge.font.name = "Segoe UI"
    r_badge.font.size = Pt(8.5)
    r_badge.bold = True
    r_badge.font.color.rgb = RGBColor(3, 105, 161)

    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(2)
    r_title = p_title.add_run(
        "Principal Technology Architect | Consulting CTO | Spatial AI & Enterprise Systems"
    )
    r_title.font.name = "Segoe UI"
    r_title.font.size = Pt(10)
    r_title.bold = True
    r_title.font.color.rgb = RGBColor(3, 105, 161)

    p_contact = doc.add_paragraph()
    p_contact.paragraph_format.space_before = Pt(0)
    p_contact.paragraph_format.space_after = Pt(4)
    p_contact.paragraph_format.line_spacing = 1.18
    r_c1 = p_contact.add_run("Bengaluru, India  |  +91 9535253329  |  hid.mahesh@gmail.com\n")
    r_c1.font.name = "Segoe UI"
    r_c1.font.size = Pt(8.5)
    r_c1.font.color.rgb = RGBColor(51, 65, 85)
    r_c2 = p_contact.add_run(
        "Portfolio: hegdemahesh.in  |  Studio: technoyana.in  |  3D AI: srushtilabs.com  |  EdTech AI: ebodhya.in  |  LinkedIn: linkedin.com/in/maheshchandrahegde"
    )
    r_c2.font.name = "Segoe UI"
    r_c2.font.size = Pt(8.3)
    r_c2.font.color.rgb = RGBColor(3, 105, 161)
    pPr = p_contact._p.get_or_add_pPr()
    pBdr = parse_xml(
        r'<w:pBdr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        r'<w:bottom w:val="single" w:sz="14" w:space="4" w:color="0369A1"/>'
        r"</w:pBdr>"
    )
    pPr.append(pBdr)

    # EXECUTIVE PROFILE
    add_heading_with_bottom_border(doc, "Executive Profile")
    p_sum = doc.add_paragraph()
    p_sum.paragraph_format.space_before = Pt(1)
    p_sum.paragraph_format.space_after = Pt(4)
    p_sum.paragraph_format.line_spacing = 1.15
    r_sb = p_sum.add_run("Principal Technology Architect and Consulting CTO ")
    r_sb.bold = True
    r_sb.font.name = "Segoe UI"
    r_sb.font.size = Pt(8.7)
    r_sb.font.color.rgb = RGBColor(15, 23, 42)
    r_st = p_sum.add_run(
        "with 20+ years of hands-on experience designing distributed cloud platforms, enterprise web architectures, and production AI/3D systems. Combining an M.S. in Computing (Human Interface Design, UK) with a B.E. in Electronics & Communication, I partner with global teams and startups on remote architectural consulting, fractional CTO leadership, and end-to-end product delivery—spanning RAG & agentic AI workflows, containerized microservices, high-throughput telemetry (60 FPS clinical & stadium systems), and spatial 3D pipelines."
    )
    r_st.font.name = "Segoe UI"
    r_st.font.size = Pt(8.7)
    r_st.font.color.rgb = RGBColor(51, 65, 85)

    # CORE CAPABILITIES
    add_heading_with_bottom_border(doc, "Enterprise Architecture & Technical Capabilities")
    skills = [
        (
            "System Design & Enterprise Architecture: ",
            "HLD/LLD, Distributed Systems, Microservices, Micro-Frontends, Load Balancing, Message Queues & Async Workers, Event-Driven Architecture, Strangler-Fig Modernization",
        ),
        (
            "AI Leadership & Generative AI Engineering: ",
            "AI Strategy & Roadmaps, RAG Pipelines, Vector Databases, Agentic Workflows, Structured Tool-Calling & Guardrails, Prompt Chaining, Generative 3D & Parametric CAD AI",
        ),
        (
            "Cloud, Containerization & Performance: ",
            "Docker & Multi-Stage Containerization, AWS (EC2, ECS, S3, CloudFront), GCP/Firebase, CI/CD (GitHub Actions, GitLab CI), Performance Profiling, Web Workers, Zero-Leak Uptime, Offline PWAs",
        ),
        (
            "Full-Stack, Data & Spatial 3D: ",
            "TypeScript, React, Next.js, Angular, LitElement Web Components, Node.js (Express, NestJS), Python, PostgreSQL, MongoDB, GraphQL, gRPC, Three.js / WebGL, Blender Automation, WCAG 2.1/2.2 AA, RBAC/MFA",
        ),
    ]
    for cat, items in skills:
        add_bullet_item(doc, cat, items)

    # CURRENT LEADERSHIP, VENTURES & PARTNERSHIPS
    add_heading_with_bottom_border(doc, "Current Leadership, Ventures & Strategic Partnerships")
    add_job_header(
        doc,
        "Founder & Principal Technology Architect",
        "Technoyana Digital Transformation Services Pvt. Ltd.",
        "Apr 2025 – Present · Founding Phase: May 2021 – Oct 2023",
        "Bengaluru & Sirsi, India · Revived Operations (Apr 2025 – Present) & Founding Phase (May 2021 – Oct 2023) (technoyana.in) · Elastic Distributed Consultant Model",
    )
    add_bullet_item(
        doc,
        "",
        "Operate an independent engineering practice and product lab leveraging an elastic talent network of 20+ senior IT consultants engaged on demand (non-employee contractor model) alongside an academic R&D Center of Excellence with RVCE & RVITM.",
    )
    add_bullet_item(
        doc,
        "SrushtiLabs — Aksham3D (srushtilabs.com/aksham3d/): ",
        "Architected an AI modular 3D asset & mesh platform featuring automated Blender remeshing, automated PBR baking (Chitra PBR), and game-ready glTF/FBX export for Unreal Engine, Unity, and WebGL—compressing environment blockout, retopology, and PBR texturing from multi-hour manual workflows into minutes (~5–10× faster game & visualization prototyping) and cutting browser WebGL memory by ~80% via object pooling and resource disposal.",
    )
    add_bullet_item(
        doc,
        "SrushtiLabs — Ayam3D (ayam3d.in): ",
        "Built a deterministic parametric AI CAD & constraint modeling engine converting text prompts and sketches into exact B-Rep solids, feature trees, and engineering STEP files in seconds, eliminating polygon cleanup overhead.",
    )
    add_bullet_item(
        doc,
        "Twitan Sports SaaS (twitan.com) & Industrial Systems: ",
        "Delivered Shutlify (Badminton OS) and Twicket with offline-first IndexedDB write-ahead logging and async sync ensuring 100% courtside scoring continuity at venues like HBL Sirsi; engineered CNC machine controller UIs, CAD/CAM toolpath automation, real-time WebGL 3D digital twins, and escrow-backed settlement apps.",
    )

    add_job_header(
        doc,
        "Consulting CTO & Equity Technical Partner (Part-Time)",
        "eBodhya Technologies Private Limited",
        "2026 – Present",
        "Bengaluru, India · Strategic Partnership via Technoyana (ebodhya.in) · Active Development & Initial Client Onboarding",
    )
    add_bullet_item(
        doc,
        "",
        "Partnering on a part-time equity and revenue-share basis (non-salaried consulting model) to architect an AI-powered Academic Operating System across CBSE, ICSE/ISC, and IB curricula—unifying 5 modules: Content Studio, Educator Workspace, Academic Analytics, Remediation System, and Group Management—currently onboarding its initial cohort of institutional clients.",
    )
    add_bullet_item(
        doc,
        "",
        "Architected curriculum-aligned RAG pipelines, vector databases, and agentic AI workflows with structured schema guardrails, rubric-based evaluation, and teacher-in-the-loop approval; engineered containerized microservices, async job queues, load-balanced APIs, and CI/CD automation.",
    )

    # PAGE 2: ENTERPRISE & CONSULTING EXPERIENCE
    doc.add_page_break()
    add_heading_with_bottom_border(doc, "Enterprise & Consulting Experience")

    add_job_header(
        doc,
        "Senior Technical Lead (React / Node.js)",
        "Cyient Limited / Philips Healthcare",
        "Nov 2023 – Mar 2025",
        "Bengaluru, India · Philips IntelliSpace Critical Care & Anesthesia (ICCA) · Full-Time Enterprise Engagement",
    )
    add_bullet_item(
        doc,
        "",
        "Led web-tier architecture for Philips ICCA clinical software deployed in 24/7 hospital ICUs and anesthesia departments globally.",
    )
    add_bullet_item(
        doc,
        "",
        "Offloaded 50Hz streaming patient telemetry into Web Workers with virtualized canvas rendering, sustaining a locked 60 FPS and zero memory leaks under continuous bedside operation while enforcing MFA, RBAC, XSS prevention, and strict HIPAA/PHI compliance.",
    )

    add_job_header(
        doc,
        "Associate Project Manager & Senior Systems Analyst",
        "UST Global / Cisco Systems",
        "Feb 2015 – Feb 2019",
        "Bengaluru, India & Global Stadium Deployments · Cisco Stadium Vision Director (4 Years Dedicated Tenure)",
    )
    add_bullet_item(
        doc,
        "",
        "Executed a 4-year incremental Strangler-Fig modernization of Cisco Stadium Vision Director from Adobe Flash/Flex to modular Angular and React micro-frontends via inter-runtime bridges—delivering sprint-by-sprint upgrades with zero downtime across international sporting venues.",
    )
    add_bullet_item(
        doc,
        "",
        "Managed cross-functional agile squads and earned three consecutive UST Global Certificates of Excellence (2015, 2016, 2018).",
    )

    # SELECTED PRIOR ROLES (2011 - 2020)
    add_heading_with_bottom_border(doc, "Selected Prior Roles (2011 – 2020)")
    add_bullet_item(
        doc,
        "Ness Digital Engineering — Development Lead (Oct 2019 – Apr 2020): ",
        "Architected an Angular/TypeScript/Node.js entertainment management SPA on AWS with WCAG 2.1 AA compliance and automated CI/CD production delivery.",
    )
    add_bullet_item(
        doc,
        "Moonraft Innovation Labs (UST Global) — User Interface Architect (May 2019 – Jul 2019): ",
        "Engineered a cross-framework npm UI Design System (LitElement Web Components, React, Angular) eliminating squad duplication, plus an Ionic/Angular guest app for TLC Group of Hotels.",
    )
    add_bullet_item(
        doc,
        "InnoBrik Software Technologies — Co-Founder & Technical Leader (Feb 2011 – Jan 2015): ",
        "Co-founded startup practice, directing product architecture, technology evaluation, and full-cycle web/mobile delivery for early-stage ventures.",
    )
    add_bullet_item(
        doc,
        "ThoughtFocus Technologies — UI Architect & Tech Lead (Oct 2011 – Mar 2014): ",
        "Architected an interactive 3D Aftermarket Parts Explorer spanning millions of industrial SKUs, rapid prototyping pipelines, and dairy logistics apps.",
    )

    # EARLIER FOUNDATIONAL EXPERIENCE (2004 - 2011)
    add_heading_with_bottom_border(doc, "Earlier Foundational Experience (2004 – 2011)")
    add_bullet_item(
        doc,
        "Independent Consultant — Cisco Systems & Vodafone (Apr 2008 – Feb 2011): ",
        "Built the Cisco Campus Unified BMS Facility Dashboard (AHUs, chillers, power telemetry), earning a Cisco Certificate of Appreciation (2010), plus Vodafone network dashboards.",
    )
    add_bullet_item(
        doc,
        "CAE Simulation Technologies — Visual Database Developer (Sep 2007 – Apr 2008): ",
        "Engineered synthetic 3D terrain models and procedural runway textures for military/civil flight simulators at locked 60 FPS budgets.",
    )
    add_bullet_item(
        doc,
        "Cognizant Technology Solutions — Programmer Analyst Trainee (Apr 2004 – Dec 2004): ",
        "Maintained mainframe, COBOL, and DB2 systems for the DUNSLINK commercial credit platform.",
    )

    # EDUCATION & HONORS
    add_heading_with_bottom_border(doc, "Education & Key Honors")
    edu_table = doc.add_table(rows=1, cols=2)
    edu_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    edu_table.autofit = False
    for col in edu_table.columns:
        col.width = Inches(3.6)
        for cell in col.cells:
            cell.width = Inches(3.6)

    c_edu, c_awd = edu_table.rows[0].cells[0], edu_table.rows[0].cells[1]
    set_cell_margins(c_edu, top=20, bottom=20, left=20, right=40)
    set_cell_margins(c_awd, top=20, bottom=20, left=40, right=20)

    p_e = c_edu.paragraphs[0]
    p_e.paragraph_format.space_before = Pt(0)
    p_e.paragraph_format.space_after = Pt(2)
    r1 = p_e.add_run("Master of Science (M.S.) in Computing\n")
    r1.bold = True
    r1.font.name = "Segoe UI"
    r1.font.size = Pt(8.7)
    r1.font.color.rgb = RGBColor(15, 23, 42)
    r2 = p_e.add_run(
        "Robert Gordon University, Aberdeen, Scotland, UK (2005–2006) · Human Interface Design & Development\n\n"
    )
    r2.font.name = "Segoe UI"
    r2.font.size = Pt(8.1)
    r2.font.color.rgb = RGBColor(71, 85, 105)

    r3 = p_e.add_run("Bachelor of Engineering (B.E.) in ECE\n")
    r3.bold = True
    r3.font.name = "Segoe UI"
    r3.font.size = Pt(8.7)
    r3.font.color.rgb = RGBColor(15, 23, 42)
    r4 = p_e.add_run(
        "Bapuji Institute of Engineering & Technology (BIET), Davanagere (1999–2003) · Electronics & Communication"
    )
    r4.font.name = "Segoe UI"
    r4.font.size = Pt(8.1)
    r4.font.color.rgb = RGBColor(71, 85, 105)

    p_a = c_awd.paragraphs[0]
    p_a.paragraph_format.space_before = Pt(0)
    p_a.paragraph_format.space_after = Pt(2)
    ra1 = p_a.add_run("UST Global Certificates of Excellence (2015, 2016, 2018)\n")
    ra1.bold = True
    ra1.font.name = "Segoe UI"
    ra1.font.size = Pt(8.7)
    ra1.font.color.rgb = RGBColor(15, 23, 42)
    ra2 = p_a.add_run(
        "Triple recognition for technical leadership, zero-downtime modernization, and delivery on Cisco Stadium Vision.\n\n"
    )
    ra2.font.name = "Segoe UI"
    ra2.font.size = Pt(8.1)
    ra2.font.color.rgb = RGBColor(71, 85, 105)

    ra3 = p_a.add_run("Cisco Certificate of Appreciation (2010)\n")
    ra3.bold = True
    ra3.font.name = "Segoe UI"
    ra3.font.size = Pt(8.7)
    ra3.font.color.rgb = RGBColor(15, 23, 42)
    ra4 = p_a.add_run(
        "Awarded for UX design and engineering excellence on the Cisco Campus Unified BMS Facility Dashboard."
    )
    ra4.font.name = "Segoe UI"
    ra4.font.size = Pt(8.1)
    ra4.font.color.rgb = RGBColor(71, 85, 105)

    candidates = [
        DOCX_PATH,
        os.path.join(SCRIPT_DIR, "CV_maheshchandra_hegde_updated.docx"),
        os.path.join(SCRIPT_DIR, "CV_maheshchandra_hegde_v2.docx"),
        os.path.join(SCRIPT_DIR, "CV_maheshchandra_hegde_v3.docx"),
    ]
    for path in candidates:
        try:
            doc.save(path)
            if path == DOCX_PATH:
                print(f"[OK] Generated DOCX ({os.path.getsize(path)} bytes) at: {path}")
            else:
                print(f"[NOTE] Primary DOCX is locked by Word. Saved updated file to: {path}")
            return
        except PermissionError:
            continue
    print("[WARN] All DOCX target files are locked by Microsoft Word. Close Word and re-run to update .docx.")


def main():
    print("=" * 60)
    print("  MAHESHCHANDRA HEGDE - 2-PAGE RESUME BUILD PIPELINE")
    print("  Formats: HTML -> 2-Page A4 Vector PDF + PNG Previews + DOCX")
    print("=" * 60)
    generate_html_and_pdf()
    generate_docx()
    print("\nGeneration completed successfully!")


if __name__ == "__main__":
    main()
