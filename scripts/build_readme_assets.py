#!/usr/bin/env python3
"""
Generate static SVG assets and motion specs under assets/readme/
in a Swiss Security Monograph & Signal Telemetry style.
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

# Warm Architectural Paper + Carbon Ink + Vermilion / Emerald / Cobalt Signals
PAPER = "#f7f5f0"
PAPER_ALT = "#efece4"
CARD = "#ffffff"
CARBON = "#111317"
CARBON_PANEL = "#181c23"
BORDER = "#d6d1c4"
BORDER_DARK = "#2a303c"
INK = "#111317"
INK_SOFT = "#374151"
MUTED = "#5b616e"
INK_LIGHT = "#f3f4f6"
MUTED_LIGHT = "#9ca3af"

VERMILION = "#d9381e"
VERMILION_BG = "#2b1614"
EMERALD = "#0d6e4f"
EMERALD_BRIGHT = "#34d399"
EMERALD_BG = "#102821"
COBALT = "#1e40af"
COBALT_BRIGHT = "#60a5fa"
COBALT_BG = "#142038"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"

# Warm editorial paper -> deep forest emerald heatmap scale
HEATMAP_PALETTE = ["#e6e1d5", "#a7dfc2", "#52be89", "#1d965f", "#0d6e4f", "#064430"]


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def crosshair(cx: int, cy: int, color: str = BORDER) -> str:
    return (
        f'<line x1="{cx - 6}" y1="{cy}" x2="{cx + 6}" y2="{cy}" stroke="{color}" stroke-width="1.2"/>'
        f'<line x1="{cx}" y1="{cy - 6}" x2="{cx}" y2="{cy + 6}" stroke="{color}" stroke-width="1.2"/>'
    )


def build_hero() -> tuple[str, dict]:
    w, h = 1200, 460
    top_h = 56
    panel_x, panel_y, panel_w, panel_h = 684, 78, 474, 344

    focus_rows = [
        ("focus-row-01", "01", "Web Exploitation", "Burp Suite, Caido, ffuf, Nuclei", "OFFENSE", VERMILION, VERMILION_BG, "#fca5a5"),
        ("focus-row-02", "02", "Auth & Logic Flaws", "Session & workflow bypasses", "OFFENSE", VERMILION, VERMILION_BG, "#fca5a5"),
        ("focus-row-03", "03", "Threat Detection", "Wazuh SIEM, Splunk, auditd", "DEFENSE", EMERALD_BRIGHT, EMERALD_BG, "#6ee7b7"),
        ("focus-row-04", "04", "Custom Tooling", "Go, Python, Bash utilities", "CODE", COBALT_BRIGHT, COBALT_BG, "#93c5fd"),
    ]

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="hero-title hero-desc">',
        '<title id="hero-title">Mohammad Favas S — Cybersecurity Researcher</title>',
        '<desc id="hero-desc">Editorial profile header for Mohammad Favas S (ibfavas): Cybersecurity Researcher, Bug Bounty Hunter, and Certified SOC Analyst based in Kerala, India.</desc>',
        '<defs>',
        f'<clipPath id="hero-clip"><rect width="{w}" height="{h}" rx="20"/></clipPath>',
        '</defs>',
        '<g clip-path="url(#hero-clip)">',
        f'<rect width="{w}" height="{h}" rx="20" fill="{PAPER}"/>',
        f'<rect x="0" y="0" width="{w}" height="{top_h}" fill="{PAPER_ALT}"/>',
        f'<line x1="0" y1="{top_h}" x2="{w}" y2="{top_h}" stroke="{BORDER}" stroke-width="1.5"/>',
        f'<line x1="654" y1="{top_h}" x2="654" y2="{h}" stroke="{BORDER}" stroke-width="1"/>',
        crosshair(654, 240, "#bdb6a7"),
        '</g>',
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="19" fill="none" stroke="{BORDER}" stroke-width="1.5"/>',
        # Top editorial header bar
        f'<text x="44" y="34" font-family="{MONO}" font-size="16" font-weight="700" letter-spacing="1.2" fill="{MUTED}">IBFAVAS · SECURITY RESEARCH &amp; DEFENSE</text>',
        f'<circle cx="710" cy="28" r="5" fill="{EMERALD}"/>',
        f'<text x="1158" y="34" font-family="{MONO}" font-size="16" font-weight="600" fill="{EMERALD}" text-anchor="end">KERALA, INDIA (IST) · OPEN TO VAPT &amp; ROLES</text>',
        # Left editorial typography
        '<g id="hero-identity">',
        f'<rect x="44" y="87" width="10" height="10" rx="2" fill="{VERMILION}"/>',
        f'<text x="64" y="98" font-family="{MONO}" font-size="16" font-weight="700" letter-spacing="1" fill="{VERMILION}">SECURITY PROFILE // IBFAVAS</text>',
        f'<text x="44" y="170" font-family="{SANS}" font-size="60" font-weight="800" letter-spacing="-1.5" fill="{INK}">Mohammad</text>',
        f'<text x="44" y="234" font-family="{SANS}" font-size="60" font-weight="800" letter-spacing="-1.5" fill="{INK}">Favas S<tspan fill="{VERMILION}">.</tspan></text>',
        f'<text x="44" y="280" font-family="{SANS}" font-size="22" font-weight="600" fill="{INK_SOFT}">Cybersecurity Researcher · Bug Bounty Hunter</text>',
        f'<text x="44" y="312" font-family="{SANS}" font-size="20" fill="{MUTED}">Certified SOC Analyst</text>',
        '</g>',
        # Bottom-left 3 discipline columns
        '<g id="hero-disciplines">',
        f'<line x1="44" y1="342" x2="622" y2="342" stroke="{BORDER}" stroke-width="1"/>',
        f'<text x="44" y="372" font-family="{MONO}" font-size="16" font-weight="700" fill="{VERMILION}">01 / OFFENSE</text>',
        f'<text x="44" y="400" font-family="{SANS}" font-size="18" font-weight="600" fill="{INK}">Web &amp; Auth</text>',
        f'<line x1="226" y1="354" x2="226" y2="416" stroke="{BORDER}" stroke-width="1"/>',
        f'<text x="246" y="372" font-family="{MONO}" font-size="16" font-weight="700" fill="{EMERALD}">02 / DEFENSE</text>',
        f'<text x="246" y="400" font-family="{SANS}" font-size="18" font-weight="600" fill="{INK}">SIEM &amp; Audit</text>',
        f'<line x1="428" y1="354" x2="428" y2="416" stroke="{BORDER}" stroke-width="1"/>',
        f'<text x="448" y="372" font-family="{MONO}" font-size="16" font-weight="700" fill="{COBALT}">03 / CODE</text>',
        f'<text x="448" y="400" font-family="{SANS}" font-size="18" font-weight="600" fill="{INK}">Go · Py · Bash</text>',
        '</g>',
        # Right high-contrast carbon practice ledger
        '<g id="ledger-frame">',
        f'<rect x="{panel_x}" y="{panel_y}" width="{panel_w}" height="{panel_h}" rx="14" fill="{CARBON}"/>',
        f'<text x="{panel_x + 24}" y="{panel_y + 34}" font-family="{MONO}" font-size="16" font-weight="700" letter-spacing="1" fill="{MUTED_LIGHT}">PRACTICE LEDGER</text>',
        f'<text x="{panel_x + panel_w - 24}" y="{panel_y + 34}" font-family="{MONO}" font-size="16" fill="{EMERALD_BRIGHT}" text-anchor="end">4 ACTIVE TRACKS</text>',
        f'<line x1="{panel_x + 24}" y1="{panel_y + 48}" x2="{panel_x + panel_w - 24}" y2="{panel_y + 48}" stroke="{BORDER_DARK}" stroke-width="1"/>',
        '</g>',
    ]

    layers = [
        {
            "id": "hero-disciplines",
            "enter": {"start": 0.15, "end": 0.65, "from": [0, 10]},
            "exit": {"start": 4.45, "end": 4.90, "to": [0, 0]},
        }
    ]

    row_y = panel_y + 62
    row_h = 62
    row_gap = 8
    for idx, (row_id, num, title, detail, tag, accent, tag_bg, tag_fg) in enumerate(focus_rows):
        y = row_y + idx * (row_h + row_gap)
        parts.extend([
            f'<g id="{row_id}">',
            f'<rect x="{panel_x + 20}" y="{y}" width="{panel_w - 40}" height="{row_h}" rx="9" fill="{CARBON_PANEL}" stroke="{BORDER_DARK}" stroke-width="1"/>',
            f'<rect x="{panel_x + 20}" y="{y + 12}" width="4" height="{row_h - 24}" rx="2" fill="{accent}"/>',
            f'<text x="{panel_x + 36}" y="{y + 27}" font-family="{MONO}" font-size="16" font-weight="700" fill="{MUTED_LIGHT}">{num}</text>',
            f'<text x="{panel_x + 68}" y="{y + 27}" font-family="{SANS}" font-size="20" font-weight="700" fill="{INK_LIGHT}">{esc(title)}</text>',
            f'<text x="{panel_x + 68}" y="{y + 50}" font-family="{SANS}" font-size="18" fill="{MUTED_LIGHT}">{esc(detail)}</text>',
            f'<rect x="{panel_x + panel_w - 118}" y="{y + 16}" width="84" height="28" rx="6" fill="{tag_bg}"/>',
            f'<text x="{panel_x + panel_w - 76}" y="{y + 35}" font-family="{MONO}" font-size="14" font-weight="700" fill="{tag_fg}" text-anchor="middle">{tag}</text>',
            '</g>',
        ])
        t0 = 0.25 + idx * 0.30
        layers.append({
            "id": row_id,
            "enter": {"start": round(t0, 2), "end": round(t0 + 0.45, 2), "from": [18, 0]},
            "exit": {"start": 4.45, "end": 4.90, "to": [0, 0]},
        })

    parts.append("</svg>")
    motion_spec = {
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
    return "\n".join(parts) + "\n", motion_spec


def build_workflow() -> tuple[str, dict]:
    w, h = 1200, 310
    cards = [
        {
            "id": "card-peelr",
            "x": 40,
            "num": "01",
            "name": "Peelr v3",
            "lang": "Go · Security UI",
            "desc1": "JS recon and triage",
            "desc2": "Secrets, XSS, endpoints",
            "accent": VERMILION,
        },
        {
            "id": "card-siteguard",
            "x": 330,
            "num": "02",
            "name": "SiteGuard",
            "lang": "Python · Flask",
            "desc1": "Website monitor with",
            "desc2": "28 checks & alerts",
            "accent": COBALT,
        },
        {
            "id": "card-cti",
            "x": 620,
            "num": "03",
            "name": "CTI Pipeline",
            "lang": "Python · Wazuh",
            "desc1": "Ingests, scores, and",
            "desc2": "enriches open IOCs",
            "accent": EMERALD,
        },
        {
            "id": "card-wazuh",
            "x": 910,
            "num": "04",
            "name": "Wazuh Lab",
            "lang": "Arch · auditd",
            "desc1": "CIS hardening paired",
            "desc2": "with SIEM rules",
            "accent": EMERALD,
        },
    ]

    card_w, card_h, card_y = 250, 164, 68

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="wf-title wf-desc">',
        '<title id="wf-title">Project Architecture and Security Loop</title>',
        '<desc id="wf-desc">How Peelr v3, SiteGuard, threat-intel-pipeline, arch-linux-wazuh-detection-lab, and Breach Brief connect offensive research and defensive monitoring.</desc>',
        '<defs>',
        f'<clipPath id="wf-clip"><rect width="{w}" height="{h}" rx="18"/></clipPath>',
    ]
    for c in cards:
        parts.append(f'<clipPath id="{c["id"]}-clip"><rect x="{c["x"]}" y="{card_y}" width="{card_w}" height="{card_h}" rx="12"/></clipPath>')

    parts.extend([
        '</defs>',
        '<g clip-path="url(#wf-clip)">',
        f'<rect width="{w}" height="{h}" rx="18" fill="{PAPER}"/>',
        '</g>',
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="17" fill="none" stroke="{BORDER}" stroke-width="1.5"/>',
        f'<text x="40" y="38" font-family="{MONO}" font-size="16" font-weight="700" letter-spacing="1" fill="{MUTED}">HOW THE WORK CONNECTS</text>',
        f'<text x="1160" y="38" font-family="{SANS}" font-size="18" font-weight="600" fill="{INK_SOFT}" text-anchor="end">Offense, custom tooling, SIEM detection, and daily briefings</text>',
        f'<line x1="40" y1="52" x2="1160" y2="52" stroke="{BORDER}" stroke-width="1"/>',
    ])

    layers = []
    reveals = []

    for idx, c in enumerate(cards):
        x = c["x"]
        parts.extend([
            f'<g id="{c["id"]}">',
            f'<g clip-path="url(#{c["id"]}-clip)">',
            f'<rect x="{x}" y="{card_y}" width="{card_w}" height="{card_h}" rx="12" fill="{CARD}"/>',
            f'<rect x="{x}" y="{card_y}" width="{card_w}" height="6" fill="{c["accent"]}"/>',
            '</g>',
            f'<rect x="{x}" y="{card_y}" width="{card_w}" height="{card_h}" rx="12" fill="none" stroke="{BORDER}" stroke-width="1.2"/>',
            f'<text x="{x + 18}" y="{card_y + 34}" font-family="{MONO}" font-size="16" font-weight="700" fill="{c["accent"]}">{c["num"]}</text>',
            f'<text x="{x + card_w - 18}" y="{card_y + 34}" font-family="{MONO}" font-size="15" fill="{MUTED}" text-anchor="end">{esc(c["lang"])}</text>',
            f'<text x="{x + 18}" y="{card_y + 68}" font-family="{SANS}" font-size="22" font-weight="800" fill="{INK}">{esc(c["name"])}</text>',
            f'<text x="{x + 18}" y="{card_y + 104}" font-family="{SANS}" font-size="18" fill="{INK_SOFT}">{esc(c["desc1"])}</text>',
            f'<text x="{x + 18}" y="{card_y + 130}" font-family="{SANS}" font-size="18" fill="{INK_SOFT}">{esc(c["desc2"])}</text>',
            '</g>',
        ])
        t0 = 0.15 + idx * 0.28
        layers.append({
            "id": c["id"],
            "enter": {"start": round(t0, 2), "end": round(t0 + 0.45, 2), "from": [0, 12]},
            "exit": {"start": 4.45, "end": 4.90, "to": [0, 0]},
        })

    # Bottom signal spine with crisp vector arrows connecting everything to Breach Brief
    def spine_arrow(x1: int, x2: int, y: int) -> str:
        return (
            f'<line x1="{x1}" y1="{y}" x2="{x2 - 6}" y2="{y}" stroke="{MUTED}" stroke-width="1.8" stroke-linecap="round"/>'
            f'<polygon points="{x2 - 8},{y - 4} {x2},{y} {x2 - 8},{y + 4}" fill="{MUTED}"/>'
        )

    parts.extend([
        f'<rect x="40" y="250" width="1120" height="40" rx="10" fill="{PAPER_ALT}" stroke="{BORDER}" stroke-width="1"/>',
        '<g id="signal-spine">',
        f'<circle cx="64" cy="270" r="5" fill="{VERMILION}"/>',
        f'<text x="80" y="276" font-family="{MONO}" font-size="16" font-weight="700" fill="{INK}">FIND VULNS</text>',
        spine_arrow(204, 240, 270),
        f'<circle cx="264" cy="270" r="5" fill="{COBALT}"/>',
        f'<text x="280" y="276" font-family="{MONO}" font-size="16" font-weight="700" fill="{INK}">SHIP SCANNERS</text>',
        spine_arrow(438, 474, 270),
        f'<circle cx="498" cy="270" r="5" fill="{EMERALD}"/>',
        f'<text x="514" y="276" font-family="{MONO}" font-size="16" font-weight="700" fill="{INK}">INSTRUMENT SIEM</text>',
        spine_arrow(700, 742, 270),
        f'<rect x="762" y="256" width="386" height="28" rx="6" fill="{CARBON}"/>',
        f'<text x="955" y="275" font-family="{MONO}" font-size="16" font-weight="700" fill="{INK_LIGHT}" text-anchor="middle">BREACH BRIEF · DAILY CVE BRIEFING</text>',
        '</g>',
    ])
    reveals.append({
        "id": "signal-spine",
        "axis": "x",
        "start": 1.25,
        "end": 2.05,
        "exit": {"start": 4.45, "end": 4.90},
    })

    parts.append("</svg>")
    motion_spec = {
        "width": 1200,
        "fps": 24,
        "duration": 5.0,
        "colors": 256,
        "dither": "none",
        "clip_to_base_alpha": True,
        "max_size_mb": 2.0,
        "reveals": reveals,
        "layers": layers,
    }
    return "\n".join(parts) + "\n", motion_spec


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


def build_heatmap(data: dict) -> tuple[str, dict]:
    w, h = 1200, 360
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
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="hm-title hm-desc">',
        '<title id="hm-title">Mohammad Favas S — 12-Month GitHub Activity</title>',
        f'<desc id="hm-desc">Contribution graph from {rng["start"]} to {rng["end"]}: {data["total_contributions"]} contributions across {data["active_days"]} active days.</desc>',
        '<defs>',
        f'<clipPath id="hm-clip"><rect width="{w}" height="{h}" rx="18"/></clipPath>',
        '</defs>',
        '<g clip-path="url(#hm-clip)">',
        f'<rect width="{w}" height="{h}" rx="18" fill="{PAPER}"/>',
        f'<rect x="0" y="0" width="{w}" height="{top_h}" fill="{PAPER_ALT}"/>',
        f'<line x1="0" y1="{top_h}" x2="{w}" y2="{top_h}" stroke="{BORDER}" stroke-width="1.5"/>',
        '</g>',
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="17" fill="none" stroke="{BORDER}" stroke-width="1.5"/>',
        f'<circle cx="32" cy="{top_h / 2}" r="5" fill="{EMERALD}"/>',
        f'<text x="48" y="29" font-family="{MONO}" font-size="16" font-weight="700" letter-spacing="1" fill="{MUTED}">CONTRIBUTION TELEMETRY · 12 MONTHS</text>',
        f'<text x="{w - 36}" y="29" font-family="{MONO}" font-size="16" fill="{MUTED}" text-anchor="end">{rng["start"]} to {rng["end"]}</text>',
    ]

    for ci, label in month_labels:
        mx = grid_left + ci * step
        parts.append(f'<text x="{mx}" y="{grid_top - 12}" font-family="{MONO}" font-size="18" fill="{MUTED}">{label}</text>')

    for wi, wname in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        wy = grid_top + wi * step + cell * 0.8
        parts.append(f'<text x="{grid_left - 14}" y="{wy:.1f}" font-family="{MONO}" font-size="18" fill="{MUTED}" text-anchor="end">{wname}</text>')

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
                    f'<rect x="{gx}" y="{gy}" width="{cell}" height="{cell}" rx="3" fill="{HEATMAP_PALETTE[lvl]}">'
                    f'<title>{date_s}: {count} contribution{plural}</title></rect>'
                )
        parts.append('</g>')
        t0 = 0.15 + band_idx * 0.13
        layers.append({
            "id": band_id,
            "enter": {"start": round(t0, 2), "end": round(t0 + 0.35, 2), "from": [0, -8]},
            "exit": {"start": 4.65, "end": 5.05, "to": [0, 0]},
        })

    # Legend
    leg_y = grid_top + 7 * step + 10
    grid_right = grid_left + grid_w
    lx_start = grid_right - len(HEATMAP_PALETTE) * 20 - 54
    parts.append(f'<text x="{lx_start - 10}" y="{leg_y + 14}" font-family="{MONO}" font-size="18" fill="{MUTED}" text-anchor="end">Less</text>')
    lx = lx_start
    for color in HEATMAP_PALETTE:
        parts.append(f'<rect x="{lx}" y="{leg_y}" width="16" height="16" rx="3" fill="{color}"/>')
        lx += 20
    parts.append(f'<text x="{lx + 4}" y="{leg_y + 14}" font-family="{MONO}" font-size="18" fill="{MUTED}">More</text>')

    sep_y = leg_y + 28
    parts.append(f'<line x1="36" y1="{sep_y}" x2="{w - 36}" y2="{sep_y}" stroke="{BORDER}" stroke-width="1"/>')

    cs = data["current_streak"]["length"]
    ls = data["longest_streak"]["length"]
    total = data["total_contributions"]
    active = data["active_days"]
    best = data["best_day"]
    cs_unit = "day" if cs == 1 else "days"
    ls_unit = "day" if ls == 1 else "days"

    ly = sep_y + 42
    parts.extend([
        '<g id="heatmap-stats">',
        f'<text x="40" y="{ly}" font-family="{SANS}" font-size="20" fill="{INK}">'
        f'<tspan font-family="{MONO}" font-weight="800" fill="{EMERALD}">{total:,}</tspan> contributions  ·  '
        f'<tspan font-family="{MONO}" font-weight="700" fill="{INK}">{active}</tspan> active days</text>',
        f'<text x="{w // 2 + 20}" y="{ly}" font-family="{SANS}" font-size="20" fill="{INK_SOFT}" text-anchor="middle">'
        f'Streak <tspan font-family="{MONO}" font-weight="700" fill="{COBALT}">{cs}</tspan> {cs_unit}  ·  '
        f'Longest <tspan font-family="{MONO}" font-weight="700" fill="{COBALT}">{ls}</tspan> {ls_unit}</text>',
        f'<text x="{w - 40}" y="{ly}" font-family="{SANS}" font-size="20" fill="{INK_SOFT}" text-anchor="end">'
        f'Best day <tspan font-family="{MONO}" font-weight="800" fill="{VERMILION}">{best["count"]}</tspan> on {best["date"]}</text>',
        '</g>',
    ])

    layers.append({
        "id": "heatmap-stats",
        "enter": {"start": 1.60, "end": 2.10, "from": [0, 8]},
        "exit": {"start": 4.65, "end": 5.05, "to": [0, 0]},
    })

    parts.append("</svg>")
    motion_spec = {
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
    return "\n".join(parts) + "\n", motion_spec


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    SOURCE_DIR.mkdir(parents=True, exist_ok=True)

    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))

    targets = [
        ("hero", *build_hero()),
        ("workflow", *build_workflow()),
        ("activity-heatmap", *build_heatmap(data)),
    ]

    for name, svg_text, spec in targets:
        svg_path = ASSETS_DIR / f"{name}.svg"
        spec_path = SOURCE_DIR / f"{name}-motion.json"
        svg_path.write_text(svg_text, encoding="utf-8")
        spec_path.write_text(json.dumps(spec, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote {svg_path} ({svg_path.stat().st_size} bytes) and {spec_path}")


if __name__ == "__main__":
    main()
