#!/usr/bin/env python3
"""
Generate light and dark SVG assets + motion specs under assets/readme/
for Mohammad Favas S's GitHub profile README.
"""
from __future__ import annotations

import datetime
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets" / "readme"
SOURCE_DIR = ASSETS_DIR / "source"
DATA_PATH = ROOT / "data" / "contributions.json"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"

THEMES = {
    "light": {
        "bg": "#f7f5f0",
        "bg_alt": "#eeebe3",
        "card": "#ffffff",
        "card_alt": "#f3f0e8",
        "contrast": "#111317",
        "contrast_card": "#181c23",
        "contrast_border": "#2a303c",
        "contrast_ink": "#f3f4f6",
        "contrast_muted": "#9ca3af",
        "border": "#d6d1c4",
        "ink": "#111317",
        "ink_soft": "#374151",
        "muted": "#5b616e",
        "vermilion": "#d9381e",
        "vermilion_soft": "#fdeae6",
        "emerald": "#0d6e4f",
        "emerald_soft": "#e3f5ee",
        "cobalt": "#1e40af",
        "cobalt_soft": "#e5edff",
        "bar_bg": "#e4dfd3",
        "heatmap": ["#e6e1d5", "#a7dfc2", "#52be89", "#1d965f", "#0d6e4f", "#064430"],
    },
    "dark": {
        "bg": "#11161f",
        "bg_alt": "#161d29",
        "card": "#18202c",
        "card_alt": "#1d2636",
        "contrast": "#0b0f17",
        "contrast_card": "#131a26",
        "contrast_border": "#263143",
        "contrast_ink": "#f0f6fc",
        "contrast_muted": "#8b949e",
        "border": "#283244",
        "ink": "#f0f6fc",
        "ink_soft": "#c9d1d9",
        "muted": "#8b949e",
        "vermilion": "#f87171",
        "vermilion_soft": "#331a1d",
        "emerald": "#34d399",
        "emerald_soft": "#102b22",
        "cobalt": "#60a5fa",
        "cobalt_soft": "#152542",
        "bar_bg": "#212a3a",
        "heatmap": ["#1c2330", "#0e4429", "#006d32", "#26a641", "#39d353", "#69f0a0"],
    },
}


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def build_hero(theme_name: str, t: dict) -> tuple[str, dict]:
    w, h = 1200, 440
    top_h = 54
    panel_x, panel_y, panel_w, panel_h = 682, 74, 476, 330

    tracks = [
        ("track-01", "01", "Web Exploitation", "Burp Suite, Caido, ffuf, Nuclei", "OFFENSE", t["vermilion"], "#331a1d", "#fca5a5"),
        ("track-02", "02", "Auth & Logic Flaws", "Session & workflow bypasses", "OFFENSE", t["vermilion"], "#331a1d", "#fca5a5"),
        ("track-03", "03", "Threat Detection", "Wazuh SIEM, Splunk, auditd", "DEFENSE", "#34d399", "#102b22", "#6ee7b7"),
        ("track-04", "04", "Custom Tooling", "Go, Python, Bash utilities", "CODE", "#60a5fa", "#152542", "#93c5fd"),
    ]

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="hero-title hero-desc">',
        '<title id="hero-title">Mohammad Favas S — Cybersecurity Researcher</title>',
        '<desc id="hero-desc">Profile header for Mohammad Favas S (ibfavas): Cybersecurity Researcher, Bug Bounty Hunter, and Certified SOC Analyst based in Kerala, India.</desc>',
        '<defs>',
        f'<clipPath id="hero-clip"><rect width="{w}" height="{h}" rx="20"/></clipPath>',
        '</defs>',
        '<g clip-path="url(#hero-clip)">',
        f'<rect width="{w}" height="{h}" rx="20" fill="{t["bg"]}"/>',
        f'<rect x="0" y="0" width="{w}" height="{top_h}" fill="{t["bg_alt"]}"/>',
        f'<line x1="0" y1="{top_h}" x2="{w}" y2="{top_h}" stroke="{t["border"]}" stroke-width="1.5"/>',
        f'<line x1="650" y1="{top_h}" x2="650" y2="{h}" stroke="{t["border"]}" stroke-width="1"/>',
        '</g>',
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="19" fill="none" stroke="{t["border"]}" stroke-width="1.5"/>',
        f'<text x="44" y="33" font-family="{MONO}" font-size="16" font-weight="700" letter-spacing="1.1" fill="{t["muted"]}">IBFAVAS · SECURITY RESEARCH &amp; DEFENSE</text>',
        f'<circle cx="716" cy="27" r="5" fill="{t["emerald"]}"/>',
        f'<text x="1158" y="33" font-family="{MONO}" font-size="16" font-weight="600" fill="{t["emerald"]}" text-anchor="end">KERALA, INDIA (IST) · OPEN TO VAPT &amp; ROLES</text>',
        '<g id="hero-identity">',
        f'<rect x="44" y="84" width="10" height="10" rx="2" fill="{t["vermilion"]}"/>',
        f'<text x="64" y="95" font-family="{MONO}" font-size="16" font-weight="700" letter-spacing="1" fill="{t["vermilion"]}">SECURITY PROFILE // IBFAVAS</text>',
        f'<text x="44" y="162" font-family="{SANS}" font-size="58" font-weight="800" letter-spacing="-1.5" fill="{t["ink"]}">Mohammad</text>',
        f'<text x="44" y="224" font-family="{SANS}" font-size="58" font-weight="800" letter-spacing="-1.5" fill="{t["ink"]}">Favas S<tspan fill="{t["vermilion"]}">.</tspan></text>',
        f'<text x="44" y="268" font-family="{SANS}" font-size="22" font-weight="600" fill="{t["ink_soft"]}">Cybersecurity Researcher · Bug Bounty Hunter</text>',
        f'<text x="44" y="298" font-family="{SANS}" font-size="20" fill="{t["muted"]}">Certified SOC Analyst</text>',
        '</g>',
        '<g id="hero-disciplines">',
        f'<line x1="44" y1="326" x2="620" y2="326" stroke="{t["border"]}" stroke-width="1"/>',
        f'<text x="44" y="356" font-family="{MONO}" font-size="16" font-weight="700" fill="{t["vermilion"]}">01 / OFFENSE</text>',
        f'<text x="44" y="384" font-family="{SANS}" font-size="18" font-weight="600" fill="{t["ink"]}">Web &amp; Auth</text>',
        f'<line x1="226" y1="338" x2="226" y2="400" stroke="{t["border"]}" stroke-width="1"/>',
        f'<text x="246" y="356" font-family="{MONO}" font-size="16" font-weight="700" fill="{t["emerald"]}">02 / DEFENSE</text>',
        f'<text x="246" y="384" font-family="{SANS}" font-size="18" font-weight="600" fill="{t["ink"]}">SIEM &amp; Audit</text>',
        f'<line x1="428" y1="338" x2="428" y2="400" stroke="{t["border"]}" stroke-width="1"/>',
        f'<text x="448" y="356" font-family="{MONO}" font-size="16" font-weight="700" fill="{t["cobalt"]}">03 / CODE</text>',
        f'<text x="448" y="384" font-family="{SANS}" font-size="18" font-weight="600" fill="{t["ink"]}">Go · Py · Bash</text>',
        '</g>',
        '<g id="ledger-frame">',
        f'<rect x="{panel_x}" y="{panel_y}" width="{panel_w}" height="{panel_h}" rx="14" fill="{t["contrast"]}" stroke="{t["contrast_border"]}" stroke-width="1"/>',
        f'<text x="{panel_x + 22}" y="{panel_y + 32}" font-family="{MONO}" font-size="16" font-weight="700" letter-spacing="1" fill="{t["contrast_muted"]}">ACTIVE FOCUS</text>',
        f'<text x="{panel_x + panel_w - 22}" y="{panel_y + 32}" font-family="{MONO}" font-size="16" fill="#34d399" text-anchor="end">OFFENSE + DEFENSE</text>',
        f'<line x1="{panel_x + 22}" y1="{panel_y + 44}" x2="{panel_x + panel_w - 22}" y2="{panel_y + 44}" stroke="{t["contrast_border"]}" stroke-width="1"/>',
        '</g>',
    ]

    layers = [
        {
            "id": "hero-disciplines",
            "enter": {"start": 0.15, "end": 0.65, "from": [0, 10]},
            "exit": {"start": 4.45, "end": 4.90, "to": [0, 0]},
        }
    ]

    row_y = panel_y + 56
    row_h = 60
    row_gap = 8
    for idx, (row_id, num, title, detail, tag, accent, tag_bg, tag_fg) in enumerate(tracks):
        y = row_y + idx * (row_h + row_gap)
        parts.extend([
            f'<g id="{row_id}">',
            f'<rect x="{panel_x + 18}" y="{y}" width="{panel_w - 36}" height="{row_h}" rx="9" fill="{t["contrast_card"]}" stroke="{t["contrast_border"]}" stroke-width="1"/>',
            f'<rect x="{panel_x + 18}" y="{y + 12}" width="4" height="{row_h - 24}" rx="2" fill="{accent}"/>',
            f'<text x="{panel_x + 34}" y="{y + 26}" font-family="{MONO}" font-size="16" font-weight="700" fill="{t["contrast_muted"]}">{num}</text>',
            f'<text x="{panel_x + 66}" y="{y + 26}" font-family="{SANS}" font-size="20" font-weight="700" fill="{t["contrast_ink"]}">{esc(title)}</text>',
            f'<text x="{panel_x + 66}" y="{y + 48}" font-family="{SANS}" font-size="18" fill="{t["contrast_muted"]}">{esc(detail)}</text>',
            f'<rect x="{panel_x + panel_w - 114}" y="{y + 16}" width="82" height="28" rx="6" fill="{tag_bg}"/>',
            f'<text x="{panel_x + panel_w - 73}" y="{y + 35}" font-family="{MONO}" font-size="14" font-weight="700" fill="{tag_fg}" text-anchor="middle">{tag}</text>',
            '</g>',
        ])
        t0 = 0.25 + idx * 0.28
        layers.append({
            "id": row_id,
            "enter": {"start": round(t0, 2), "end": round(t0 + 0.45, 2), "from": [18, 0]},
            "exit": {"start": 4.45, "end": 4.90, "to": [0, 0]},
        })

    parts.append("</svg>")
    spec = {
        "width": 1200,
        "fps": 24,
        "duration": 5.0,
        "colors": 256,
        "dither": "none",
        "clip_to_base_alpha": True,
        "max_size_mb": 2.0,
        "reveals": [],
        "layers": layers,
    }
    return "\n".join(parts) + "\n", spec


