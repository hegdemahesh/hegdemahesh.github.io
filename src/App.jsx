import React, { useEffect, useRef, useState } from 'react';
import maheshLogo from '../maheshLogo.svg';
import maheshPortrait from '../maheshBgRemoved01.png';
import nessLogo from '../ness.png';
import moonraftLogo from '../moonraft.png';
import ustLogo from '../UST.png';
import ciscoLogo from '../cisco.png';
import thoughtfocusLogo from '../thoughtfocusbig.png';
import caeLogo from '../cae.png';
import linkedinLogo from '../logo-linkedin.svg';
import TechnoyanaLogo from './TechnoyanaLogo';

const EMAIL_ADDRESS = 'hid.mahesh@gmail.com';
const PHONE_NUMBER = '+91 9535253329';
const PHONE_HREF = 'tel:+919535253329';
const LINKEDIN_URL = 'https://www.linkedin.com/in/maheshchandrahegde/';

const navItems = [
  { id: 'ventures', label: 'Ventures' },
  { id: 'recent-posts', label: 'Recent Posts' },
  { id: 'expertise', label: 'Expertise' },
  { id: 'experience', label: 'Experience' },
  { id: 'contact', label: 'Get In Touch', isCta: true },
];

const executiveMetrics = [
  { value: '18+ Years', label: 'Tech Leadership' },
  { value: '3', label: 'Ventures & Divisions' },
  { value: '4×', label: 'Cisco & UST Awards' },
];

const clientLogos = [
  ['Cisco', ciscoLogo],
  ['UST Global', ustLogo],
  ['Ness Digital Engineering', nessLogo],
  ['Moonraft Innovation Labs', moonraftLogo],
  ['ThoughtFocus', thoughtfocusLogo],
  ['CAE Simulators', caeLogo],
];

const flagshipDivisions = [
  {
    name: 'Technoyana Digital Transformation Services',
    subtitle: 'Private Limited (Est. 2021) · Co-Founder & Technology Leader',
    badge: 'Core Powerhouse & Incubator',
    description:
      'Directing product architecture, AI-assisted engineering, and creative technology vision. Leading distributed development of industrial software, CNC machine interfaces, microfinance platforms, and 3D architectural applications.',
    pillars: [
      'Scalable Cloud Architecture',
      'Firebase, Node.js & React',
      'Distributed Engineering Models',
      'HCI Design Systems',
    ],
    website: 'https://technoyana.in/',
    websiteLabel: 'technoyana.in',
  },
  {
    name: 'Srushtilabs',
    subtitle: 'A Technoyana Division · Founder & Creative Technologist',
    badge: 'Spatial AI & 3D Tech',
    description:
      'Pioneering AI-assisted modular 3D asset generation and spatial computing workflows. Architecting game-ready, low-poly pipelines optimized for WebGL, Unreal Engine, and Unity with automated retopology and PBR textures.',
    pillars: [
      'Aksham3d (Modular 3D Assets)',
      'Generative AI Pipelines',
      'Unreal Engine & Unity Optimization',
      'ayam3d Exploratory R&D',
    ],
    website: 'https://srushtilabs.com',
    websiteLabel: 'srushtilabs.com',
  },
  {
    name: 'Twitan',
    subtitle: 'A Technoyana Division · Founder & Product Design Lead',
    badge: 'Sports SaaS Studio',
    description:
      'High-reliability operational SaaS studio for tournament directors, academies, and live match scoring. Engineered Shutlify (Badminton OS) and Twicket (Cricket Engine) with multi-role permissions and offline-capable PWAs.',
    pillars: [
      'Shutlify (Badminton OS)',
      'Twicket (Cricket Scoring)',
      'Automated Bracket Generators',
      'Venue-Ready Offline PWAs',
    ],
    website: 'https://twitan.com',
    websiteLabel: 'twitan.com',
  },
];

