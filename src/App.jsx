import React, { useEffect, useRef, useState } from 'react';
import maheshLogo from '../maheshLogo.svg';
import maheshPortrait from '../maheshBgRemoved01.png';
import nessLogo from '../ness.png';
import moonraftLogo from '../moonraft.png';
import ustLogo from '../UST.png';
import ciscoLogo from '../cisco.png';
import philipsLogo from '../philips.png';
import thoughtfocusLogo from '../thoughtfocusbig.png';
import caeLogo from '../cae.png';
import TechnoyanaLogo from './TechnoyanaLogo';

const EMAIL_ADDRESS = 'hid.mahesh@gmail.com';
const PHONE_NUMBER = '+91 9535253329';
const PHONE_HREF = 'tel:+919535253329';
const LINKEDIN_URL = 'https://www.linkedin.com/in/maheshchandrahegde/';

const navItems = [
  { id: 'ventures', label: 'Ventures' },
  { id: 'capabilities', label: 'Capabilities' },
  { id: 'experience', label: 'Experience' },
  { id: 'contact', label: 'Contact' },
];

const trustedOrganizations = [
  { name: 'Cisco', logo: ciscoLogo },
  { name: 'Philips Healthcare', logo: philipsLogo },
  { name: 'UST Global', logo: ustLogo },
  { name: 'Ness', logo: nessLogo },
  { name: 'Moonraft', logo: moonraftLogo },
  { name: 'ThoughtFocus', logo: thoughtfocusLogo },
  { name: 'CAE', logo: caeLogo },
];

const ventures = [
  {
    index: '01',
    name: 'Technoyana',
    role: 'Founder & Principal Architect',
    summary:
      'Independent product lab & elastic consulting studio (20+ senior IT network; industrial CNC, WebGL digital twins, cloud SaaS).',
    href: 'https://technoyana.in/',
    domain: 'technoyana.in',
  },
  {
    index: '02',
    name: 'SrushtiLabs — Aksham3D & Ayam3D',
    role: 'Spatial AI & 3D Lab',
    summary:
      'Generative modular 3D pipelines (~5–10× faster game & viz prototyping) and deterministic parametric AI CAD.',
    href: 'https://srushtilabs.com/',
    domain: 'srushtilabs.com',
  },
  {
    index: '03',
    name: 'eBodhya',
    role: 'Consulting CTO & Equity Partner',
    summary:
      'Board-agnostic AI Academic OS powered by curriculum-aware RAG, vector DBs, and agentic workflows.',
    href: 'https://ebodhya.in/',
    domain: 'ebodhya.in',
  },
  {
    index: '04',
    name: 'Twitan — Shutlify & Twicket',
    role: 'Sports SaaS Studio',
    summary:
      'Offline-first PWA tournament and live court scoring platforms built for 100% venue continuity.',
    href: 'https://twitan.com/',
    domain: 'twitan.com',
  },
];

const capabilities = [
  {
    index: '01',
    title: 'AI & Agentic Systems',
    stack: 'AI Strategy, RAG Pipelines, Vector Databases, Agentic Workflows, Structured Guardrails',
  },
  {
    index: '02',
    title: 'Spatial AI & 3D Web',
    stack: 'Aksham3D, Ayam3D, Three.js, WebGL, Blender Automation, PBR Pipelines, Digital Twins',
  },
  {
    index: '03',
    title: 'Enterprise Architecture',
    stack: 'System Design (HLD/LLD), Docker, Microservices, Load Balancing, Message Queues, AWS & GCP',
  },
  {
    index: '04',
    title: 'Mission-Critical Web',
    stack: 'React, TypeScript, Next.js, Angular, Node.js, Offline PWAs, WCAG AA',
  },
];