def build_nav_pills(t: dict) -> dict[str, str]:
    pills = [
        ("github", "GitHub · ibfavas", 204, t["ink"], t["card"], t["border"]),
        ("linkedin", "LinkedIn · ibfavas", 218, t["cobalt"], t["card"], t["border"]),
        ("x", "X · @ibfavas", 174, t["ink"], t["card"], t["border"]),
        ("instagram", "Instagram · @ibfavas", 232, t["vermilion"], t["card"], t["border"]),
        ("email", "favassalam88@gmail.com", 282, t["emerald"], t["card"], t["border"]),
    ]
    out: dict[str, str] = {}
    for slug, label, w, dot_col, fill_col, stroke_col in pills:
        h = 46
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="nav-{slug}">\n'
            f'<title id="nav-{slug}">{esc(label)}</title>\n'
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="10" fill="{fill_col}" stroke="{stroke_col}" stroke-width="1.5"/>\n'
            f'<circle cx="20" cy="{h / 2}" r="4.5" fill="{dot_col}"/>\n'
            f'<text x="34" y="29" font-family="{MONO}" font-size="16" font-weight="700" fill="{t["ink"]}">{esc(label)}</text>\n'
            '</svg>\n'
        )
        out[slug] = svg
    return out


def project_motif(slug: str, t: dict) -> str:
    """Mini bespoke vector diagram on the right side of each clickable project card."""
    x0, y0 = 428, 30
    if slug == "peelr":
        # JS bundle -> 3 findings branches (secrets, XSS, endpoints)
        return (
            f'<g id="motif-peelr">'
            f'<rect x="{x0}" y="{y0}" width="122" height="160" rx="10" fill="{t["card_alt"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<rect x="{x0 + 14}" y="{y0 + 18}" width="94" height="24" rx="5" fill="{t["vermilion_soft"]}"/>'
            f'<text x="{x0 + 61}" y="{y0 + 35}" font-family="{MONO}" font-size="13" font-weight="700" fill="{t["vermilion"]}" text-anchor="middle">app.min.js</text>'
            f'<line x1="{x0 + 61}" y1="{y0 + 42}" x2="{x0 + 61}" y2="{y0 + 132}" stroke="{t["border"]}" stroke-width="1.5"/>'
            f'<line x1="{x0 + 61}" y1="{y0 + 66}" x2="{x0 + 26}" y2="{y0 + 66}" stroke="{t["vermilion"]}" stroke-width="1.5"/>'
            f'<rect x="{x0 + 14}" y="{y0 + 54}" width="94" height="24" rx="5" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<text x="{x0 + 61}" y="{y0 + 71}" font-family="{MONO}" font-size="13" fill="{t["ink"]}" text-anchor="middle">secrets</text>'
            f'<rect x="{x0 + 14}" y="{y0 + 88}" width="94" height="24" rx="5" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<text x="{x0 + 61}" y="{y0 + 105}" font-family="{MONO}" font-size="13" fill="{t["ink"]}" text-anchor="middle">XSS sinks</text>'
            f'<rect x="{x0 + 14}" y="{y0 + 122}" width="94" height="24" rx="5" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<text x="{x0 + 61}" y="{y0 + 139}" font-family="{MONO}" font-size="13" fill="{t["ink"]}" text-anchor="middle">endpoints</text>'
            '</g>'
        )
    if slug == "cti":
        # Open feeds -> score & enrich -> Wazuh
        return (
            f'<g id="motif-cti">'
            f'<rect x="{x0}" y="{y0}" width="122" height="160" rx="10" fill="{t["card_alt"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<rect x="{x0 + 14}" y="{y0 + 16}" width="94" height="24" rx="5" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<text x="{x0 + 61}" y="{y0 + 33}" font-family="{MONO}" font-size="13" fill="{t["muted"]}" text-anchor="middle">open feeds</text>'
            f'<line x1="{x0 + 61}" y1="{y0 + 40}" x2="{x0 + 61}" y2="{y0 + 58}" stroke="{t["emerald"]}" stroke-width="1.8"/>'
            f'<rect x="{x0 + 14}" y="{y0 + 60}" width="94" height="32" rx="6" fill="{t["card"]}" stroke="{t["emerald"]}" stroke-width="1.2"/>'
            f'<text x="{x0 + 61}" y="{y0 + 81}" font-family="{MONO}" font-size="13" font-weight="700" fill="{t["ink"]}" text-anchor="middle">score IOCs</text>'
            f'<line x1="{x0 + 61}" y1="{y0 + 92}" x2="{x0 + 61}" y2="{y0 + 112}" stroke="{t["emerald"]}" stroke-width="1.8"/>'
            f'<rect x="{x0 + 14}" y="{y0 + 114}" width="94" height="30" rx="6" fill="{t["emerald_soft"]}"/>'
            f'<text x="{x0 + 61}" y="{y0 + 134}" font-family="{MONO}" font-size="14" font-weight="700" fill="{t["emerald"]}" text-anchor="middle">Wazuh</text>'
            '</g>'
        )
    if slug == "wazuh":
        # Arch Linux + CIS + Auditd stacked defense layers
        return (
            f'<g id="motif-wazuh">'
            f'<rect x="{x0}" y="{y0}" width="122" height="160" rx="10" fill="{t["card_alt"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<rect x="{x0 + 14}" y="{y0 + 18}" width="94" height="34" rx="6" fill="{t["emerald_soft"]}"/>'
            f'<text x="{x0 + 61}" y="{y0 + 40}" font-family="{MONO}" font-size="14" font-weight="700" fill="{t["emerald"]}" text-anchor="middle">Wazuh SIEM</text>'
            f'<rect x="{x0 + 14}" y="{y0 + 64}" width="94" height="34" rx="6" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<text x="{x0 + 61}" y="{y0 + 86}" font-family="{MONO}" font-size="14" font-weight="700" fill="{t["ink"]}" text-anchor="middle">auditd</text>'
            f'<rect x="{x0 + 14}" y="{y0 + 110}" width="94" height="34" rx="6" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<text x="{x0 + 61}" y="{y0 + 132}" font-family="{MONO}" font-size="14" font-weight="700" fill="{t["ink"]}" text-anchor="middle">Arch CIS</text>'
            '</g>'
        )
    # siteguard: 28 checks + uptime pulse
    dots = []
    for r in range(4):
        for c in range(7):
            dx = x0 + 17 + c * 13
            dy = y0 + 22 + r * 14
            col = t["cobalt"] if (r * 7 + c) % 9 != 0 else t["emerald"]
            dots.append(f'<rect x="{dx}" y="{dy}" width="9" height="9" rx="2" fill="{col}"/>')
    return (
        f'<g id="motif-siteguard">'
        f'<rect x="{x0}" y="{y0}" width="122" height="160" rx="10" fill="{t["card_alt"]}" stroke="{t["border"]}" stroke-width="1"/>'
        + "".join(dots)
        + f'<text x="{x0 + 61}" y="{y0 + 96}" font-family="{MONO}" font-size="13" font-weight="700" fill="{t["ink"]}" text-anchor="middle">28 CHECKS</text>'
        f'<path d="M {x0 + 16} {y0 + 128} L {x0 + 36} {y0 + 128} L {x0 + 46} {y0 + 114} L {x0 + 58} {y0 + 142} L {x0 + 68} {y0 + 128} L {x0 + 106} {y0 + 128}" fill="none" stroke="{t["emerald"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
        '</g>'
    )


