"""Render animated editorial SVG cards for Chaitan9130-ux's GitHub profile README.

Set STATIC=1 to render every card at its final frame (for screenshots/checks).
"""

from __future__ import annotations

import html
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "contributions.json"
CARDS_DIR = ROOT / "cards"

STATIC = os.environ.get("STATIC", "0") == "1"

# Editorial palette: warm paper, deep ink, cobalt blue, terracotta, amber
PAPER = "#FAF8F5"
CARD_BG = "#FFFFFF"
INK = "#18181B"
MUTED = "#52525B"
BORDER = "#E4E4E7"
BLUE = "#2563EB"
BLUE_LIGHT = "#DBEAFE"
RED = "#DC2626"
AMBER = "#D97706"
GREEN = "#16A34A"

GRAPH_COLORS = {
    0: "#EEF2FF",
    1: "#BFDBFE",
    2: "#60A5FA",
    3: "#2563EB",
    4: "#1E3A8A",
}

FONT_SANS = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
FONT_SERIF = "Georgia, 'Times New Roman', serif"
FONT_MONO = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, monospace"


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def base_style(extra: str = "") -> str:
    motion = (
        """
        *, *::before, *::after {
          animation: none !important;
          transition: none !important;
        }
        .fade-in, .rise, .bar-grow, .sq-pop, .tile-in, .row-in {
          opacity: 1 !important;
          transform: none !important;
        }
        """
        if STATIC
        else """
        @media (prefers-reduced-motion: reduce) {
          *, *::before, *::after {
            animation: none !important;
            transition: none !important;
          }
          .fade-in, .rise, .bar-grow, .sq-pop, .tile-in, .row-in {
            opacity: 1 !important;
            transform: none !important;
          }
        }
        """
    )
    return f"""<style>
      .sans {{ font-family: {FONT_SANS}; }}
      .serif {{ font-family: {FONT_SERIF}; }}
      .mono {{ font-family: {FONT_MONO}; }}
      @keyframes riseIn {{
        from {{ opacity: 0; transform: translateY(12px); }}
        to {{ opacity: 1; transform: translateY(0); }}
      }}
      @keyframes fadeIn {{
        from {{ opacity: 0; }}
        to {{ opacity: 1; }}
      }}
      @keyframes barGrow {{
        from {{ transform: scaleY(0); }}
        to {{ transform: scaleY(1); }}
      }}
      @keyframes sqPop {{
        from {{ opacity: 0; transform: scale(0.4); }}
        to {{ opacity: 1; transform: scale(1); }}
      }}
      @keyframes tileSwing {{
        0% {{ opacity: 0; transform: translateY(18px) rotate(-1.5deg); }}
        70% {{ opacity: 1; transform: translateY(-2px) rotate(0.3deg); }}
        100% {{ opacity: 1; transform: translateY(0) rotate(0deg); }}
      }}
      @keyframes pulseDot {{
        0%, 100% {{ opacity: 1; transform: scale(1); }}
        50% {{ opacity: 0.45; transform: scale(1.35); }}
      }}
      @keyframes nudgeArrow {{
        0%, 100% {{ transform: translateX(0); }}
        50% {{ transform: translateX(4px); }}
      }}
      @keyframes ringOut {{
        0% {{ r: 5; opacity: 0.7; }}
        100% {{ r: 18; opacity: 0; }}
      }}
      .rise {{ opacity: 0; animation: riseIn 0.55s cubic-bezier(0.22, 1, 0.36, 1) forwards; }}
      .fade-in {{ opacity: 0; animation: fadeIn 0.45s ease forwards; }}
      .bar-grow {{
        transform-box: fill-box;
        transform-origin: bottom;
        transform: scaleY(0);
        animation: barGrow 0.6s cubic-bezier(0.22, 1, 0.36, 1) forwards;
      }}
      .sq-pop {{
        transform-box: fill-box;
        transform-origin: center;
        opacity: 0;
        animation: sqPop 0.3s ease forwards;
      }}
      .tile-in {{
        transform-box: fill-box;
        transform-origin: center bottom;
        opacity: 0;
        animation: tileSwing 0.65s cubic-bezier(0.22, 1, 0.36, 1) forwards;
      }}
      .row-in {{ opacity: 0; animation: fadeIn 0.25s ease forwards; }}
      {motion}
      {extra}
    </style>"""


