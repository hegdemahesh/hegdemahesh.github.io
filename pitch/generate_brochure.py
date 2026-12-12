"""
1-Page Client Pitch & Capability Brochure Generator for Technoyana / Maheshchandra Hegde
Generates:
1. pitch/Technoyana_Client_Capability_Brochure.html
2. pitch/Technoyana_Client_Capability_Brochure.pdf (Strictly 1 A4 Portrait Page via Headless Edge/Chrome)
3. pitch/preview_page_1.png (2x PNG preview via PyMuPDF)
"""

import glob
import os
import subprocess
import pymupdf

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_PATH = os.path.join(SCRIPT_DIR, "Technoyana_Client_Capability_Brochure.html")
PDF_PATH = os.path.join(SCRIPT_DIR, "Technoyana_Client_Capability_Brochure.pdf")


def generate_brochure():
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Technoyana — Applied AI, Industrial IoT &amp; 3D Engineering Brochure</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=JetBrains+Mono:wght@400;500;600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
  @page {
    size: A4 portrait;
    margin: 7.5mm 9.5mm 7.5mm 9.5mm;
  }
  * {
    box-sizing: border-box;
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
  }
  body {
    margin: 0;
    padding: 0;
    background: #ffffff;
    color: #0f172a;
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 8.6pt;
    line-height: 1.42;
    font-weight: 400;
  }
  a {
    color: inherit;
    text-decoration: none;
  }

  /* TOP HERO BANNER */
  .hero-band {
    background: #0f1115;
    color: #f5f3ef;
    border-radius: 4px;
    border-top: 4px solid #f06444;
    padding: 15px 18px 14px;
    margin-bottom: 10px;
  }
  .hero-top-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    margin-bottom: 10px;
  }
  .brand-lockup {
    display: flex;
    align-items: center;
    gap: 10px;
  }
  .brand-sub {
    font-family: 'JetBrains Mono', monospace;
    font-size: 7.4pt;
    color: #b6bac4;
    letter-spacing: 0.06em;
    text-transform: uppercase;
  }
  .est-pill {
    font-family: 'JetBrains Mono', monospace;
    font-size: 7.2pt;
    font-weight: 600;
    color: #ff7a59;
    border: 1px solid #353c4d;
    background: #161a22;
    padding: 3px 8px;
    border-radius: 3px;
    white-space: nowrap;
  }
  .hero-band h1 {
    margin: 0 0 6px;
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 22.5pt;
    font-weight: 800;
    line-height: 0.98;
    letter-spacing: -0.2px;
    text-transform: uppercase;
    color: #f5f3ef;
  }
  .hero-band h1 span {
    color: #ff7a59;
  }
  .hero-lead {
    margin: 0;
    font-size: 8.7pt;
    color: #cbd5e1;
    line-height: 1.42;
  }
  .hero-lead strong {
    color: #ffffff;
    font-weight: 600;
  }

  /* CREDIBILITY STRIP */
  .cred-strip {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
    margin-bottom: 11px;
  }
  .cred-cell {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-left: 3px solid #f06444;
    border-radius: 3px;
    padding: 6px 9px;
  }
  .cred-cell strong {
    display: block;
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 11pt;
    font-weight: 700;
    color: #0f172a;
    line-height: 1.1;
    text-transform: uppercase;
  }
  .cred-cell span {
    display: block;
    margin-top: 2px;
    font-size: 7.5pt;
    color: #475569;
    line-height: 1.25;
  }

  /* SECTION EYEBROW */
  .sec-head {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    border-bottom: 1.5px solid #0f172a;
    padding-bottom: 3px;
    margin-bottom: 8px;
  }
  .sec-head h2 {
    margin: 0;
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 12.5pt;
    font-weight: 800;
    letter-spacing: 0.03em;
    text-transform: uppercase;
    color: #0f172a;
  }
  .sec-head span {
    font-family: 'JetBrains Mono', monospace;
    font-size: 7.3pt;
    font-weight: 600;
    color: #c24124;
    text-transform: uppercase;
    letter-spacing: 0.05em;
  }

  /* 2x2 OFFERINGS GRID */
  .offerings-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 9px;
    margin-bottom: 11px;
  }
  .offer-card {
    border: 1px solid #cbd5e1;
    border-top: 3px solid #0f1115;
    border-radius: 3px;
    padding: 9px 11px;
    background: #ffffff;
    display: flex;
    flex-direction: column;
    gap: 4px;
  }
  .offer-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 6px;
  }
  .offer-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 7.4pt;
    font-weight: 600;
    color: #c24124;
    letter-spacing: 0.06em;
  }
  .offer-tag {
    font-family: 'JetBrains Mono', monospace;
    font-size: 6.9pt;
    font-weight: 600;
    color: #0369a1;
    background: #e0f2fe;
    padding: 1.5px 6px;
    border-radius: 2px;
    text-transform: uppercase;
  }
  .offer-card h3 {
    margin: 0;
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 12pt;
    font-weight: 700;
    line-height: 1.08;
    color: #0f172a;
    text-transform: uppercase;
  }
  .offer-row {
    font-size: 8.05pt;
    color: #334155;
    line-height: 1.38;
    margin: 0;
  }
  .offer-row strong {
    color: #0f172a;
    font-weight: 600;
  }
  .offer-outcome {
    margin-top: auto;
    padding-top: 4px;
    border-top: 1px dashed #cbd5e1;
    font-size: 7.95pt;
    color: #0f172a;
    line-height: 1.35;
  }
  .offer-outcome strong {
    color: #c24124;
  }

  /* 3-STEP ENGAGEMENT MODEL */
  .steps-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    margin-bottom: 11px;
  }
  .step-box {
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 3px;
    padding: 8px 10px;
  }
  .step-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 7.4pt;
    font-weight: 600;
    color: #c24124;
    margin-bottom: 2px;
    display: block;
  }
  .step-box h4 {
    margin: 0 0 3px;
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 10.8pt;
    font-weight: 700;
    color: #0f172a;
    text-transform: uppercase;
  }
  .step-box p {
    margin: 0;
    font-size: 7.9pt;
    color: #334155;
    line-height: 1.35;
  }

  /* FOOTER CTA BAND */
  .cta-footer {
    background: #0f1115;
    color: #f5f3ef;
    border-radius: 4px;
    border-left: 4px solid #f06444;
    padding: 11px 16px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 14px;
  }
  .cta-left strong {
    display: block;
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 13.5pt;
    font-weight: 800;
    letter-spacing: 0.02em;
    text-transform: uppercase;
    color: #ffffff;
    line-height: 1.05;
  }
  .cta-left span {
    display: block;
    margin-top: 2px;
    font-size: 7.9pt;
    color: #cbd5e1;
  }
  .cta-right {
    text-align: right;
    font-family: 'JetBrains Mono', monospace;
    font-size: 7.8pt;
    line-height: 1.5;
    color: #e2e8f0;
    white-space: nowrap;
  }
  .cta-right .cta-phone {
    color: #ff7a59;
    font-weight: 600;
    font-size: 8.6pt;
  }
  .cta-right .cta-links {
    color: #7dd3fc;
    font-size: 7.3pt;
  }