def build_project_cards(t: dict) -> dict[str, str]:
    w, h = 580, 220
    cards = [
        {
            "slug": "peelr",
            "category": "OFFENSIVE RECON",
            "title": "Peelr v3",
            "line1": "Go JavaScript recon & triage scanner",
            "line2": "for secrets, XSS sinks, and endpoints",
            "meta": "Go · Dark Security Console",
            "accent": t["vermilion"],
            "badge_bg": t["vermilion_soft"],
        },
        {
            "slug": "cti",
            "category": "THREAT INTEL",
            "title": "threat-intel-pipeline",
            "line1": "Automated CTI engine that ingests,",
            "line2": "scores, and enriches open IOCs",
            "meta": "Python · Wazuh Integration",
            "accent": t["emerald"],
            "badge_bg": t["emerald_soft"],
        },
        {
            "slug": "wazuh",
            "category": "DETECTION LAB",
            "title": "arch-linux-wazuh-lab",
            "line1": "CIS hardening paired with SIEM",
            "line2": "instrumentation on Arch Linux",
            "meta": "Wazuh · auditd · CIS",
            "accent": t["emerald"],
            "badge_bg": t["emerald_soft"],
        },
        {
            "slug": "siteguard",
            "category": "WEB MONITORING",
            "title": "SiteGuard",
            "line1": "Website security monitor with",
            "line2": "28 checks and uptime alerts",
            "meta": "Python · Flask Dashboard",
            "accent": t["cobalt"],
            "badge_bg": t["cobalt_soft"],
        },
    ]

    out: dict[str, str] = {}
    for c in cards:
        slug = c["slug"]
        badge_w = round(len(c["category"]) * 9.2 + 24)
        svg = "\n".join([
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="card-{slug}-t card-{slug}-d">',
            f'<title id="card-{slug}-t">{esc(c["title"])}</title>',
            f'<desc id="card-{slug}-d">{esc(c["line1"] + " " + c["line2"])}</desc>',
            '<defs>',
            f'<clipPath id="clip-{slug}"><rect width="{w}" height="{h}" rx="16"/></clipPath>',
            '</defs>',
            f'<g clip-path="url(#clip-{slug})">',
            f'<rect width="{w}" height="{h}" rx="16" fill="{t["card"]}"/>',
            f'<rect x="0" y="0" width="7" height="{h}" fill="{c["accent"]}"/>',
            '</g>',
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="15" fill="none" stroke="{t["border"]}" stroke-width="1.5"/>',
            f'<rect x="28" y="26" width="{badge_w}" height="26" rx="6" fill="{c["badge_bg"]}"/>',
            f'<text x="{28 + badge_w / 2}" y="44" font-family="{MONO}" font-size="14" font-weight="700" fill="{c["accent"]}" text-anchor="middle">{esc(c["category"])}</text>',
            f'<text x="28" y="88" font-family="{SANS}" font-size="28" font-weight="800" fill="{t["ink"]}">{esc(c["title"])}</text>',
            f'<text x="28" y="122" font-family="{SANS}" font-size="18" fill="{t["ink_soft"]}">{esc(c["line1"])}</text>',
            f'<text x="28" y="148" font-family="{SANS}" font-size="18" fill="{t["ink_soft"]}">{esc(c["line2"])}</text>',
            f'<text x="28" y="190" font-family="{MONO}" font-size="16" font-weight="600" fill="{t["muted"]}">{esc(c["meta"])}</text>',
            project_motif(slug, t),
            '</svg>',
        ]) + "\n"
        out[slug] = svg
    return out


