#!/usr/bin/env python3
"""Generate publications.html and projects.html for mohammadardha.ai.id from OpenAlex data."""
import json, html, os, re, pathlib

SITE = pathlib.Path(__file__).resolve().parent
works = json.load(open(os.environ.get("WORKS_JSON", "/home/ubuntu/.hermes/cache/scratch/works.json")))

NAV = """<nav><div class="wrap">
  <a class="brand" href="/">M. Ardha</a>
  <ul>
    <li><a href="/#about">About</a></li>
    <li><a href="/#research">Research</a></li>
    <li><a href="/publications.html" aria-current="page">Publications</a></li>
    <li><a href="/#apps">Apps</a></li>
    <li><a href="/projects.html">Projects</a></li>
    <li><a href="/notes.html">Notes</a></li>
    <li><a href="/#contact">Contact</a></li>
  </ul>
</div></nav>"""

FOOT = """<footer><div class="wrap"><span>© 2026 Mohammad Ardha</span><span>mohammadardha.ai.id</span></div></footer>"""

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://mohammadardha.ai.id/{path}">
<link rel="stylesheet" href="/assets/style.css">
<link rel="stylesheet" href="/assets/newyear.css">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="https://mohammadardha.ai.id/{path}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; font-src 'self'; script-src 'self'; base-uri 'none'; form-action 'none'; upgrade-insecure-requests">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Mohammad Ardha">
<meta property="og:image" content="https://mohammadardha.ai.id/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<style>
  .page-head{{padding:56px 0 34px;border-bottom:1px solid var(--line);margin-bottom:34px}}
  .page-head h1{{font-family:Fraunces,serif;font-size:44px;line-height:1.12;letter-spacing:-.01em;margin:10px 0 12px}}
  .page-head p{{color:var(--muted);max-width:660px;font-size:17.5px}}
  .stats{{display:flex;gap:28px;flex-wrap:wrap;margin-top:22px}}
  .stats div{{font-family:Fraunces,serif;font-size:26px;font-weight:700;color:var(--accent)}}
  .page-head p.stats-src{{margin-top:14px;margin-bottom:26px;font-size:13px;line-height:1.55;color:var(--muted);max-width:660px}}
  .stats span{{display:block;font-family:Inter,sans-serif;font-size:12.5px;font-weight:600;letter-spacing:.08em;
    text-transform:uppercase;color:var(--muted);margin-top:2px}}
  .toolbar{{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-bottom:22px}}
  .toolbar input,.toolbar select{{font:inherit;font-size:14.5px;padding:9px 13px;border-radius:9px;
    border:1px solid var(--line);background:var(--card);color:var(--ink)}}
  .toolbar input{{flex:1;min-width:220px}}
  .toolbar input:focus,.toolbar select:focus{{border-color:var(--accent)}}
  .count{{font-size:14px;color:var(--muted);margin-bottom:14px}}
  .pub .ve{{margin-top:2px}}
  .pub .tags{{margin-top:9px}}
  .top{{padding:20px 0 0}}
  .case{{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:0;overflow:hidden;margin-bottom:26px}}
  .case .fig{{height:190px;background:#0f3d40;position:relative}}
  .case .fig svg{{width:100%;height:100%;display:block}}
  .case .in{{padding:26px 30px 30px}}
  .case h2{{font-family:Fraunces,serif;font-size:25px;line-height:1.25;margin:6px 0 10px}}
  .case ul{{margin:12px 0 0 18px;color:var(--muted);font-size:15.5px}}
  .case ul li+li{{margin-top:7px}}
  .case .meta{{display:flex;gap:8px;flex-wrap:wrap;margin-top:16px;align-items:center}}
  .case .meta .btn{{font-size:14px;padding:8px 15px}}
  @media(max-width:700px){{.page-head h1{{font-size:32px}}.case .in{{padding:22px}}}}
</style>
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


PROPER = {"indonesia", "indonesian", "java", "jakarta", "sumatra", "kalimantan", "sulawesi", "bali",
          "bandung", "bekasi", "cikarang", "karawang", "cilacap", "madiun", "semarang", "surabaya",
          "cirebon", "pekalongan", "jambi", "muaro", "garut", "landsat", "sentinel", "insar", "sar",
          "lidar", "modis", "viirs", "noaa", "spie", "lapan", "brin", "himawari", "pantura", "nusantara",
          "google", "earth", "engine", "geographic", "indonesia's", "jakarta's", "java's", "mangrove",
          "peatland", "el", "nino", "elnino", "sunda", "papua", "aceh", "riau", "lampung", "yogyakarta",
          "bogor", "depok", "tangerang", "serang", "citarum", "mahakam", "barito", "kapuas", "sumba",
          "west", "east", "north", "south", "central", "upper", "lower", "greater", "insar", "sbas",
          "ps-insar", "sentinel", "spot", "lidar", "sar", "dem", "lulc", "modis", "viirs", "noaa",
          "lapan", "brin", "uav", "rt"}
ACRONYMS = {"insar": "InSAR", "sbas": "SBAS", "ps-insar": "PS-InSAR", "spot": "SPOT", "lidar": "LiDAR",
            "sar": "SAR", "dem": "DEM", "lulc": "LULC", "modis": "MODIS", "viirs": "VIIRS", "noaa": "NOAA",
            "lapan": "LAPAN", "brin": "BRIN", "uav": "UAV"}


def titlecase_smart(t):
    """Sentence-case a title, protecting proper nouns and acronyms."""
    t = (t or "").strip()
    letters = [c for c in t if c.isalpha()]
    shouty = bool(letters) and sum(1 for c in letters if c.isupper()) / len(letters) > 0.6
    out, cap_next = [], True
    for w in t.split():
        m = re.match(r"^([^\w]*)(.*?)([^\w]*)$", w)
        pre, core, post = m.group(1), m.group(2), m.group(3)
        if not core:
            out.append(w); continue
        low = core.lower()
        base = re.sub(r"[-–]?\d+$", "", low)
        if shouty:
            # de-shout: Title-case proper nouns, lowercase the rest
            if low in ACRONYMS:
                core = ACRONYMS[low] + core[len(low):]
            elif low in PROPER or base in PROPER or cap_next:
                core = core[0].upper() + core[1:].lower()
            else:
                core = low
        elif cap_next:
            core = core[0].upper() + core[1:]
        elif low in PROPER and core.islower():
            core = core[0].upper() + core[1:]
        # otherwise leave exactly as published (keeps InSAR, SBAS, LAPAN…)
        out.append(pre + core + post)
        cap_next = w.endswith(":") or w.endswith("?")
    return " ".join(out)


def surname_initials(name):
    parts = [p for p in re.split(r"\s+", name.strip()) if p]
    if not parts:
        return name
    sur = parts[-1]
    inits = "".join(p[0] for p in parts[:-1] if p[0].isalpha())
    return f"{sur} {inits}".strip() if inits else sur


def short_authors(w, max_full=6):
    names = []
    for a in w["authorships"]:
        n = a["author"]["display_name"]
        if "ardha" in n.lower():
            names.append(f"<b>{html.escape(surname_initials(n))}</b>")
        else:
            names.append(html.escape(surname_initials(n)))
    if len(names) <= max_full:
        return ", ".join(names)
    idx = next((i for i, n in enumerate(names) if n.startswith("<b>")), None)
    if idx is None or idx < max_full:
        return ", ".join(names[:max_full]) + f", <i>et al.</i> ({len(names)} authors)"
    keep = names[: max_full - 1]
    return ", ".join(keep) + ", … " + names[idx] + f", <i>et al.</i> ({len(names)} authors)"


TYPE_LABEL = {
    "article": "Journal article",
    "conference-paper": "Conference paper",
    "book-chapter": "Book chapter",
    "review": "Review",
    "preprint": "Preprint",
    "dataset": "Dataset",
}


def venue(w):
    pl = w.get("primary_location") or {}
    src = (pl.get("source") or {}).get("display_name")
    if not src:
        src = (w.get("host_venue") or {}).get("display_name") or ""
    biblio = w.get("biblio") or {}
    bits = []
    if biblio.get("volume"):
        bits.append(str(biblio["volume"]))
    if biblio.get("issue"):
        bits.append(f"({biblio['issue']})")
    tail = "".join(bits)
    if biblio.get("first_page"):
        tail += (", " if tail else "") + str(biblio["first_page"])
    return f"{src}{' ' + tail if tail else ''}"


def pub_entry(w, datat):
    doi = w.get("doi")
    oa = (w.get("open_access") or {}).get("oa_url")
    title = html.escape(titlecase_smart(w["title"] or "Untitled"))
    link = doi or w.get("landing_url") or oa
    ti = (f'<a href="{html.escape(link)}" target="_blank" rel="noopener noreferrer">{title}</a>'
          if link else title)
    tags = [f'<span class="tag type">{TYPE_LABEL.get(w["type"], w["type"])}</span>']
    if w.get("cited_by_count"):
        c = w["cited_by_count"]
        tags.append(f'<span class="tag cite">{c} citation{"s" if c != 1 else ""}</span>')
    fl = scopus_flag(w)
    if fl == "no":
        tags.append('<span class="tag warn">Not in Scopus</span>')
    elif fl == "pending":
        tags.append('<span class="tag warn">Scopus indexing pending</span>')
    if oa and "needaccess=true" not in oa.lower() and oa != link:
        tags.append(f'<a class="tag oa" href="{html.escape(oa)}" target="_blank" rel="noopener noreferrer">Open access ↗</a>')
    text = ((w["title"] or "") + " " + (venue(w) or "") + " " + str(w.get("publication_year") or "")).lower()
    cls = " ".join(datat)
    return f"""    <li class="pub" data-t="{cls}" data-type="{w['type']}" data-y="{w.get('publication_year') or ''}" data-q="{html.escape(text)}">
      <div class="yr">{w.get('publication_year') or '—'}</div>
      <div><h2>{ti}</h2>
      <div class="au">{short_authors(w)}</div>
      <div class="ve">{html.escape(venue(w))}</div>
      <div class="tags">{''.join(tags)}</div></div>
    </li>"""


# ---- stats
years = [w["publication_year"] for w in works if w.get("publication_year")]
cites = [w.get("cited_by_count", 0) for w in works]
cites_sorted = sorted(cites, reverse=True)
h = sum(1 for i, c in enumerate(cites_sorted, 1) if c >= i)

works_sorted = sorted(works, key=lambda w: (-(w.get("publication_year") or 0), (w["title"] or "").lower()))

TOPIC = {
    "subsidence": ["insar", "subsidence", "deformation", "uplift", "sar", "lidar"],
    "hazard": ["flood", "fire", "burn", "landslide", "hazard", "disaster", "erosion", "drought"],
    "land": ["land cover", "land use", "forest", "forestry", "biodiversity", "urban", "green", "agricultur", "paddy", "palm"],
    "geoai": ["machine learning", "deep learning", "automation", "gee", "google earth engine", "classif"],
}


# ---- Scopus coverage: verified against the Scopus Source List (Oct 2026)
SCOPUS_PENDING = {"10.1007/s00704-026-06455-w"}          # in a Scopus journal, published 2026, indexation lag
NOT_IN_SCOPUS = {"10.1007/978-3-030-93258-9_10"}         # Springer book chapter, not in Book Citation Index
NOT_IN_SCOPUS_TITLES = ("utilization of spot 6/7", "land use/cover change on potential loss of sumatran tigers")      # IJReSES 2025, no DOI

def scopus_flag(w):
    doi = (w.get("doi") or "").lower().replace("https://doi.org/", "")
    if doi in SCOPUS_PENDING:
        return "pending"
    if doi in NOT_IN_SCOPUS or (w.get("title") or "").lower().startswith(NOT_IN_SCOPUS_TITLES):
        return "no"
    return "yes"


def topics(w):
    t = ((w["title"] or "") + " " + (venue(w) or "")).lower()
    out = [k for k, kws in TOPIC.items() if any(kw in t for kw in kws)]
    return out or ["other"]


entries = "\n".join(pub_entry(w, topics(w)) for w in works_sorted)
n_art = sum(1 for w in works if w["type"] == "article")
n_conf = sum(1 for w in works if w["type"] == "conference-paper")
n_book = sum(1 for w in works if w["type"] == "book-chapter")

pubs = HEAD.format(
    title="Publications — Mohammad Ardha", path="publications.html",
    desc="Complete list of peer-reviewed publications by Mohammad Ardha (BRIN): InSAR land subsidence, remote sensing, hazards and GeoAI in Indonesia.",
) + NAV + f"""
<header class="page-head"><div class="wrap">
  <div class="eyebrow">Publications</div>
  <h1>All publications</h1>
  <p>Peer-reviewed journal articles, conference papers and book chapters on InSAR land subsidence, multisensor remote sensing, hazards and GeoAI. Compiled from OpenAlex, with each entry linked to its publisher record or an open-access copy.</p>
  <div class="stats">
    <div>27<span>Scopus documents</span></div>
    <div>150<span>Citations</span></div>
    <div>8<span>h-index</span></div>
    <div>{min(years)}–{max(years)}<span>Years</span></div>
  </div>
  <p class="stats-src">Scopus author profile 57214826501, checked 12 December 2026. This page lists {len(works)} works: 27 are indexed by Scopus, {len(works) - 27} are not (marked below). Google Scholar reports {242} citations and h-index 10 for the same profile. Citation counts on individual entries come from OpenAlex.</p>
</div></header>

<main id="main"><div class="wrap">
  <div class="toolbar">
    <input id="q" type="search" placeholder="Search title, journal or year…" aria-label="Search publications">
    <select id="f" aria-label="Filter by type">
      <option value="all">All types ({len(works)})</option>
      <option value="article">Journal articles ({n_art})</option>
      <option value="conference-paper">Conference papers ({n_conf})</option>
      <option value="book-chapter">Book chapters ({n_book})</option>
    </select>
    <select id="t" aria-label="Filter by topic">
      <option value="all">All topics</option>
      <option value="subsidence">Subsidence &amp; InSAR</option>
      <option value="hazard">Hazards</option>
      <option value="land">Land &amp; ecosystems</option>
      <option value="geoai">GeoAI &amp; automation</option>
    </select>
  </div>
  <div class="count" id="count" aria-live="polite"></div>
  <ul class="pubs" id="list">
{entries}
  </ul>
  <div class="more"><a class="btn" href="https://scholar.google.com/citations?user=w-AVWDYAAAAJ&amp;view_op=list_works&amp;sortby=pubdate" target="_blank" rel="noopener noreferrer">Google Scholar →</a> <a class="btn" href="https://www.scopus.com/authid/detail.uri?authorId=57214826501" target="_blank" rel="noopener noreferrer">Scopus profile →</a> <a class="btn" href="https://orcid.org/0009-0008-8562-9225" target="_blank" rel="noopener noreferrer">ORCID →</a></div>
</div></main>
{FOOT}

<script src="/assets/pubs.js" defer></script>
</body>
</html>
"""
(SITE / "publications.html").write_text(pubs)
print("publications.html", len(pubs), "bytes;", len(works), "entries; h-index", h, "cites", sum(cites))
