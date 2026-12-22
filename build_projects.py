#!/usr/bin/env python3
"""Generate projects.html — map-first case studies grounded in the published abstracts."""
import pathlib, importlib.util, sys

SITE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(SITE))
spec = importlib.util.spec_from_file_location("bp", SITE / "build_pubs.py")

NAV = """<nav><div class="wrap">
  <a class="brand" href="/">M. Ardha</a>
  <ul>
    <li><a href="/#about">About</a></li>
    <li><a href="/#research">Research</a></li>
    <li><a href="/publications.html">Publications</a></li>
    <li><a href="/#apps">Apps</a></li>
    <li><a href="/projects.html" aria-current="page">Projects</a></li>
    <li><a href="/notes.html">Notes</a></li>
    <li><a href="/#contact">Contact</a></li>
  </ul>
</div></nav>"""

FOOT = """<footer><div class="wrap"><span>© 2026 Mohammad Ardha</span><span>mohammadardha.ai.id</span></div></footer>"""

CSS = """
  .page-head{padding:56px 0 34px;border-bottom:1px solid var(--line);margin-bottom:34px}
  .page-head h1{font-family:Fraunces,serif;font-size:44px;line-height:1.12;letter-spacing:-.01em;margin:10px 0 12px}
  .page-head p{color:var(--muted);max-width:660px;font-size:17.5px}
  .case{background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;margin-bottom:26px}
  .case .fig{height:210px;background:#0f3d40;position:relative}
  .case .fig svg{width:100%;height:100%;display:block}
  .case .fig .cap{position:absolute;right:14px;top:10px;font-size:11.5px;letter-spacing:.04em;
    text-transform:uppercase;color:rgba(255,255,255,.55)}
  .case .in{padding:26px 30px 30px}
  .case h2{font-family:Fraunces,serif;font-size:25px;line-height:1.25;margin:8px 0 6px}
  .case .where{font-size:14px;color:var(--muted);font-style:italic}
  .case ul{margin:14px 0 0 18px;color:var(--muted);font-size:15.5px}
  .case ul li+li{margin-top:7px}
  .case ul li b{color:var(--ink);font-weight:600}
  .case .meta{display:flex;gap:8px;flex-wrap:wrap;margin-top:18px;align-items:center}
  .case .meta .btn{font-size:14px;padding:8px 15px}
  .case .tag{font-size:12px}
  .note{background:var(--soft);border-radius:12px;padding:16px 20px;font-size:14.5px;color:var(--accent-2);margin-bottom:26px}
  @media(max-width:700px){.page-head h1{font-size:32px}.case .in{padding:22px}.case .fig{height:160px}}
"""

HEAD = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Projects — Mohammad Ardha</title>
<meta name="description" content="Research case studies by Mohammad Ardha: InSAR land subsidence in Jakarta and Java, coastal inundation projection, burned area mapping and automated landslide information.">
<meta property="og:title" content="Projects — Mohammad Ardha">
<meta property="og:description" content="InSAR land subsidence, coastal inundation, burned area and landslide monitoring case studies.">
<meta property="og:url" content="https://mohammadardha.ai.id/projects.html">
<link rel="stylesheet" href="/assets/style.css">
<link rel="stylesheet" href="/assets/newyear.css">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="https://mohammadardha.ai.id/projects.html">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; font-src 'self'; script-src 'self'; base-uri 'none'; form-action 'none'; upgrade-insecure-requests">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Mohammad Ardha">
<meta property="og:image" content="https://mohammadardha.ai.id/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<style>{CSS}</style>
</head>
<body class="ny">
<a class="skip-link" href="#main">Skip to content</a>
<div class="ny-banner" role="region" aria-label="New Year greeting">
  <div class="wrap ny-inner">
    <div class="ny-text">
      <p class="ny-title">Happy New Year 2027</p>
      <p class="ny-sub">Selamat Tahun Baru · may the data be clean and the year be bright.</p>
    </div>
    <div class="ny-confetti" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
  </div>
</div>
"""

# ---------- figures (schematic, hand-drawn SVG) ----------
FIG_JKT = """<svg viewBox="0 0 800 210" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">
  <rect width="800" height="210" fill="#0b2f33"/>
  <path d="M0 128 C 90 120, 170 138, 260 126 S 420 112, 560 122 L800 118 L800 210 L0 210Z" fill="#08262a"/>
  <g fill="none" stroke="#f2c14e" stroke-width="1.8" opacity=".85">
    <ellipse cx="150" cy="92" rx="66" ry="30"/><ellipse cx="150" cy="92" rx="42" ry="18"/><ellipse cx="150" cy="92" rx="20" ry="8.5"/></g>
  <g font-family="Inter,sans-serif" font-size="12" fill="rgba(255,255,255,.75)">
    <text x="150" y="140" text-anchor="middle">Greater Jakarta</text></g>
  <g font-family="Inter,sans-serif" font-size="13" fill="rgba(255,255,255,.9)">
    <text x="360" y="72">Multi-track Sentinel-1 SBAS</text>
    <text x="360" y="96" fill="#f2c14e">2D east–west + vertical</text>
    <text x="360" y="120" fill="rgba(255,255,255,.6)">one track is not enough</text>
  </g>