def level_for(count: int) -> int:
    if count == 0:
        return 0
    if count <= 2:
        return 1
    if count <= 5:
        return 2
    if count <= 10:
        return 3
    if count <= 20:
        return 4
    return 5


def build_grid(days: list[dict]) -> list[list]:
    first = datetime.date.fromisoformat(days[0]["date"])
    lead_pad = (first.weekday() + 1) % 7
    grid = []
    col = [None] * lead_pad
    for d in days:
        date = datetime.date.fromisoformat(d["date"])
        weekday = (date.weekday() + 1) % 7
        while len(col) < weekday:
            col.append(None)
        col.append((d["date"], d["count"], level_for(d["count"])))
        if len(col) == 7:
            grid.append(col)
            col = []
    if col:
        while len(col) < 7:
            col.append(None)
        grid.append(col)
    return grid


def build_heatmap(data: dict, t: dict) -> tuple[str, dict]:
    w, h = 1200, 410
    days = data["days"]
    grid = build_grid(days)
    n_cols = len(grid)

    cell = 16
    gap = 4
    step = cell + gap
    grid_w = n_cols * step - gap
    grid_left = (w - grid_w + 56) // 2
    grid_top = 92
    top_h = 46

    month_labels = []
    seen_months = set()
    for ci, column in enumerate(grid):
        for cell_data in column:
            if cell_data is None:
                continue
            date = datetime.date.fromisoformat(cell_data[0])
            key = (date.year, date.month)
            if key not in seen_months and date.day <= 7:
                seen_months.add(key)
                month_labels.append((ci, date.strftime("%b")))
            break

    rng = data["range"]
    palette = t["heatmap"]
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="hm-title hm-desc">',
        '<title id="hm-title">Mohammad Favas S — 12-Month GitHub Activity</title>',
        f'<desc id="hm-desc">Contribution graph and monthly cadence from {rng["start"]} to {rng["end"]}: {data["total_contributions"]} contributions across {data["active_days"]} active days.</desc>',
        '<defs>',
        f'<clipPath id="hm-clip"><rect width="{w}" height="{h}" rx="18"/></clipPath>',
        '</defs>',
        '<g clip-path="url(#hm-clip)">',
        f'<rect width="{w}" height="{h}" rx="18" fill="{t["bg"]}"/>',
        f'<rect x="0" y="0" width="{w}" height="{top_h}" fill="{t["bg_alt"]}"/>',
        f'<line x1="0" y1="{top_h}" x2="{w}" y2="{top_h}" stroke="{t["border"]}" stroke-width="1.5"/>',
        '</g>',
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="17" fill="none" stroke="{t["border"]}" stroke-width="1.5"/>',
        f'<circle cx="32" cy="{top_h / 2}" r="5" fill="{t["emerald"]}"/>',
        f'<text x="48" y="29" font-family="{MONO}" font-size="16" font-weight="700" letter-spacing="1" fill="{t["muted"]}">CONTRIBUTION TELEMETRY · 12 MONTHS</text>',
        f'<text x="{w - 36}" y="29" font-family="{MONO}" font-size="16" fill="{t["muted"]}" text-anchor="end">{rng["start"]} to {rng["end"]}</text>',
    ]

    for ci, label in month_labels:
        mx = grid_left + ci * step
        parts.append(f'<text x="{mx}" y="{grid_top - 12}" font-family="{MONO}" font-size="18" fill="{t["muted"]}">{label}</text>')

    for wi, wname in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        wy = grid_top + wi * step + cell * 0.8
        parts.append(f'<text x="{grid_left - 14}" y="{wy:.1f}" font-family="{MONO}" font-size="18" fill="{t["muted"]}" text-anchor="end">{wname}</text>')

    band_size = max(1, (n_cols + 10) // 11)
    layers = []
    for band_idx, start_col in enumerate(range(0, n_cols, band_size)):
        band_id = f"week-band-{band_idx}"
        parts.append(f'<g id="{band_id}">')
        for ci in range(start_col, min(n_cols, start_col + band_size)):
            gx = grid_left + ci * step
            for ri, cell_data in enumerate(grid[ci]):
                if cell_data is None:
                    continue
                date_s, count, lvl = cell_data
                gy = grid_top + ri * step
                plural = "s" if count != 1 else ""
                parts.append(
                    f'<rect x="{gx}" y="{gy}" width="{cell}" height="{cell}" rx="3" fill="{palette[lvl]}">'
                    f'<title>{date_s}: {count} contribution{plural}</title></rect>'
                )
        parts.append('</g>')
        t0 = 0.15 + band_idx * 0.12
        layers.append({
            "id": band_id,
            "enter": {"start": round(t0, 2), "end": round(t0 + 0.35, 2), "from": [0, -8]},
            "exit": {"start": 4.65, "end": 5.05, "to": [0, 0]},
        })

    # Monthly sparkline cadence strip from real monthly totals (excluding partial leading/trailing or showing last 12 months)
    monthly = data["monthly"][-12:]
    max_m = max((m["total"] for m in monthly), default=1) or 1
    bar_y_base = grid_top + 7 * step + 54
    bar_max_h = 34
    bar_x0 = 40
    bar_slot = 46

    parts.append('<g id="monthly-cadence">')
    parts.append(f'<text x="40" y="{bar_y_base - 14}" font-family="{MONO}" font-size="15" font-weight="700" fill="{t["muted"]}">MONTHLY</text>')
    bar_start_x = 138
    for mi, m in enumerate(monthly):
        bx = bar_start_x + mi * bar_slot
        bh = max(4, round((m["total"] / max_m) * bar_max_h)) if m["total"] > 0 else 4
        by = bar_y_base - bh
        col = t["emerald"] if m["total"] >= 20 else (palette[2] if m["total"] > 0 else t["bar_bg"])
        parts.append(f'<rect x="{bx}" y="{by}" width="26" height="{bh}" rx="3" fill="{col}"/>')
        mon_lbl = datetime.date.fromisoformat(m["month"] + "-01").strftime("%b")
        parts.append(f'<text x="{bx + 13}" y="{bar_y_base + 18}" font-family="{MONO}" font-size="14" fill="{t["muted"]}" text-anchor="middle">{mon_lbl}</text>')
    parts.append('</g>')

    # Legend right-aligned next to monthly cadence
    leg_y = grid_top + 7 * step + 18
    grid_right = grid_left + grid_w
    lx_start = grid_right - len(palette) * 20 - 54
    parts.append(f'<text x="{lx_start - 10}" y="{leg_y + 14}" font-family="{MONO}" font-size="18" fill="{t["muted"]}" text-anchor="end">Less</text>')
    lx = lx_start
    for color in palette:
        parts.append(f'<rect x="{lx}" y="{leg_y}" width="16" height="16" rx="3" fill="{color}"/>')
        lx += 20
    parts.append(f'<text x="{lx + 4}" y="{leg_y + 14}" font-family="{MONO}" font-size="18" fill="{t["muted"]}">More</text>')

    sep_y = bar_y_base + 34
    parts.append(f'<line x1="36" y1="{sep_y}" x2="{w - 36}" y2="{sep_y}" stroke="{t["border"]}" stroke-width="1"/>')

    cs = data["current_streak"]["length"]
    ls = data["longest_streak"]["length"]
    total = data["total_contributions"]
    active = data["active_days"]
    best = data["best_day"]
    cs_unit = "day" if cs == 1 else "days"
    ls_unit = "day" if ls == 1 else "days"

    ly = sep_y + 40
    parts.extend([
        '<g id="heatmap-stats">',
        f'<text x="40" y="{ly}" font-family="{SANS}" font-size="20" fill="{t["ink"]}">'
        f'<tspan font-family="{MONO}" font-weight="800" fill="{t["emerald"]}">{total:,}</tspan> contributions  ·  '
        f'<tspan font-family="{MONO}" font-weight="700" fill="{t["ink"]}">{active}</tspan> active days</text>',
        f'<text x="{w // 2 + 20}" y="{ly}" font-family="{SANS}" font-size="20" fill="{t["ink_soft"]}" text-anchor="middle">'
        f'Streak <tspan font-family="{MONO}" font-weight="700" fill="{t["cobalt"]}">{cs}</tspan> {cs_unit}  ·  '
        f'Longest <tspan font-family="{MONO}" font-weight="700" fill="{t["cobalt"]}">{ls}</tspan> {ls_unit}</text>',
        f'<text x="{w - 40}" y="{ly}" font-family="{SANS}" font-size="20" fill="{t["ink_soft"]}" text-anchor="end">'
        f'Best day <tspan font-family="{MONO}" font-weight="800" fill="{t["vermilion"]}">{best["count"]}</tspan> on {best["date"]}</text>',
        '</g>',
    ])

    layers.append({
        "id": "monthly-cadence",
        "enter": {"start": 1.45, "end": 1.95, "from": [0, 8]},
        "exit": {"start": 4.65, "end": 5.05, "to": [0, 0]},
    })
    layers.append({
        "id": "heatmap-stats",
        "enter": {"start": 1.65, "end": 2.15, "from": [0, 8]},
        "exit": {"start": 4.65, "end": 5.05, "to": [0, 0]},
    })

    parts.append("</svg>")
    spec = {
        "width": 1200,
        "fps": 24,
        "duration": 5.1,
        "colors": 192,
        "dither": "none",
        "clip_to_base_alpha": True,
        "max_size_mb": 2.0,
        "reveals": [],
        "layers": layers,
    }
    return "\n".join(parts) + "\n", spec


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    SOURCE_DIR.mkdir(parents=True, exist_ok=True)

    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))

    for theme_name, theme in THEMES.items():
        hero_svg, hero_spec = build_hero(theme_name, theme)
        (ASSETS_DIR / f"hero-{theme_name}.svg").write_text(hero_svg, encoding="utf-8")
        (SOURCE_DIR / f"hero-{theme_name}-motion.json").write_text(json.dumps(hero_spec, indent=2) + "\n", encoding="utf-8")

        hm_svg, hm_spec = build_heatmap(data, theme)
        (ASSETS_DIR / f"activity-heatmap-{theme_name}.svg").write_text(hm_svg, encoding="utf-8")
        (SOURCE_DIR / f"activity-heatmap-{theme_name}-motion.json").write_text(json.dumps(hm_spec, indent=2) + "\n", encoding="utf-8")

        for slug, svg_text in build_nav_pills(theme).items():
            (ASSETS_DIR / f"nav-{slug}-{theme_name}.svg").write_text(svg_text, encoding="utf-8")

        for slug, svg_text in build_project_cards(theme).items():
            (ASSETS_DIR / f"card-{slug}-{theme_name}.svg").write_text(svg_text, encoding="utf-8")

    print("Generated light & dark SVG assets and motion specs in", ASSETS_DIR)


if __name__ == "__main__":
    main()