</style>
</head>
<body>

  <!-- HERO BANNER -->
  <header class="hero-band">
    <div class="hero-top-row">
      <div class="brand-lockup">
        <svg height="22" viewBox="0 0 342.44016 66.925781" aria-label="Technoyana Logo">
          <defs>
            <g id="tg">
              <symbol overflow="visible" id="tg-1"><path d="m 6.796875,0 h 3.234375 v -39.25 h 7.078125 v -2.90625 h -17.4375 V -39.25 h 7.125 z m 0,0"/></symbol>
              <symbol overflow="visible" id="tg-2"><path d="M 16.703125,-24.046875 H 6.671875 V -39.25 h 10.5625 v -2.90625 H 3.4375 V 0 h 14 l 0.453125,-2.84375 H 6.671875 v -18.359375 h 10.03125 z m 0,0"/></symbol>
              <symbol overflow="visible" id="tg-3"><path d="m 15.515625,-11.734375 v 1.390625 c 0,4.53125 -0.65625,8.078125 -4.75,8.078125 -3.828125,0 -5.09375,-3.21875 -5.09375,-8.46875 V -32.375 c 0,-4.296875 0.9375,-7.453125 4.890625,-7.453125 4.296875,0 4.75,3.609375 4.75,7.328125 v 1.515625 H 18.625 V -32.5 c 0,-5.296875 -1.125,-10.15625 -7.921875,-10.15625 -5.28125,0 -8.328125,3.34375 -8.328125,10.21875 v 21.578125 c 0,6.0625 1.0625,11.421875 8.328125,11.421875 7,0 8.109375,-5.234375 8.109375,-10.96875 v -1.328125 z m 0,0"/></symbol>
              <symbol overflow="visible" id="tg-4"><path d="m 3.4375,0 h 3.234375 v -21.203125 h 10.4375 V 0 h 3.234375 v -42.15625 h -3.234375 v 18.109375 H 6.671875 V -42.15625 H 3.4375 Z m 0,0"/></symbol>
              <symbol overflow="visible" id="tg-5"><path d="m 6.609375,0 v -17.421875 c 0,-7.625 -0.265625,-15.078125 -0.53125,-20.125 h 0.0625 C 7.265625,-33.125 13.859375,-9.84375 16.90625,0 h 3.890625 v -42.15625 h -3.09375 v 17.609375 c 0,6.8125 0.0625,12.75 0.328125,18.796875 H 17.890625 C 16.96875,-10.03125 10.234375,-33.0625 7.46875,-42.15625 H 3.4375 V 0 Z m 0,0"/></symbol>
              <symbol overflow="visible" id="tg-6"><path d="m 11.21875,-42.65625 c -6,0 -8.84375,3.84375 -8.84375,10.34375 v 22.28125 c 0,6.25 1.984375,10.59375 8.59375,10.59375 5.9375,0 8.90625,-3.65625 8.90625,-10.59375 V -32.375 c 0,-5.609375 -2.25,-10.28125 -8.65625,-10.28125 z m -0.125,2.828125 c 3.5,0 5.484375,2.34375 5.484375,7.640625 v 22.03125 c 0,5.859375 -1.984375,7.890625 -5.421875,7.890625 -3.296875,0 -5.484375,-2.03125 -5.484375,-7.640625 V -32.25 c 0,-5.296875 1.71875,-7.578125 5.421875,-7.578125 z m 0,0"/></symbol>
              <symbol overflow="visible" id="tg-7"><path d="m 11.296875,0 v -16.09375 c 0,-0.4375 0.0625,-0.75 0.125,-1.015625 l 8.0625,-25.046875 h -3.4375 c -2.25,7.703125 -5.421875,18.046875 -6.28125,21.515625 h -0.0625 C 8.984375,-24.046875 5.875,-33.953125 3.4375,-42.15625 H -0.125 l 8.046875,24.984375 c 0.0625,0.265625 0.140625,0.515625 0.140625,0.890625 V 0 Z m 0,0"/></symbol>
              <symbol overflow="visible" id="tg-8"><path d="M 14.453125,-14.953125 17.109375,0 H 20.46875 L 12.8125,-42.15625 H 8.125 C 8.125,-42.15625 0.796875,0 0.796875,0 H 4.09375 l 2.4375,-14.953125 z M 7.0625,-17.796875 C 8.453125,-26.5 10.171875,-36.28125 10.359375,-39.375 H 10.5 c 0.328125,3.40625 1.578125,10.84375 3.5,21.578125 z m 0,0"/></symbol>
            </g>
          </defs>
          <g fill="#f5f3ef" transform="translate(-153.15161,-477.89844)">
            <use href="#tg-1" x="153.47974" y="531.93103"/><use href="#tg-2" x="183.7964" y="531.93103"/>
            <use href="#tg-3" x="216.19318" y="531.93103"/><use href="#tg-4" x="249.75876" y="531.93103"/>
            <use href="#tg-5" x="286.76477" y="531.93103"/><use href="#tg-6" x="324.29248" y="531.93103"/>
            <use href="#tg-7" x="360.27493" y="531.93103"/><use href="#tg-5" x="437.60193" y="531.93103"/>
            <use href="#tg-8" x="475.12302" y="531.93103"/>
          </g>
          <path fill="#0070ba" d="M 234.29761,48.55468 255.62183,0 282.84839,66.92578 253.9773,28.21484 Z"/>
          <path fill="#38bdf8" d="m 253.64917,35.10156 9.1875,11.8125 -9.1875,-1.64063 -29.80078,20.01172 z"/>
        </svg>
        <span class="brand-sub">Digital Transformation Services Pvt. Ltd.</span>
      </div>
      <span class="est-pill">EST. 2021 · BENGALURU &amp; SIRSI</span>
    </div>

    <h1>Applied AI, Industrial IoT &amp; <span>3D Engineering</span> — Built for Real-World Operations</h1>
    <p class="hero-lead">
      Led by <strong>Maheshchandra Hegde</strong>, Principal Technology Architect &amp; Consulting CTO (<strong>20+ Yrs</strong> · M.S. Human Interface Design, UK · B.E. Electronics &amp; Communication). Practical, ROI-driven systems for facilities, factories, builders, and institutions.
    </p>
  </header>

  <!-- CREDIBILITY STRIP -->
  <section class="cred-strip" aria-label="Track Record">
    <div class="cred-cell">
      <strong>20+ Years</strong>
      <span>Hands-on Architecture, Electronics &amp; Software Leadership</span>
    </div>
    <div class="cred-cell">
      <strong>Enterprise Pedigree</strong>
      <span>Cisco, Philips Healthcare (ICU), CAE Simulators, UST Global</span>
    </div>
    <div class="cred-cell">
      <strong>Academic CoE</strong>
      <span>R&amp;D Collaboration with RVCE &amp; RVITM, Bengaluru</span>
    </div>
    <div class="cred-cell">
      <strong>Elastic Delivery</strong>
      <span>20+ Senior Engineering &amp; IoT Specialists On Demand</span>
    </div>
  </section>

  <!-- 4 HIGH-ROI OFFERINGS -->
  <div class="sec-head">
    <h2>Core Solutions &amp; Client Services</h2>
    <span>Practical Deployment · Zero Capex Bloat</span>
  </div>

  <section class="offerings-grid" aria-label="Solutions">
    <article class="offer-card">
      <div class="offer-top">
        <span class="offer-num">01 / BMS + IOT</span>
        <span class="offer-tag">Facilities &amp; Cold Chain</span>
      </div>
      <h3>Smart Facility, Energy &amp; Cold-Storage Monitoring</h3>
      <p class="offer-row"><strong>Ideal For:</strong> Commercial buildings, hospitals, dairy chillers &amp; spice/agri cold storages.</p>
      <p class="offer-row"><strong>What We Build:</strong> Non-proprietary Modbus/RS485 energy meters &amp; temp/humidity sensors + edge gateway + live telemetry dashboard &amp; instant WhatsApp anomaly alerts (built on Cisco award-winning BMS architecture).</p>
      <p class="offer-outcome"><strong>Business Outcome:</strong> Cuts 15–30% power waste and prevents cold-chain spoilage at a fraction of legacy BMS cost.</p>
    </article>

    <article class="offer-card">
      <div class="offer-top">
        <span class="offer-num">02 / CNC + CAD/CAM</span>
        <span class="offer-tag">Manufacturing SMEs</span>
      </div>
      <h3>SME CNC Shop Digitization &amp; CAD/CAM Automation</h3>
      <p class="offer-row"><strong>Ideal For:</strong> Precision CNC job shops, component workshops &amp; industrial fabricators.</p>
      <p class="offer-row"><strong>What We Build:</strong> Non-invasive current-clamp spindle uptime/downtime tracking (instant WhatsApp shift reports), custom CNC operator UIs, and AI-assisted STEP/drawing RFQ quoting &amp; toolpath workflows.</p>
      <p class="offer-outcome"><strong>Business Outcome:</strong> Higher machine utilization &amp; faster customer quotes without invasive PLC modifications.</p>
    </article>

    <article class="offer-card">
      <div class="offer-top">
        <span class="offer-num">03 / SPATIAL 3D</span>
        <span class="offer-tag">Builders &amp; Studios</span>
      </div>
      <h3>3D Digital Twins, Scale Models &amp; Automated 3D Pipelines</h3>
      <p class="offer-row"><strong>Ideal For:</strong> Real-estate builders, architects, industrial plants &amp; visualization/game studios.</p>
      <p class="offer-row"><strong>What We Build:</strong> Interactive browser WebGL 3D walkthroughs paired with precision 3D-printed/CNC physical models, plus <strong>Aksham3D</strong> modular 3D/PBR automation &amp; <strong>Ayam3D</strong> parametric STEP CAD synthesis.</p>
      <p class="offer-outcome"><strong>Business Outcome:</strong> ~5–10× faster 3D asset production and high-impact physical + digital buyer demos.</p>
    </article>

    <article class="offer-card">
      <div class="offer-top">
        <span class="offer-num">04 / APPLIED AI &amp; COE</span>
        <span class="offer-tag">Colleges &amp; Enterprises</span>
      </div>
      <h3>Applied AI Platforms &amp; Engineering College CoE Labs</h3>
      <p class="offer-row"><strong>Ideal For:</strong> Autonomous engineering colleges, EdTech &amp; businesses adopting production AI.</p>
      <p class="offer-row"><strong>What We Build:</strong> Turnkey AI + IoT/3D campus lab kits &amp; paid faculty/student workshops; custom RAG, vector-DB &amp; agentic workflow apps (as built for <strong>eBodhya</strong>); offline-first operational PWAs (<strong>Twitan / Shutlify</strong>).</p>
      <p class="offer-outcome"><strong>Business Outcome:</strong> Fixed-scope, production-grade delivery without full-time engineering payroll overhead.</p>
    </article>
  </section>

  <!-- 3-STEP ENGAGEMENT MODEL -->
  <div class="sec-head">
    <h2>Low-Risk 3-Step Engagement Model</h2>
    <span>Fast Validation · Predictable Delivery</span>
  </div>

  <section class="steps-grid" aria-label="Engagement Model">
    <div class="step-box">
      <span class="step-num">STEP 01</span>
      <h4>Free 30-Min Site / Tech Audit</h4>
      <p>Review your facility, shop floor, 3D workflow, or campus lab goals to pinpoint the single highest-ROI bottleneck.</p>
    </div>
    <div class="step-box">
      <span class="step-num">STEP 02</span>
      <h4>30-Day Fixed-Scope Paid Pilot</h4>
      <p>Clear milestone pricing (50% advance for any hardware/prototype components) delivering a live working system in 4 weeks.</p>
    </div>
    <div class="step-box">
      <span class="step-num">STEP 03</span>
      <h4>Rollout &amp; Monthly AMC</h4>
      <p>Expand across machines, buildings, or cohorts only after the pilot proves measurable ROI, backed by predictable support.</p>
    </div>
  </section>

  <!-- FOOTER CTA -->
  <footer class="cta-footer">
    <div class="cta-left">
      <strong>Book a Free 30-Minute Operational Audit or Pilot Discussion</strong>
      <span>Available for site visits in Bengaluru &amp; Karnataka, plus remote architecture consulting worldwide.</span>
    </div>
    <div class="cta-right">
      <div class="cta-phone">Call / WhatsApp: +91 9535253329</div>
      <div>Email: hid.mahesh@gmail.com</div>
      <div class="cta-links">technoyana.in · hegdemahesh.in · srushtilabs.com · ebodhya.in</div>
    </div>
  </footer>

</body>
</html>
"""
    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] Generated Brochure HTML at: {HTML_PATH}")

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
        print("[ERROR] No headless Edge/Chrome found.")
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
        print(f"[OK] Generated Brochure PDF ({os.path.getsize(PDF_PATH)} bytes) at: {PDF_PATH}")
        render_previews()
    else:
        print("[ERROR] Brochure PDF generation failed:", res.stderr)


def render_previews():
    for stale in glob.glob(os.path.join(SCRIPT_DIR, "preview_page_*.png")):
        os.remove(stale)

    doc = pymupdf.open(PDF_PATH)
    page_count = len(doc)
    print(f"[OK] Brochure PDF page count: {page_count}")
    matrix = pymupdf.Matrix(2.0, 2.0)
    for idx, page in enumerate(doc, start=1):
        pix = page.get_pixmap(matrix=matrix, alpha=False)
        out_png = os.path.join(SCRIPT_DIR, f"preview_page_{idx}.png")
        pix.save(out_png)
        print(f"[OK] Rendered brochure preview: {out_png}")
    doc.close()


if __name__ == "__main__":
    generate_brochure()