</svg>"""

FIG_JAVA = """<svg viewBox="0 0 800 210" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">
  <rect width="800" height="210" fill="#0b2f33"/>
  <path d="M20 120 C 140 92, 260 108, 380 84 S 560 70, 700 96" fill="none" stroke="#1d5a60" stroke-width="24" stroke-linecap="round"/>
  <g font-family="Inter,sans-serif" font-size="11.5">
    <circle cx="110" cy="104" r="5" fill="#f2c14e"/><text x="110" y="88" fill="#fff" text-anchor="middle">Karawang</text>
    <circle cx="300" cy="86" r="5" fill="#f2c14e"/><text x="300" y="70" fill="#fff" text-anchor="middle">Cilacap</text>
    <circle cx="390" cy="70" r="5" fill="#2fa88a"/><text x="404" y="58" fill="#2fa88a">uplift</text>
  </g>
  <g font-family="Inter,sans-serif" font-size="13" fill="rgba(255,255,255,.9)">
    <text x="500" y="132">−1795 mm · Karawang</text>
    <text x="500" y="154" fill="rgba(255,255,255,.55)" font-size="12">inland, beats coastal Jakarta</text>
  </g>
</svg>"""

FIG_PANTURA = """<svg viewBox="0 0 800 210" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">
  <rect width="800" height="210" fill="#0b2f33"/>
  <path d="M0 88 C 200 72, 420 96, 800 80 L800 210 L0 210Z" fill="#134c52"/>
  <path d="M0 152 C 240 136, 480 158, 800 142" fill="none" stroke="#f2c14e" stroke-width="2.5" stroke-dasharray="7 7" opacity=".85"/>
  <g font-family="Inter,sans-serif" font-size="11.5" fill="rgba(255,255,255,.85)">
    <circle cx="80" cy="106" r="4" fill="#e98a3c"/><text x="80" y="94" text-anchor="middle">Jakarta</text>
    <circle cx="200" cy="100" r="4" fill="#e98a3c"/><text x="200" y="88" text-anchor="middle">Cirebon</text>
    <circle cx="316" cy="108" r="4" fill="#e98a3c"/><text x="316" y="96" text-anchor="middle">Pekalongan</text>
    <circle cx="424" cy="104" r="4" fill="#e98a3c"/><text x="424" y="92" text-anchor="middle">Semarang</text>
    <circle cx="560" cy="98" r="4" fill="#e98a3c"/><text x="560" y="86" text-anchor="middle">Surabaya</text>
  </g>
  <g font-family="Inter,sans-serif" font-size="12.5" fill="#f2c14e"><text x="20" y="172">the 0 m MSL line, projected to 2031</text></g>
</svg>"""

FIG_LIDAR = """<svg viewBox="0 0 800 210" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">
  <rect width="800" height="210" fill="#0b2f33"/>
  <path d="M30 150 C 130 120, 190 138, 270 112 S 410 96, 490 122" fill="none" stroke="#2fa88a" stroke-width="1.6" opacity=".8"/>
  <g fill="#f2c14e" opacity=".92"><rect x="120" y="150" width="190" height="42" rx="4"/></g>
  <text x="215" y="177" fill="#0b2f33" font-family="Inter,sans-serif" font-size="13" font-weight="700" text-anchor="middle">1,393.6 ha</text>
  <g font-family="Inter,sans-serif" font-size="13" fill="rgba(255,255,255,.9)">
    <text x="360" y="76">Sentinel-1 InSAR → subsidence</text>
    <text x="360" y="100">LiDAR DEM → land below sea level</text>
    <text x="360" y="124" fill="rgba(255,255,255,.6)">LULC → what gets flooded</text>
  </g>