def render_hero(data: dict) -> str:
    w, h = 900, 230
    shine_anim = (
        ""
        if STATIC
        else '<animate attributeName="x1" values="-100%;200%" dur="4.5s" repeatCount="indefinite" />'
        '<animate attributeName="x2" values="0%;300%" dur="4.5s" repeatCount="indefinite" />'
    )
    dot_anim = (
        ""
        if STATIC
        else 'style="transform-box: fill-box; transform-origin: center; animation: pulseDot 2s ease-in-out infinite;"'
    )

    # Minimal geometric terminal portrait on the right (14 rows printing in)
    code_lines = [
        ("01", "dev = {", BLUE),
        ("02", '  "name": "Chaitanya",', INK),
        ("03", '  "role": "Python & AI/ML",', INK),
        ("04", '  "degree": "MCA \'26",', MUTED),
        ("05", '  "stack": ["Streamlit", "LLM"],', BLUE),
        ("06", '  "ops_bg": "3+ yrs MIS",', MUTED),
        ("07", '  "city": "Nagpur, IN",', INK),
        ("08", "}", BLUE),
    ]
    rows_svg = []
    for i, (num, line, color) in enumerate(code_lines):
        y = 70 + i * 18
        delay = 0.15 + i * 0.06
        rows_svg.append(
            f'<g class="row-in" style="animation-delay:{delay:.2f}s">'
            f'<text x="615" y="{y}" class="mono" font-size="11" fill="#A1A1AA">{num}</text>'
            f'<text x="640" y="{y}" class="mono" font-size="11.5" fill="{color}">{esc(line)}</text>'
            f"</g>"
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="nameShine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{BLUE}" />
      <stop offset="45%" stop-color="{BLUE}" />
      <stop offset="50%" stop-color="#93C5FD" />
      <stop offset="55%" stop-color="{BLUE}" />
      <stop offset="100%" stop-color="{BLUE}" />
      {shine_anim}
    </linearGradient>
  </defs>
  {base_style()}
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="{PAPER}" stroke="{BORDER}" stroke-width="1.5" />

  <!-- Top eyebrow + status pill -->
  <g class="rise" style="animation-delay:0.05s">
    <text x="36" y="42" class="mono" font-size="11.5" font-weight="600" letter-spacing="1.4" fill="{MUTED}">GITHUB.COM/CHAITAN9130-UX</text>
    <rect x="260" y="27" width="218" height="22" rx="11" fill="#DCFCE7" stroke="#86EFAC" />
    <circle cx="276" cy="38" r="4" fill="{GREEN}" {dot_anim} />
    <text x="287" y="42" class="sans" font-size="11" font-weight="600" fill="#166534">Open to Python / AI-ML Internships</text>
  </g>

  <!-- Name rising line by line -->
  <g class="rise" style="animation-delay:0.15s">
    <text x="36" y="96" class="serif" font-size="42" font-weight="700" fill="{INK}">Chaitanya</text>
  </g>
  <g class="rise" style="animation-delay:0.25s">
    <text x="232" y="96" class="serif" font-size="42" font-weight="700" fill="url(#nameShine)">Harinkhede</text>
  </g>

  <!-- One-liner & bio -->
  <g class="rise" style="animation-delay:0.35s">
    <text x="36" y="132" class="sans" font-size="15.5" font-weight="600" fill="{INK}">Python &amp; AI/ML Developer (MCA '26) · Offline LLMs, OCR &amp; Streamlit</text>
    <text x="36" y="156" class="sans" font-size="13.5" fill="{MUTED}">3+ years in MIS &amp; data reporting. Building grounded AI tools that cite sources instead of guessing.</text>
  </g>

  <!-- Tech pills -->
  <g class="rise" style="animation-delay:0.45s">
    <rect x="36" y="178" width="66" height="24" rx="6" fill="{CARD_BG}" stroke="{BORDER}" />
    <text x="69" y="194" text-anchor="middle" class="mono" font-size="11" fill="{INK}">Python</text>

    <rect x="110" y="178" width="84" height="24" rx="6" fill="{CARD_BG}" stroke="{BORDER}" />
    <text x="152" y="194" text-anchor="middle" class="mono" font-size="11" fill="{INK}">Streamlit</text>

    <rect x="202" y="178" width="96" height="24" rx="6" fill="{CARD_BG}" stroke="{BORDER}" />
    <text x="250" y="194" text-anchor="middle" class="mono" font-size="11" fill="{INK}">Local LLMs</text>

    <rect x="306" y="178" width="92" height="24" rx="6" fill="{CARD_BG}" stroke="{BORDER}" />
    <text x="352" y="194" text-anchor="middle" class="mono" font-size="11" fill="{INK}">OCR &amp; NLP</text>

    <rect x="406" y="178" width="110" height="24" rx="6" fill="{BLUE_LIGHT}" stroke="#93C5FD" />
    <text x="461" y="194" text-anchor="middle" class="mono" font-size="11" font-weight="600" fill="{BLUE}">Nagpur, India</text>
  </g>

  <!-- Right mini-card (code portrait) -->
  <rect x="596" y="24" width="276" height="182" rx="12" fill="{CARD_BG}" stroke="{BORDER}" />
  <circle cx="614" cy="40" r="4.5" fill="#FCA5A5" />
  <circle cx="628" cy="40" r="4.5" fill="#FCD34D" />
  <circle cx="642" cy="40" r="4.5" fill="#86EFAC" />
  <text x="662" y="44" class="mono" font-size="10.5" fill="#A1A1AA">profile.py</text>
  {''.join(rows_svg)}
</svg>"""


def render_graph(data: dict) -> str:
    w, h = 900, 178
    days = data.get("days", [])[-371:]
    # Group into columns of 7 (weeks)
    weeks = [days[i : i + 7] for i in range(0, len(days), 7)]
    cell = 12
    gap = 3.5
    start_x = 36
    start_y = 56

    squares = []
    for wi, week in enumerate(weeks[-53:]):
        delay = 0.45 + wi * 0.014
        x = start_x + wi * (cell + gap)
        for di, day in enumerate(week):
            y = start_y + di * (cell + gap)
            color = GRAPH_COLORS.get(day.get("level", 0), GRAPH_COLORS[0])
            squares.append(
                f'<rect class="sq-pop" style="animation-delay:{delay:.3f}s" '
                f'x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="2.5" fill="{color}" />'
            )

    total = data.get("total_contributions", 0)
    active = data.get("active_days", 0)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  {base_style()}
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="{PAPER}" stroke="{BORDER}" stroke-width="1.5" />
  <g class="fade-in" style="animation-delay:0.4s">
    <text x="36" y="34" class="mono" font-size="11.5" font-weight="600" letter-spacing="1.2" fill="{MUTED}">CONTRIBUTION GRAPH</text>
    <text x="864" y="34" text-anchor="end" class="sans" font-size="12.5" font-weight="600" fill="{INK}">{total} contributions · {active} active days</text>
  </g>
  {''.join(squares)}
</svg>"""


def render_monthly(data: dict) -> str:
    w, h = 900, 200
    monthly = data.get("monthly", [])[-12:]
    max_c = max((m["count"] for m in monthly), default=1) or 1
    best_idx = max(range(len(monthly)), key=lambda i: monthly[i]["count"]) if monthly else 0

    bar_w = 34
    gap = 18
    base_y = 148
    max_bar_h = 84
    start_x = 38

    bars = []
    for i, m in enumerate(monthly):
        cnt = m["count"]
        bh = max(4, round((cnt / max_c) * max_bar_h)) if cnt > 0 else 4
        x = start_x + i * (bar_w + gap)
        y = base_y - bh
        is_best = i == best_idx and cnt > 0
        fill = BLUE if is_best else "#D4D4D8"
        delay = 0.8 + i * 0.04
        bars.append(
            f'<rect class="bar-grow" style="animation-delay:{delay:.2f}s" '
            f'x="{x}" y="{y}" width="{bar_w}" height="{bh}" rx="5" fill="{fill}" />'
        )
        bars.append(
            f'<text x="{x + bar_w/2}" y="168" text-anchor="middle" class="mono" font-size="10.5" fill="{MUTED}">{esc(m["label"])}</text>'
        )
        if is_best:
            bars.append(
                f'<text class="fade-in" style="animation-delay:{delay+0.35:.2f}s" '
                f'x="{x + bar_w/2}" y="{y - 8}" text-anchor="middle" class="mono" font-size="11.5" font-weight="700" fill="{BLUE}">{cnt}</text>'
            )

    busiest = data.get("busiest_day", {"date": "—", "count": 0})
    streak = data.get("longest_streak", 0)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  {base_style()}
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="{PAPER}" stroke="{BORDER}" stroke-width="1.5" />
  <g class="fade-in" style="animation-delay:0.75s">
    <text x="36" y="34" class="mono" font-size="11.5" font-weight="600" letter-spacing="1.2" fill="{MUTED}">MONTHLY CADENCE (12 MONTHS)</text>
  </g>
  <line x1="36" y1="{base_y}" x2="650" y2="{base_y}" stroke="{BORDER}" stroke-width="1" />
  {''.join(bars)}

  <!-- Right stats summary -->
  <rect x="676" y="28" width="192" height="144" rx="12" fill="{CARD_BG}" stroke="{BORDER}" />
  <g class="fade-in" style="animation-delay:1.1s">
    <text x="694" y="54" class="mono" font-size="10.5" fill="{MUTED}">LONGEST STREAK</text>
    <text x="694" y="80" class="serif" font-size="24" font-weight="700" fill="{INK}">{streak} days</text>
    <line x1="694" y1="96" x2="850" y2="96" stroke="{BORDER}" />
    <text x="694" y="118" class="mono" font-size="10.5" fill="{MUTED}">BUSIEST DAY</text>
    <text x="694" y="142" class="sans" font-size="15" font-weight="700" fill="{BLUE}">{busiest['count']} commits</text>
    <text x="694" y="158" class="mono" font-size="10.5" fill="{MUTED}">{esc(busiest['date'] or '—')}</text>
  </g>
</svg>"""


def render_tile(
    filename: str,
    tag: str,
    accent: str,
    bg_tint: str,
    title: str,
    subtitle: str,
    metric_final: str,
    delay: float,
    count_to: int | None = None,
) -> str:
    w, h = 290, 152
    ring_anim = (
        ""
        if STATIC
        else f'style="animation: ringOut 2.4s ease-out {delay+0.6:.1f}s infinite;"'
    )
    arrow_anim = (
        ""
        if STATIC
        else f'style="animation: nudgeArrow 1.8s ease-in-out {delay+0.8:.1f}s infinite;"'
    )
    shine_anim = (
        ""
        if STATIC
        else f'<animate attributeName="x1" values="-120%;220%" dur="4.2s" begin="{delay+0.7:.1f}s" repeatCount="indefinite" />'
        f'<animate attributeName="x2" values="-20%;320%" dur="4.2s" begin="{delay+0.7:.1f}s" repeatCount="indefinite" />'
    )

    # Optional SMIL count-up for numeric tiles
    if count_to is not None and not STATIC and count_to > 0:
        frames = []
        steps = min(18, max(2, count_to))
        for s in range(steps + 1):
            val = round((s / steps) * count_to)
            t_begin = delay + 0.2 + s * 0.045
            dur_attr = 'dur="0.045s"' if s < steps else 'fill="freeze"'
            frames.append(
                f'<text x="22" y="128" class="serif" font-size="24" font-weight="700" fill="{accent}" visibility="hidden">'
                f'{val}<set attributeName="visibility" to="visible" begin="{t_begin:.2f}s" {dur_attr} />'
                f"</text>"
            )
        metric_svg = "\n  ".join(frames)
    else:
        metric_svg = f'<text x="22" y="128" class="serif" font-size="24" font-weight="700" fill="{accent}">{esc(metric_final)}</text>'

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="tileShine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{bg_tint}" stop-opacity="0" />
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.45" />
      <stop offset="100%" stop-color="{bg_tint}" stop-opacity="0" />
      {shine_anim}
    </linearGradient>
  </defs>
  {base_style()}
  <g class="tile-in" style="animation-delay:{delay:.2f}s">
    <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="{bg_tint}" stroke="{accent}" stroke-opacity="0.35" stroke-width="1.5" />
    <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="url(#tileShine)" />

    <text x="22" y="34" class="mono" font-size="11" font-weight="700" letter-spacing="1.4" fill="{accent}">{esc(tag)}</text>
    <circle cx="262" cy="28" r="5" fill="{accent}" />
    <circle cx="262" cy="28" r="5" stroke="{accent}" stroke-width="1.5" fill="none" {ring_anim} />

    <text x="22" y="64" class="sans" font-size="16" font-weight="700" fill="{INK}">{esc(title)}</text>
    <text x="22" y="84" class="sans" font-size="12.5" fill="{MUTED}">{esc(subtitle)}</text>

    {metric_svg}
    <text x="264" y="128" text-anchor="end" class="sans" font-size="18" font-weight="700" fill="{accent}" {arrow_anim}>→</text>
  </g>
</svg>"""


def render_repo_card(
    name: str, desc: str, lang: str, badge: str, delay: float
) -> str:
    w, h = 442, 134
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  {base_style()}
  <g class="rise" style="animation-delay:{delay:.2f}s">
    <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="{PAPER}" stroke="{BORDER}" stroke-width="1.5" />
    <rect x="20" y="20" width="94" height="22" rx="11" fill="{BLUE_LIGHT}" />
    <text x="67" y="35" text-anchor="middle" class="mono" font-size="10.5" font-weight="600" fill="{BLUE}">{esc(badge)}</text>
    <text x="422" y="35" text-anchor="end" class="mono" font-size="11" fill="{MUTED}">{esc(lang)}</text>

    <text x="20" y="68" class="sans" font-size="16" font-weight="700" fill="{INK}">{esc(name)}</text>
    <text x="20" y="92" class="sans" font-size="12.5" fill="{MUTED}">{esc(desc[:64])}</text>
    <text x="20" y="112" class="mono" font-size="11" fill="{BLUE}">View repository →</text>
  </g>
</svg>"""


def main() -> None:
    CARDS_DIR.mkdir(parents=True, exist_ok=True)
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    repo_count = max(2, len(data.get("repos", [])))

    (CARDS_DIR / "hero.svg").write_text(render_hero(data), encoding="utf-8")
    (CARDS_DIR / "graph.svg").write_text(render_graph(data), encoding="utf-8")
    (CARDS_DIR / "monthly.svg").write_text(render_monthly(data), encoding="utf-8")

    (CARDS_DIR / "tile-build.svg").write_text(
        render_tile(
            "tile-build.svg",
            "BUILD",
            BLUE,
            "#EFF6FF",
            "GitHub Repositories",
            "Offline LLMs, TF-IDF & Streamlit",
            f"{repo_count} Public Repos",
            1.25,
            count_to=repo_count,
        ),
        encoding="utf-8",
    )
    (CARDS_DIR / "tile-demo.svg").write_text(
        render_tile(
            "tile-demo.svg",
            "LIVE APP",
            RED,
            "#FEF2F2",
            "L1/L2 Support Assistant",
            "TF-IDF runbooks + Gemini REST",
            "Try Streamlit",
            1.40,
        ),
        encoding="utf-8",
    )
    (CARDS_DIR / "tile-connect.svg").write_text(
        render_tile(
            "tile-connect.svg",
            "CONNECT",
            AMBER,
            "#FFFBEB",
            "LinkedIn & Experience",
            "3+ yrs MIS + MCA '26 · Nagpur",
            "Let's Talk",
            1.55,
        ),
        encoding="utf-8",
    )

    (CARDS_DIR / "repo-1.svg").write_text(
        render_repo_card(
            "ai-troubleshooting-assistant",
            "L1/L2 support prototype with TF-IDF retrieval & Streamlit.",
            "Python",
            "FEATURED",
            1.70,
        ),
        encoding="utf-8",
    )
    (CARDS_DIR / "repo-2.svg").write_text(
        render_repo_card(
            "ai-troubleshooting-assistant-Chat-bot",
            "Gemini-powered AI troubleshooting chatbot for L1/L2 support.",
            "Python · Gemini",
            "FEATURED",
            1.80,
        ),
        encoding="utf-8",
    )

    print(f"Rendered 8 SVG cards in {CARDS_DIR} (STATIC={int(STATIC)})")


if __name__ == "__main__":
    main()