const technoyanaPosts = [
  {
    id: 'news-1',
    date: 'August 1, 2026',
    dateTime: '2026-08-01',
    category: 'Product & R&D Update',
    author: 'SrushtiLabs Team',
    title: 'SrushtiLabs Showcases Aksham3d for Game-Ready 3D Asset Bundles',
    summary:
      'Technoyana Private Limited powers Aksham3d under SrushtiLabs, delivering low-poly modular 3D assets for Unreal Engine & Unity. Game developers and 3D artists can generate, retopologize, and export optimized assets within minutes.',
    tag: 'Aksham3d · ayam3d R&D',
    link: 'https://srushtilabs.com/aksham3d/',
    linkLabel: 'Explore Aksham3d',
  },
  {
    id: 'news-2',
    date: 'July 15, 2026',
    dateTime: '2026-07-15',
    category: 'Corporate News',
    author: 'Leadership Team',
    title: 'Technoyana Engineering Updates & Product Roadmap',
    summary:
      'Overview of recent achievements in custom product engineering, cloud infrastructure, and enterprise SaaS solutions. Expanding development and scaling core architectures across Twitan and SrushtiLabs suites.',
    tag: 'Cloud & Enterprise SaaS',
    link: 'https://technoyana.in/',
    linkLabel: 'Read on Technoyana.in',
  },
  {
    id: 'news-3',
    date: 'June 20, 2026',
    dateTime: '2026-06-20',
    category: 'Product Update',
    author: 'Sports Tech Team',
    title: 'Twitan Sports Suite Introduces Shutlify & Twicket Platforms',
    summary:
      'Engineered by Technoyana, Twitan provides operational software including Shutlify for badminton tournament management and Twicket for cricket match scoring, engineered with offline PWA reliability for low-connectivity venues.',
    tag: 'Shutlify · Twicket OS',
    link: 'https://twitan.com',
    linkLabel: 'Visit Twitan.com',
  },
];

const careerRoles = [
  {
    role: 'Senior Technology Lead',
    company: 'Cyient',
    period: 'Nov 2023 – Mar 2025',
    duration: '1 yr 5 mos',
    location: 'Bangalore Urban (Hybrid)',
    categories: ['enterprise', 'leadership'],
    description:
      'Spearheaded the design and development of a web-based patient monitoring platform for Philips, optimized for intensive care (ICU) and critical care units (CCU), enabling real-time clinical decision support and hospital infrastructure integration.',
  },
  {
    role: 'Lead - Development',
    company: 'Ness Digital Engineering',
    period: 'Oct 2019 – Apr 2020',
    duration: '7 mos',
    location: 'Bengaluru Area',
    categories: ['enterprise', 'leadership'],
    description:
      'Architected frontend infrastructure and led Angular enterprise applications development adhering to stringent accessibility and security standards while guiding UI engineering best practices.',
  },
  {
    role: 'User Interface Architect',
    company: 'Moonraft Innovation Labs',
    period: 'May 2019 – Jul 2019',
    duration: '3 mos',
    location: 'Bengaluru Area',
    categories: ['enterprise'],
    description:
      'Led development of mobile and web applications for premier hospitality clients and engineered a cross-platform UI design system using web components (LitElement).',
  },
  {
    role: 'Associate Project Manager & Senior Systems Analyst',
    company: 'UST Global / CISCO',
    period: 'Feb 2015 – Feb 2019',
    duration: '4 yrs 1 mo',
    location: 'Bangalore & Cisco Campus',
    categories: ['enterprise', 'leadership'],
    description:
      'Consultant at Cisco Systems designing intelligent facility dashboards, rich data visualizations, and enterprise management interfaces with high-performance real-time telemetry.',
  },
  {
    role: 'Co-Founder & Technology Leader',
    company: 'InnoBrik Software Technologies',
    period: 'Feb 2011 – Oct 2014',
    duration: '3 yrs 9 mos',
    location: 'Bangalore',
    categories: ['leadership'],
    description:
      'Co-founded and scaled startup engineering teams, architecting custom web and mobile products from initial concept to commercial launch.',
  },
  {
    role: 'Consultant : UX/UI Tech Lead & Independent Consultant',
    company: 'ThoughtFocus & Consulting Practice',
    period: 'Apr 2008 – Mar 2014',
    duration: '6 yrs',
    location: 'Bangalore',
    categories: ['enterprise', 'leadership'],
    description:
      'Delivered creative data visualizations, rich internet applications, and dashboards for clients including Vodafone, Cisco, and DGLogik.',
  },
  {
    role: 'Visual Database Developer',
    company: 'CAE',
    period: 'Sep 2007 – Apr 2008',
    duration: '8 mos',
    location: 'Bangalore',
    categories: ['enterprise'],
    description:
      'Engineered high-fidelity 3D terrain and visual databases for civil and military flight simulators.',
  },
];