</svg>"""

FIG_FIRE = """<svg viewBox="0 0 800 210" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">
  <rect width="800" height="210" fill="#241c16"/>
  <path d="M0 210 L0 132 L110 116 L220 136 L330 108 L440 130 L550 112 L660 132 L800 116 L800 210Z" fill="#3f6b42"/>
  <g opacity=".95"><ellipse cx="270" cy="118" rx="110" ry="30" fill="#c46a2b"/><ellipse cx="270" cy="114" rx="70" ry="18" fill="#e08a3c"/><ellipse cx="270" cy="111" rx="34" ry="9" fill="#f2c14e"/></g>
  <g fill="#8a2f2f"><circle cx="200" cy="124" r="3.5"/><circle cx="250" cy="104" r="3.5"/><circle cx="320" cy="122" r="3.5"/><circle cx="356" cy="102" r="3.5"/></g>
  <g font-family="Inter,sans-serif" font-size="13" fill="rgba(255,255,255,.9)">
    <text x="404" y="60" font-size="12.5">Landsat 8 · Sentinel-2 · Sentinel-1</text>
    <text x="404" y="84" font-size="12.5" fill="rgba(255,255,255,.6)">hotspots: MODIS, VIIRS, NOAA-20</text>
    <text x="404" y="186" font-size="12" fill="rgba(255,255,255,.5)">Muaro Jambi, 2019 fire season</text>
  </g>
</svg>"""

FIG_LANDSLIDE = """<svg viewBox="0 0 800 210" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">
  <rect width="800" height="210" fill="#0b2f33"/>
  <path d="M20 168 L110 96 L200 148 L290 74 L390 140 L480 92 L580 148 L660 110" fill="none" stroke="#2fa88a" stroke-width="1.6" opacity=".6"/>
  <g fill="#f2c14e" opacity=".9"><circle cx="200" cy="148" r="5.5"/><circle cx="390" cy="140" r="5.5"/><circle cx="580" cy="148" r="5.5"/></g>
  <g font-family="Inter,sans-serif" font-size="13" fill="rgba(255,255,255,.9)">
    <text x="440" y="52">Himawari-8 · every 10 minutes</text>
    <text x="440" y="76" fill="rgba(255,255,255,.6)">BNPB susceptibility map</text>
    <text x="440" y="186" fill="rgba(255,255,255,.5)" font-size="12">daily automated bulletin</text>
  </g>