const experienceLedger = [
  {
    period: 'Apr 2025 – Present',
    org: 'Technoyana & SrushtiLabs (Revived Operations)',
    detail: 'Founder & Principal Architect; elastic 20+ consultant network, Aksham3D, Ayam3D, RVCE/RVITM CoE & Twitan SaaS.',
  },
  {
    period: '2026 – Present',
    org: 'eBodhya Technologies',
    detail: 'Consulting CTO & Equity Partner; RAG/agentic Academic OS onboarding initial institutional clients.',
  },
  {
    period: 'Nov 2023 – Mar 2025',
    org: 'Cyient / Philips Healthcare',
    detail: 'Senior Technical Lead (Full-Time); 24/7 ICU clinical telemetry (Web Workers, 60 FPS, zero memory leaks, HIPAA/MFA).',
  },
  {
    period: 'May 2021 – Oct 2023',
    org: 'Technoyana Digital Transformation Services (Founding Phase)',
    detail: 'Co-Founder & Principal Architect; custom SaaS, fintech, CNC controller UIs & client product delivery.',
  },
  {
    period: 'Feb 2015 – Feb 2019',
    org: 'UST Global / Cisco Systems',
    detail: 'Associate PM & Sr. Analyst; 4-year zero-downtime Strangler-Fig migration of Cisco Stadium Vision; 3× Excellence Awards.',
  },
  {
    period: '2004 – 2020',
    org: 'Ness · Moonraft · InnoBrik · ThoughtFocus · Cisco BMS · CAE · Cognizant',
    detail: 'Enterprise UI design systems (LitElement), 3D flight simulators & Cisco Appreciation Award (2010).',
  },
];

function ThemeIcon({ theme }) {
  if (theme === 'dark') {
    return (
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.9" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <circle cx="12" cy="12" r="4.5" />
        <path d="M12 2v2.5M12 19.5V22M4.93 4.93l1.77 1.77M17.3 17.3l1.77 1.77M2 12h2.5M19.5 12H22M4.93 19.07l1.77-1.77M17.3 6.7l1.77-1.77" />
      </svg>
    );
  }
  return (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.9" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      <path d="M21 12.8A8.5 8.5 0 1 1 11.2 3a6.8 6.8 0 0 0 9.8 9.8Z" />
    </svg>
  );
}