const experienceFilters = [
  { id: 'all', label: 'All Roles' },
  { id: 'leadership', label: 'Leadership & Founding' },
  { id: 'enterprise', label: 'Enterprise & Architecture' },
];

const expertisePillars = [
  {
    id: 'spatial',
    title: 'Spatial Computing & 3D',
    summary: 'Real-time rendering, modular 3D pipelines, and automated geometry preparation.',
    skills: [
      'WebGL',
      'WebGPU',
      'Unreal Engine',
      'Unity',
      'Blender',
      '3ds Max',
      'Modular Asset Bundles',
      'PBR & Automated Retopology',
    ],
  },
  {
    id: 'ai',
    title: 'Generative AI & Tooling',
    summary: 'Production AI workflows transforming creative prompts into structured assets.',
    skills: [
      'AI 3D Generation Workflows',
      'Aksham3d',
      'ayam3d Generative R&D',
      'Prompt & Asset Synthesis Pipelines',
    ],
  },
  {
    id: 'frontend',
    title: 'Frontend & Systems Architecture',
    summary: 'Accessible, component-driven web platforms built for scale and longevity.',
    skills: [
      'React',
      'TypeScript',
      'Next.js',
      'Angular',
      'LitElement Web Components',
      'Design Systems',
      'State Management',
    ],
  },
  {
    id: 'cloud',
    title: 'Cloud & Scalable SaaS',
    summary: 'Resilient distributed backends, real-time sync, and offline-capable web apps.',
    skills: [
      'Firebase',
      'Node.js',
      'Serverless',
      'Offline PWAs',
      'Real-Time Sync',
      'Multi-Role Permissions',
      'Microservices',
    ],
  },
];

function PillarIcon({ id }) {
  switch (id) {
    case 'spatial':
      return (
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.9" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
          <path d="M12 2 3 7l9 5 9-5-9-5Z" />
          <path d="M3 7v10l9 5 9-5V7" />
          <path d="M12 12v10" />
        </svg>
      );
    case 'ai':
      return (
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.9" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
          <path d="M12 3l1.8 4.2L18 9l-4.2 1.8L12 15l-1.8-4.2L6 9l4.2-1.8L12 3Z" />
          <path d="M19 15l.9 2.1L22 18l-2.1.9L19 21l-.9-2.1L16 18l2.1-.9L19 15Z" />
          <path d="M5 16l.7 1.6L7.3 18l-1.6.7L5 20.3l-.7-1.6L2.7 18l1.6-.7L5 16Z" />
        </svg>
      );
    case 'frontend':
      return (
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.9" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
          <rect x="3" y="4" width="18" height="16" rx="2.5" />
          <path d="M3 9h18" />
          <path d="M9 14l-2 2 2 2" />
          <path d="M15 14l2 2-2 2" />
        </svg>
      );
    default:
      return (
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.9" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
          <path d="M6.5 19h11a4 4 0 0 0 .6-7.95A5.5 5.5 0 0 0 7.4 9.5 3.8 3.8 0 0 0 6.5 19Z" />
          <path d="M9 15h6" />
        </svg>
      );
  }
}

function ExternalIcon() {
  return (
    <svg className="inline-icon" viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      <path d="M11 4h5v5" />
      <path d="M9 11l7-7" />
      <path d="M16 12v3a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h3" />
    </svg>
  );
}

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