</svg>"""

CASES = [
    dict(
        tag="InSAR · Urban subsidence", year="2024", fig=FIG_JKT, cap="schematic",
        title="Multi-track SBAS InSAR for Greater Jakarta, 2017–2022",
        where="Greater Jakarta, Indonesia · Geocarto International · 42 citations",
        bullets=[
            "Sentinel-1 C-band stacks from <b>multiple tracks</b> were combined to resolve <b>2D (east–west and vertical) displacement</b> rather than a single line-of-sight rate.",
            "Subsidence is fastest in <b>Cikarang</b> and along the <b>North Jakarta coast</b>, and remains <b>linear</b> to this day — no sign of slowing over the observation window.",
            "The 2D approach improved accuracy by <b>up to 53%</b> at some locations, but at others a simpler descending-only projection performed better — so the method must be chosen per site.",
            "Implication: one-track InSAR maps can mislead urban planning, and groundwater policy needs site-specific geodetic design.",
        ],
        doi="https://doi.org/10.1080/10106049.2024.2364726",
        pdf=None,
    ),
    dict(
        tag="MT-InSAR · Island scale", year="2025", fig=FIG_JAVA, cap="schematic",
        title="Redefining subsidence and uplift hotspots across Java Island",
        where="Java Island, Indonesia · Rudarsko-geološko-naftni zbornik · open access",
        bullets=[
            "Multi-temporal InSAR over the whole island, instead of the usual city-by-city studies, exposed deformation that earlier work missed.",
            "New hotspots exceed coastal Jakarta: <b>Karawang −1795 mm</b>, <b>Cilacap −902 mm</b>, <b>Madiun −742 mm</b>.",
            "Within Greater Jakarta the worst subsidence is <b>inland</b> — Bekasi and Cikarang — not on the coast, which challenges the standard coastal-subsidence narrative.",
            "The same analysis detects <b>uplift</b> zones, useful for separating tectonic and anthropogenic signals.",
        ],
        doi="https://doi.org/10.17794/rgn.2025.4.11",
        pdf="https://doi.org/10.17794/rgn.2025.4.11",
    ),
    dict(
        tag="DInSAR · Coastal risk", year="2022", fig=FIG_PANTURA, cap="schematic",
        title="Subsidence rates on the North Java coast and projected 2031 inundation",
        where="Pantura: Jakarta, Cirebon, Pekalongan, Semarang, Surabaya · IOP Conf. Series · 15 citations",
        bullets=[
            "DInSAR on satellite radar data produced subsidence rates for <b>five major coastal cities</b>, checked against <b>field survey</b> measurements.",
            "The study estimated the area of each city that would fall <b>below 0 m above mean sea level by 2031</b> at the observed rates.",
            "Causes identified: <b>soft coastal soils</b> plus <b>uncontrolled groundwater use</b> — both addressable by policy, unlike sea-level rise.",
            "Output is designed as spatial information for coastal planning, not just a research result.",
        ],
        doi="https://doi.org/10.1088/1755-1315/1109/1/012022",
        pdf="https://iopscience.iop.org/article/10.1088/1755-1315/1109/1/012022/pdf",
    ),
    dict(
        tag="InSAR + LiDAR · Flood modelling", year="2024", fig=FIG_LIDAR, cap="schematic",
        title="Flood inundation prediction tied to land subsidence, North Jakarta",
        where="North Coastal Jakarta · SPIE Geoinformation Science Symposium",
        bullets=[
            "Sentinel-1 InSAR gave the <b>subsidence rate</b>; LiDAR gave the <b>elevation surface</b> needed to find land already at or below sea level.",
            "Projected inundated area for 2031: <b>1,393.6 ha</b>, concentrated in North Jakarta.",
            "Land use/land cover analysis identified <b>which land uses</b> would be affected — the part planners actually act on.",
            "Couples deformation monitoring with hydrodynamic exposure, rather than reporting subsidence rates in isolation.",
        ],
        doi="https://doi.org/10.1117/12.3009685",
        pdf=None,
    ),
    dict(
        tag="Multisensor · Fire", year="2020", fig=FIG_FIRE, cap="schematic",
        title="Burned area mapping with multisensor, multiresolution imagery",
        where="Muaro Jambi, Jambi Province · IOP Conf. Series",
        bullets=[
            "Combined <b>Landsat 8, Sentinel-2 and Sentinel-1</b> — optical and radar — so smoke and cloud cover would not break the mapping.",
            "Hotspot records from <b>MODIS (Terra/Aqua), VIIRS (SNPP) and NOAA-20</b> across high/medium/low confidence guided the search area.",
            "Burned area derived from <b>before/after land cover differencing</b> confirmed by hotspots, not from a single index threshold.",
            "Built for rapid post-fire reporting during the 2019 dry season.",
        ],
        doi="https://doi.org/10.1088/1755-1315/528/1/012058",
        pdf="https://iopscience.iop.org/article/10.1088/1755-1315/528/1/012058/pdf",
    ),
    dict(
        tag="Automation · Landslide", year="2023", fig=FIG_LANDSLIDE, cap="schematic",
        title="Daily landslide potential bulletin from Himawari-8 rainfall",
        where="Garut / West Java · International Journal of Remote Sensing and Earth Sciences",
        bullets=[
            "Replaced a <b>manual processing chain</b> with an automated GIS + web-service system producing a <b>daily</b> landslide-potential bulletin.",
            "Uses <b>Himawari-8</b> rainfall every <b>10 minutes</b>, paired with the <b>BNPB national susceptibility map</b> so the output follows official hazard zones.",
            "The system is <b>in operational use</b> and measurably faster than the manual workflow it replaced.",
            "A template for turning research products into routine agency output without new satellite infrastructure.",
        ],
        doi="https://ejournal.brin.go.id/ijreses/article/view/13705",
        pdf="https://ejournal.brin.go.id/ijreses/article/download/13705/10661",
    ),
]


def render_case(c):
    links = f'<a class="btn" href="{c["doi"]}" target="_blank" rel="noopener noreferrer">Read the paper →</a>'
    if c.get("pdf"):
        links += f' <a class="btn" href="{c["pdf"]}" target="_blank" rel="noopener noreferrer">PDF ↗</a>'
    bullets = "\n        ".join(f"<li>{b}</li>" for b in c["bullets"])
    return f"""  <article class="case">
    <div class="fig">{c['fig']}<div class="cap">{c['cap']} · not the original figure</div></div>
    <div class="in">
      <div class="meta" style="margin:0 0 4px"><span class="tag">{c['tag']}</span><span class="tag" style="background:#fdf3e9;color:var(--warm)">{c['year']}</span></div>
      <h2>{c['title']}</h2>
      <div class="where">{c['where']}</div>
      <ul>
        {bullets}
      </ul>
      <div class="meta">{links}</div>
    </div>
  </article>"""


body = HEAD + NAV + """
<header class="page-head"><div class="wrap">
  <div class="eyebrow">Projects</div>
  <h1>Case studies</h1>
  <p>Six pieces of work I keep coming back to, written as problem → method → finding. Each one links to the peer-reviewed record, so the numbers can be checked at the source.</p>
</div></header>

<main id="main"><div class="wrap">
  <div class="note">Figures below are schematics drawn for this page, not the published maps. Open the paper for the original figures.</div>
""" + "\n".join(render_case(c) for c in CASES) + """
  <div class="more" style="text-align:center;margin:10px 0 40px"><a class="btn" href="/publications.html">All publications →</a></div>
</div></main>
""" + FOOT + """
</body>
</html>
"""

(SITE / "projects.html").write_text(body)
print("projects.html", len(body), "bytes,", len(CASES), "cases")