export default function App() {
  const [theme, setTheme] = useState(() => {
    if (typeof document !== 'undefined' && document.documentElement.dataset.theme === 'light') {
      return 'light';
    }
    return 'dark';
  });
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [activeSection, setActiveSection] = useState('home');
  const [showBackToTop, setShowBackToTop] = useState(false);
  const [statusMessage, setStatusMessage] = useState('');

  const menuToggleRef = useRef(null);

  useEffect(() => {
    document.documentElement.dataset.theme = theme;
    try {
      localStorage.setItem('theme', theme);
    } catch {
      // Ignore storage errors in restricted environments
    }
  }, [theme]);

  useEffect(() => {
    const onScroll = () => {
      const y = window.scrollY || document.documentElement.scrollTop;
      setShowBackToTop(y > 520);
    };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
    return () => window.removeEventListener('scroll', onScroll);
  }, []);

  useEffect(() => {
    const ids = ['home', 'ventures', 'capabilities', 'experience', 'contact'];
    const els = ids.map((id) => document.getElementById(id)).filter(Boolean);
    if (!els.length || typeof IntersectionObserver === 'undefined') {
      return undefined;
    }

    const observer = new IntersectionObserver(
      (entries) => {
        const visible = entries
          .filter((entry) => entry.isIntersecting)
          .sort((a, b) => b.intersectionRatio - a.intersectionRatio);
        if (visible.length > 0) {
          setActiveSection(visible[0].target.id);
        }
      },
      { rootMargin: '-25% 0px -55% 0px', threshold: [0.1, 0.35, 0.6] },
    );

    els.forEach((el) => observer.observe(el));
    return () => observer.disconnect();
  }, []);

  useEffect(() => {
    const onResize = () => {
      if (window.innerWidth > 860) {
        setMobileMenuOpen(false);
      }
    };
    const onKeyDown = (event) => {
      if (event.key === 'Escape' && mobileMenuOpen) {
        setMobileMenuOpen(false);
        menuToggleRef.current?.focus();
      }
    };
    window.addEventListener('resize', onResize);
    window.addEventListener('keydown', onKeyDown);
    return () => {
      window.removeEventListener('resize', onResize);
      window.removeEventListener('keydown', onKeyDown);
    };
  }, [mobileMenuOpen]);

  const toggleTheme = () => {
    setTheme((prev) => {
      const next = prev === 'dark' ? 'light' : 'dark';
      setStatusMessage(`Switched to ${next} mode.`);
      return next;
    });
  };

  const handleBackToTop = () => {
    const prefersReducedMotion = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
    window.scrollTo({
      top: 0,
      behavior: prefersReducedMotion ? 'auto' : 'smooth',
    });
    const heading = document.getElementById('hero-heading');
    if (heading) {
      heading.setAttribute('tabindex', '-1');
      heading.focus({ preventScroll: true });
    }
  };

  const logoTextColor = theme === 'dark' ? '#f5f3ef' : '#121418';

  return (
    <div className="site-root">
      <div className="sr-only" role="status" aria-live="polite">
        {statusMessage}
      </div>

      <a href="#main-content" className="skip-link">
        Skip to main content
      </a>

      {/* Minimal Full-Width Sticky Topbar */}
      <header className="topbar">
        <a className="brand" href="#home" aria-label="Maheshchandra Hegde, home">
          <img
            src={maheshLogo}
            alt=""
            aria-hidden="true"
            className="brand-logo"
            width="28"
            height="28"
          />
          <span className="brand-word">MAHESHCHANDRA HEGDE</span>
        </a>

        <nav
          id="primary-nav-drawer"
          className={`nav-drawer ${mobileMenuOpen ? 'is-open' : ''}`}
          aria-label="Primary navigation"
        >
          <ul className="nav-links">
            {navItems.map((item) => {
              const isActive = activeSection === item.id;
              return (
                <li key={item.id}>
                  <a
                    href={`#${item.id}`}
                    className={isActive ? 'is-active' : undefined}
                    aria-current={isActive ? 'location' : undefined}
                    onClick={() => setMobileMenuOpen(false)}
                  >
                    {item.label}
                  </a>
                </li>
              );
            })}
          </ul>
        </nav>

        <div className="topbar-actions">
          <button
            type="button"
            className="theme-btn"
            onClick={toggleTheme}
            aria-pressed={theme === 'dark'}
            aria-label={theme === 'dark' ? 'Switch to light mode' : 'Switch to dark mode'}
          >
            <ThemeIcon theme={theme} />
          </button>

          <a href="#contact" className="split-cta">
            <span className="split-cta-arrow" aria-hidden="true">→</span>
            <span className="split-cta-text">LET’S TALK</span>
          </a>

          <button
            ref={menuToggleRef}
            type="button"
            className="menu-toggle"
            aria-expanded={mobileMenuOpen}
            aria-controls="primary-nav-drawer"
            aria-label={mobileMenuOpen ? 'Close navigation menu' : 'Open navigation menu'}
            onClick={() => setMobileMenuOpen((prev) => !prev)}
          >
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true">
              {mobileMenuOpen ? (
                <>
                  <path d="M6 6l12 12" />
                  <path d="M18 6L6 18" />
                </>
              ) : (
                <>
                  <path d="M4 7h16" />
                  <path d="M4 12h16" />
                  <path d="M4 17h16" />
                </>
              )}
            </svg>
          </button>
        </div>
      </header>

      <main id="main-content" tabIndex="-1">
        {/* Full-Viewport Editorial Hero */}
        <section className="hero" id="home" aria-labelledby="hero-heading">
          {/* Portrait Stage Layer */}
          <div className="hero-backdrop" aria-hidden="true">
            <div className="hero-orb"></div>
            <img
              src={maheshPortrait}
              alt=""
              className="hero-portrait"
              loading="eager"
              width="520"
              height="620"
            />
            <div className="hero-vignette"></div>
          </div>

          <div className="hero-inner">
            <div className="hero-copy">
              <p className="hero-eyebrow">
                <span className="eyebrow-dot" aria-hidden="true"></span>
                PRINCIPAL ARCHITECT · CONSULTING CTO · 20+ YRS
              </p>

              <h1 id="hero-heading" className="hero-statement">
                <span className="tone-bright">ARCHITECTING</span>{' '}
                <span className="tone-dim">AI SYSTEMS,</span>
                <br />
                <span className="tone-dim">SPATIAL 3D &amp;</span>{' '}
                <span className="tone-bright">ENTERPRISE SCALE</span>
              </h1>

              <p className="hero-lead">
                Remote CTO consulting, RAG &amp; agentic AI, modular 3D (Aksham3D, Ayam3D), and scalable systems via Technoyana &amp; eBodhya.
              </p>

              <div className="hero-cta-row">
                <a href={PHONE_HREF} className="btn btn-accent">
                  <span>CALL ME FOR HIRE</span>
                  <span aria-hidden="true">→</span>
                </a>
                <a href="#contact" className="btn btn-outline">
                  CONNECT WITH ME
                </a>
              </div>

              <div className="hero-inline-links">
                <a href={LINKEDIN_URL} target="_blank" rel="noopener noreferrer">
                  LINKEDIN <span aria-hidden="true">↗</span>
                  <span className="sr-only"> (opens in new tab)</span>
                </a>
                <span className="inline-sep" aria-hidden="true">·</span>
                <a href={`mailto:${EMAIL_ADDRESS}`}>{EMAIL_ADDRESS}</a>
              </div>
            </div>
          </div>

          {/* Giant Full-Width Display Name & Hire Stamp */}
          <div className="hero-bottom-stage">
            <a href="#contact" className="hero-hire-stamp">
              HIRE ME NOW
            </a>
            <div className="hero-giant-name" aria-hidden="true">
              <span>MAHESH</span>
              <span>HEGDE</span>
            </div>
          </div>
        </section>

        {/* Trusted Enterprise Strip */}
        <section className="trusted-strip" aria-label="Trusted by teams at">
          <span className="trusted-label">TRUSTED BY TEAMS AT</span>
          <ul className="trusted-list">
            {trustedOrganizations.map((org) => (
              <li key={org.name} className="trusted-item">
                <span className="trusted-logo-plate">
                  <img src={org.logo} alt={org.name} loading="lazy" />
                </span>
              </li>
            ))}
          </ul>
        </section>

        {/* 01 / Ventures & Partnerships */}
        <section className="band" id="ventures" aria-labelledby="ventures-heading">
          <div className="band-header">
            <p className="band-eyebrow">01 / VENTURES &amp; PARTNERSHIPS</p>
            <h2 id="ventures-heading" className="band-title">WHAT I BUILD</h2>
          </div>

          <ol className="venture-list">
            {ventures.map((item) => (
              <li key={item.index} className="venture-row">
                <span className="venture-index">{item.index}</span>
                <div className="venture-identity">
                  <h3>{item.name}</h3>
                  <span className="venture-role">{item.role}</span>
                </div>
                <p className="venture-summary">{item.summary}</p>
                <a
                  href={item.href}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="venture-link"
                >
                  <span>{item.domain}</span>
                  <span aria-hidden="true">↗</span>
                  <span className="sr-only"> (opens in new tab)</span>
                </a>
              </li>
            ))}
          </ol>
        </section>

        {/* 02 / Core Capabilities */}
        <section className="band" id="capabilities" aria-labelledby="capabilities-heading">
          <div className="band-header">
            <p className="band-eyebrow">02 / SERVICES &amp; CAPABILITIES</p>
            <h2 id="capabilities-heading" className="band-title">HOW I HELP</h2>
          </div>

          <div className="capabilities-grid">
            {capabilities.map((cap) => (
              <article key={cap.index} className="capability-col">
                <span className="capability-index">{cap.index}</span>
                <h3>{cap.title}</h3>
                <p>{cap.stack}</p>
              </article>
            ))}
          </div>
        </section>

        {/* 03 / Selected Experience Ledger */}
        <section className="band" id="experience" aria-labelledby="experience-heading">
          <div className="band-header">
            <p className="band-eyebrow">03 / 20+ YEARS TRACK RECORD</p>
            <h2 id="experience-heading" className="band-title">SELECTED EXPERIENCE</h2>
          </div>

          <ol className="ledger-list">
            {experienceLedger.map((row) => (
              <li key={`${row.period}-${row.org}`} className="ledger-row">
                <span className="ledger-period">{row.period}</span>
                <strong className="ledger-org">{row.org}</strong>
                <p className="ledger-detail">{row.detail}</p>
              </li>
            ))}
          </ol>
        </section>

        {/* Bold Full-Width Call-to-Action */}
        <section className="cta-band" id="contact" aria-labelledby="contact-heading">
          <div className="cta-band-inner">
            <p className="band-eyebrow">04 / DIRECT ENGAGEMENT</p>
            <h2 id="contact-heading" className="cta-headline">
              AVAILABLE FOR REMOTE CONSULTING, FRACTIONAL CTO &amp; TECHNICAL PARTNERSHIPS.
            </h2>

            <div className="cta-actions">
              <a href={PHONE_HREF} className="btn btn-accent">
                <span>CALL ME FOR HIRE — {PHONE_NUMBER}</span>
                <span aria-hidden="true">→</span>
              </a>
              <a href={`mailto:${EMAIL_ADDRESS}`} className="btn btn-outline">
                CONNECT VIA EMAIL
              </a>
              <a
                href={LINKEDIN_URL}
                target="_blank"
                rel="noopener noreferrer"
                className="btn btn-outline"
              >
                <span>LINKEDIN</span>
                <span aria-hidden="true">↗</span>
                <span className="sr-only"> (opens in new tab)</span>
              </a>
            </div>
          </div>
        </section>
      </main>

      {/* Ultra-Clean Single-Row Footer */}
      <footer className="footer">
        <div className="footer-brand">
          <TechnoyanaLogo height={20} textColor={logoTextColor} />
          <span className="footer-copy">
            © {new Date().getFullYear()} Maheshchandra Hegde · Bengaluru, India
          </span>
        </div>

        <nav className="footer-nav" aria-label="Ventures and profiles">
          <ul>
            <li>
              <a href="https://technoyana.in/" target="_blank" rel="noopener noreferrer">
                technoyana.in <span className="sr-only">(opens in new tab)</span>
              </a>
            </li>
            <li>
              <a href="https://srushtilabs.com/" target="_blank" rel="noopener noreferrer">
                srushtilabs.com <span className="sr-only">(opens in new tab)</span>
              </a>
            </li>
            <li>
              <a href="https://ebodhya.in/" target="_blank" rel="noopener noreferrer">
                ebodhya.in <span className="sr-only">(opens in new tab)</span>
              </a>
            </li>
            <li>
              <a href="https://twitan.com/" target="_blank" rel="noopener noreferrer">
                twitan.com <span className="sr-only">(opens in new tab)</span>
              </a>
            </li>
          </ul>
        </nav>
      </footer>

      {showBackToTop && (
        <button
          type="button"
          className="back-to-top"
          onClick={handleBackToTop}
          aria-label="Back to top"
        >
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
            <path d="M12 19V5" />
            <path d="M5 12l7-7 7 7" />
          </svg>
        </button>
      )}
    </div>
  );
}