function CopyIcon({ copied }) {
  if (copied) {
    return (
      <svg className="inline-icon" viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <path d="M4.5 10.5l3.5 3.5 7.5-8" />
      </svg>
    );
  }
  return (
    <svg className="inline-icon" viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.75" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      <rect x="7" y="7" width="9" height="9" rx="1.5" />
      <path d="M13 7V5.5A1.5 1.5 0 0 0 11.5 4h-6A1.5 1.5 0 0 0 4 5.5v6A1.5 1.5 0 0 0 5.5 13H7" />
    </svg>
  );
}

export default function App() {
  const [theme, setTheme] = useState(() => {
    if (typeof document !== 'undefined' && document.documentElement.dataset.theme === 'dark') {
      return 'dark';
    }
    return 'light';
  });
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [activeSection, setActiveSection] = useState('home');
  const [scrollProgress, setScrollProgress] = useState(0);
  const [showBackToTop, setShowBackToTop] = useState(false);
  const [experienceFilter, setExperienceFilter] = useState('all');
  const [copiedEmail, setCopiedEmail] = useState(false);
  const [statusMessage, setStatusMessage] = useState('');

  const menuToggleRef = useRef(null);
  const copyTimerRef = useRef(null);

  useEffect(() => {
    document.documentElement.dataset.theme = theme;
    try {
      localStorage.setItem('theme', theme);
    } catch {
      // Ignore storage errors in restricted browsing contexts
    }
  }, [theme]);

  useEffect(() => {
    const updateScrollMetrics = () => {
      const scrollTop = window.scrollY || document.documentElement.scrollTop;
      const docHeight = document.documentElement.scrollHeight - window.innerHeight;
      const ratio = docHeight > 0 ? Math.min(100, Math.max(0, (scrollTop / docHeight) * 100)) : 0;
      setScrollProgress(ratio);
      setShowBackToTop(scrollTop > 480);
    };

    updateScrollMetrics();
    window.addEventListener('scroll', updateScrollMetrics, { passive: true });
    return () => window.removeEventListener('scroll', updateScrollMetrics);
  }, []);

  useEffect(() => {
    const sectionIds = ['home', 'ventures', 'recent-posts', 'expertise', 'experience', 'contact'];
    const elements = sectionIds.map((id) => document.getElementById(id)).filter(Boolean);
    if (!elements.length || typeof IntersectionObserver === 'undefined') {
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
      {
        rootMargin: '-22% 0px -58% 0px',
        threshold: [0.1, 0.35, 0.6],
      },
    );

    elements.forEach((el) => observer.observe(el));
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

  useEffect(
    () => () => {
      if (copyTimerRef.current) {
        window.clearTimeout(copyTimerRef.current);
      }
    },
    [],
  );

  const toggleTheme = () => {
    setTheme((prev) => {
      const next = prev === 'dark' ? 'light' : 'dark';
      setStatusMessage(`Switched to ${next} mode.`);
      return next;
    });
  };

  const handleCopyEmail = async () => {
    let copied = false;
    if (navigator.clipboard?.writeText) {
      try {
        await navigator.clipboard.writeText(EMAIL_ADDRESS);
        copied = true;
      } catch {
        copied = false;
      }
    }

    if (!copied) {
      try {
        const helper = document.createElement('textarea');
        helper.value = EMAIL_ADDRESS;
        helper.setAttribute('readonly', '');
        helper.style.position = 'fixed';
        helper.style.opacity = '0';
        document.body.appendChild(helper);
        helper.select();
        copied = document.execCommand('copy');
        document.body.removeChild(helper);
      } catch {
        copied = false;
      }
    }

    if (copied) {
      setCopiedEmail(true);
      setStatusMessage(`Email address ${EMAIL_ADDRESS} copied to clipboard.`);
      if (copyTimerRef.current) {
        window.clearTimeout(copyTimerRef.current);
      }
      copyTimerRef.current = window.setTimeout(() => {
        setCopiedEmail(false);
      }, 2500);
    } else {
      setStatusMessage(`Email address is ${EMAIL_ADDRESS}.`);
    }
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

  const filteredRoles =
    experienceFilter === 'all'
      ? careerRoles
      : careerRoles.filter((role) => role.categories.includes(experienceFilter));

  const logoTextColor = theme === 'dark' ? '#f8fafc' : '#0f172a';

  return (
    <div className="page-shell">
      <div className="scroll-progress-track" aria-hidden="true">
        <div className="scroll-progress-fill" style={{ width: `${scrollProgress}%` }} />
      </div>

      {/* Accessibility: Live status announcements for screen readers */}
      <div className="sr-only" role="status" aria-live="polite">
        {statusMessage}
      </div>

      {/* Accessibility: Skip-to-content bypass link */}
      <a href="#main-content" className="skip-link">
        Skip to main content
      </a>

      {/* Header & Primary Navigation */}
      <header className="topbar">
        <a className="brand" href="#home" aria-label="Maheshchandra Hegde, return to top">
          <img src={maheshLogo} alt="" aria-hidden="true" width="40" height="40" />
          <span className="brand-text">
            <strong>Maheshchandra Hegde</strong>
            <span className="brand-title">Founder &amp; CTO · Technoyana</span>
          </span>
        </a>

        <div className="topbar-controls">
          <button
            type="button"
            className="icon-btn theme-toggle"
            onClick={toggleTheme}
            aria-pressed={theme === 'dark'}
            aria-label={theme === 'dark' ? 'Switch to light mode' : 'Switch to dark mode'}
          >
            <ThemeIcon theme={theme} />
            <span className="theme-toggle-label">{theme === 'dark' ? 'Light' : 'Dark'}</span>
          </button>

          <button
            ref={menuToggleRef}
            type="button"
            className="icon-btn menu-toggle"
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
                    className={`${item.isCta ? 'nav-highlight' : ''} ${isActive ? 'is-active' : ''}`.trim()}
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
      </header>

      <main id="main-content" tabIndex="-1">
        {/* Hero Section */}
        <section className="hero" id="home" aria-labelledby="hero-heading">
          <div className="hero-copy">
            <div className="badge-wrapper">
              <span className="eyebrow-badge">Founder &amp; CTO · Creative Technologist</span>
            </div>

            <h1 id="hero-heading">
              Building AI-driven <span className="text-gradient">3D asset platforms</span> &amp; spatial computing solutions.
            </h1>

            <p className="hero-text">
              Co-Founder and Technology Leader at <strong>Technoyana Digital Transformation Services</strong>.
              Overseeing flagship ventures including <strong>Srushtilabs</strong> (AI-assisted modular 3D assets &amp; Aksham3d)
              and <strong>Twitan</strong> (high-reliability sports SaaS suite including Shutlify and Twicket).
            </p>

            <div className="hero-cta-group">
              <a href="#ventures" className="btn btn-primary">
                Explore Ventures
                <span className="btn-arrow" aria-hidden="true">→</span>
              </a>
              <a href="#recent-posts" className="btn btn-secondary">
                Technoyana Posts &amp; News
              </a>
              <a
                href={LINKEDIN_URL}
                target="_blank"
                rel="noopener noreferrer"
                className="btn btn-linkedin"
              >
                <img src={linkedinLogo} alt="" aria-hidden="true" width="18" height="18" />
                <span>LinkedIn Profile</span>
                <span className="sr-only"> (opens in new tab)</span>
              </a>
            </div>

            <ul className="hero-metrics" aria-label="Career highlights">
              {executiveMetrics.map((metric) => (
                <li key={metric.label} className="hero-metric-card">
                  <strong>{metric.value}</strong>
                  <span>{metric.label}</span>
                </li>
              ))}
            </ul>

            <div className="quick-contact-row" aria-label="Quick contact">
              <div className="email-action-group">
                <a href={`mailto:${EMAIL_ADDRESS}`} className="quick-contact-link">
                  <span className="icon-dot" aria-hidden="true"></span>
                  {EMAIL_ADDRESS}
                </a>
                <button
                  type="button"
                  className={`copy-chip ${copiedEmail ? 'is-copied' : ''}`}
                  onClick={handleCopyEmail}
                  aria-label="Copy email address"
                >
                  <CopyIcon copied={copiedEmail} />
                  <span>{copiedEmail ? 'Copied!' : 'Copy'}</span>
                </button>
              </div>
              <a href={PHONE_HREF} className="quick-contact-link">
                <span className="icon-dot" aria-hidden="true"></span>
                {PHONE_NUMBER}
              </a>
              <span className="quick-contact-loc">Bengaluru, Karnataka, India</span>
            </div>
          </div>

          {/* Hero Right: Clean Founder Portrait & Venture Showcase */}
          <div className="hero-showcase">
            <div className="hero-portrait-card">
              <div className="portrait-frame">
                <div className="portrait-grid-backdrop" aria-hidden="true"></div>
                <div className="portrait-ambient-glow" aria-hidden="true"></div>
                <img
                  src={maheshPortrait}
                  alt="Portrait of Maheshchandra Hegde, Founder and CTO"
                  className="portrait-img"
                  loading="eager"
                  width="380"
                  height="420"
                />
              </div>

              <div className="portrait-details">
                <div className="portrait-brand-row">
                  <TechnoyanaLogo height={22} textColor={logoTextColor} />
                  <span className="portrait-est">Est. 2021</span>
                </div>

                <div className="portrait-venture-pills">
                  <a
                    href="https://srushtilabs.com"
                    target="_blank"
                    rel="noopener noreferrer"
                    className="mini-venture-pill"
                  >
                    <span className="pill-dot dot-srushti" aria-hidden="true">3D</span>
                    <span>
                      <strong>Srushtilabs</strong>
                      <span className="mini-venture-sub">Spatial AI</span>
                    </span>
                    <span className="sr-only"> (opens in new tab)</span>
                  </a>
                  <a
                    href="https://twitan.com"
                    target="_blank"
                    rel="noopener noreferrer"
                    className="mini-venture-pill"
                  >
                    <span className="pill-dot dot-twitan" aria-hidden="true">OS</span>
                    <span>
                      <strong>Twitan</strong>
                      <span className="mini-venture-sub">Sports SaaS</span>
                    </span>
                    <span className="sr-only"> (opens in new tab)</span>
                  </a>
                </div>
              </div>
            </div>
          </div>
        </section>

        {/* Flagship Ventures Section */}
        <section className="section" id="ventures" aria-labelledby="ventures-heading">
          <div className="section-header">
            <p className="section-eyebrow">Technology Leadership &amp; Ventures</p>
            <h2 id="ventures-heading">Technoyana &amp; Flagship Divisions</h2>
            <p className="section-desc">
              Powering modern enterprise solutions, generative 3D asset engineering, and domain-specific SaaS platforms.
            </p>
          </div>

          <div className="ventures-grid">
            {flagshipDivisions.map((division) => (
              <article key={division.name} className="venture-card">
                <div className="venture-header">
                  <span className="venture-badge">{division.badge}</span>
                  <span className="venture-domain">{division.websiteLabel}</span>
                </div>

                <h3>{division.name}</h3>
                <p className="venture-subtitle">{division.subtitle}</p>
                <p className="venture-description">{division.description}</p>

                <ul className="venture-pillars" aria-label={`${division.name} key capabilities`}>
                  {division.pillars.map((pillar) => (
                    <li key={pillar} className="pillar-tag">
                      {pillar}
                    </li>
                  ))}
                </ul>

                <div className="venture-action">
                  <a
                    href={division.website}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="venture-btn"
                  >
                    <span>Visit {division.websiteLabel}</span>
                    <ExternalIcon />
                    <span className="sr-only"> (opens in new tab)</span>
                  </a>
                </div>
              </article>
            ))}
          </div>
        </section>

        {/* Recent Posts from technoyana.in */}
        <section className="section section-highlight" id="recent-posts" aria-labelledby="posts-heading">
          <div className="section-header">
            <p className="section-eyebrow">Technoyana.in Insights &amp; Updates</p>
            <div className="header-with-logo">
              <h2 id="posts-heading">Recent Posts &amp; News</h2>
              <a
                href="https://technoyana.in/"
                target="_blank"
                rel="noopener noreferrer"
                className="logo-badge-link"
                aria-label="Visit Technoyana.in (opens in new tab)"
              >
                <TechnoyanaLogo height={24} textColor={logoTextColor} decorative />
              </a>
            </div>
            <p className="section-desc">
              Latest product announcements, generative 3D updates, and engineering roadmaps from Technoyana.
            </p>
          </div>

          <div className="posts-grid">
            {technoyanaPosts.map((post) => (
              <article key={post.id} className="post-card">
                <div className="post-meta">
                  <span className="post-category">{post.category}</span>
                  <time className="post-date" dateTime={post.dateTime}>{post.date}</time>
                </div>

                <h3 className="post-title">{post.title}</h3>
                <p className="post-summary">{post.summary}</p>

                <div className="post-footer">
                  <span className="post-tag">{post.tag}</span>
                  <a
                    href={post.link}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="post-link"
                  >
                    <span>{post.linkLabel}</span>
                    <span aria-hidden="true">→</span>
                    <span className="sr-only"> — {post.title} (opens in new tab)</span>
                  </a>
                </div>
              </article>
            ))}
          </div>

          <div className="posts-banner">
            <div>
              <strong>Explore the full Technoyana innovation ecosystem</strong>
              <p>Discover client engineering case studies, spatial AI demos, and software services.</p>
            </div>
            <a
              href="https://technoyana.in/"
              target="_blank"
              rel="noopener noreferrer"
              className="btn btn-primary"
            >
              <span>Visit Technoyana.in</span>
              <ExternalIcon />
              <span className="sr-only"> (opens in new tab)</span>
            </a>
          </div>
        </section>

        {/* Core Expertise Section */}
        <section className="section" id="expertise" aria-labelledby="expertise-heading">
          <div className="section-header">
            <p className="section-eyebrow">Competencies &amp; Capabilities</p>
            <h2 id="expertise-heading">Pillars of Architectural Expertise</h2>
            <p className="section-desc">
              Bridging high-performance UI/UX systems with scalable full-stack pipelines and spatial technologies.
            </p>
          </div>

          <div className="expertise-grid">
            {expertisePillars.map((pillar) => (
              <article key={pillar.id} className="expertise-card">
                <div className="expertise-card-head">
                  <span className="expertise-icon-badge" aria-hidden="true">
                    <PillarIcon id={pillar.id} />
                  </span>
                  <div>
                    <h3>{pillar.title}</h3>
                    <p className="expertise-summary">{pillar.summary}</p>
                  </div>
                </div>
                <ul className="skill-chip-list" aria-label={`${pillar.title} skills`}>
                  {pillar.skills.map((skill) => (
                    <li key={skill} className="skill-chip">
                      {skill}
                    </li>
                  ))}
                </ul>
              </article>
            ))}
          </div>
        </section>

        {/* Career & Consulting Experience */}
        <section className="section" id="experience" aria-labelledby="experience-heading">
          <div className="section-header section-header-row">
            <div>
              <p className="section-eyebrow">Track Record &amp; Leadership</p>
              <h2 id="experience-heading">Enterprise &amp; Consulting Experience</h2>
              <p className="section-desc">
                Proven track record across global tech enterprises, startups, and specialized engineering consultancies.
              </p>
            </div>

            <div className="experience-controls">
              <div className="filter-group" role="group" aria-label="Filter experience by focus">
                {experienceFilters.map((filter) => (
                  <button
                    key={filter.id}
                    type="button"
                    className={`filter-pill ${experienceFilter === filter.id ? 'is-active' : ''}`}
                    aria-pressed={experienceFilter === filter.id}
                    onClick={() => setExperienceFilter(filter.id)}
                  >
                    {filter.label}
                  </button>
                ))}
              </div>
              <p className="filter-count" aria-live="polite">
                Showing {filteredRoles.length} of {careerRoles.length} roles
              </p>
            </div>
          </div>

          <ol className="experience-timeline">
            {filteredRoles.map((exp) => (
              <li key={`${exp.company}-${exp.role}`} className="timeline-item">
                <div className="timeline-rail">
                  <span className="timeline-marker" aria-hidden="true"></span>
                  <span className="timeline-period">{exp.period}</span>
                  <span className="timeline-duration">{exp.duration}</span>
                  {exp.location && <span className="timeline-location">{exp.location}</span>}
                </div>
                <article className="exp-card">
                  <div className="exp-role-row">
                    <h3 className="exp-role">{exp.role}</h3>
                    <span className="exp-company-badge">{exp.company}</span>
                  </div>
                  <p className="exp-description">{exp.description}</p>
                </article>
              </li>
            ))}
          </ol>
        </section>

        {/* Client & Enterprise Recognition */}
        <section className="section" id="companies" aria-labelledby="companies-heading">
          <div className="section-header">
            <p className="section-eyebrow">Trusted by Global Teams</p>
            <h2 id="companies-heading">Enterprise Consulting &amp; Client History</h2>
          </div>

          <ul className="logo-grid">
            {clientLogos.map(([name, src]) => (
              <li key={name} className="logo-tile">
                <div className="logo-tile-media">
                  <img src={src} alt="" aria-hidden="true" loading="lazy" />
                </div>
                <span className="logo-tile-name">{name}</span>
              </li>
            ))}
          </ul>
        </section>

        {/* Contact Section */}
        <section className="section contact-section" id="contact" aria-labelledby="contact-heading">
          <div className="contact-box">
            <p className="contact-eyebrow">Available for Advisory &amp; Architecture</p>
            <h2 id="contact-heading">Let’s Build Something Exceptional</h2>
            <p>
              Interested in AI-driven 3D workflows, spatial computing architectures, or enterprise product engineering?
              Feel free to connect.
            </p>

            <div className="contact-actions">
              <a href={`mailto:${EMAIL_ADDRESS}`} className="btn btn-primary">
                Email: {EMAIL_ADDRESS}
              </a>
              <button
                type="button"
                className="btn btn-secondary"
                onClick={handleCopyEmail}
              >
                <CopyIcon copied={copiedEmail} />
                <span>{copiedEmail ? 'Email Copied!' : 'Copy Email'}</span>
              </button>
              <a href={PHONE_HREF} className="btn btn-secondary">
                Call: {PHONE_NUMBER}
              </a>
              <a
                href={LINKEDIN_URL}
                target="_blank"
                rel="noopener noreferrer"
                className="btn btn-linkedin"
              >
                <img src={linkedinLogo} alt="" aria-hidden="true" width="18" height="18" />
                <span>Connect on LinkedIn</span>
                <span className="sr-only"> (opens in new tab)</span>
              </a>
            </div>
          </div>
        </section>
      </main>

      {/* Footer */}
      <footer className="footer">
        <div className="footer-content">
          <div className="footer-left">
            <strong>Maheshchandra Hegde</strong>
            <p>Founder &amp; CTO · Technoyana Digital Transformation Services Pvt. Ltd.</p>
          </div>
          <nav className="footer-links" aria-label="External profiles and ventures">
            <ul>
              <li>
                <a href="https://technoyana.in" target="_blank" rel="noopener noreferrer">
                  technoyana.in <span className="sr-only">(opens in new tab)</span>
                </a>
              </li>
              <li>
                <a href="https://srushtilabs.com" target="_blank" rel="noopener noreferrer">
                  srushtilabs.com <span className="sr-only">(opens in new tab)</span>
                </a>
              </li>
              <li>
                <a href="https://twitan.com" target="_blank" rel="noopener noreferrer">
                  twitan.com <span className="sr-only">(opens in new tab)</span>
                </a>
              </li>
              <li>
                <a href={LINKEDIN_URL} target="_blank" rel="noopener noreferrer">
                  LinkedIn <span className="sr-only">(opens in new tab)</span>
                </a>
              </li>
            </ul>
          </nav>
        </div>
        <div className="footer-bottom">
          © {new Date().getFullYear()} Maheshchandra Hegde. All rights reserved.
        </div>
      </footer>

      {showBackToTop && (
        <button
          type="button"
          className="back-to-top"
          onClick={handleBackToTop}
          aria-label="Back to top"
        >
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
            <path d="M12 19V5" />
            <path d="M5 12l7-7 7 7" />
          </svg>
        </button>
      )}
    </div>
  );
}
