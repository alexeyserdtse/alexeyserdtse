"""Build every README image in GitHub dark/light themes and desktop/mobile layouts.

Usage:  python3 tools/build_assets.py
Writes assets/<name>-<theme>.svg (desktop, 830 px wide = GitHub's README column)
and    assets/<name>-<theme>-mobile.svg (480 px wide, stacked layout).

Icon paths come from tools/icons.json (simple-icons v13, CC0) so the SVGs make no
external requests. Edit content here, then re-run; don't hand-edit the outputs.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS = json.loads((ROOT / "tools" / "icons.json").read_text())

MONO = "'JetBrains Mono', SFMono-Regular, ui-monospace, Menlo, Consolas, monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"

# GitHub Primer surfaces + the CV site's accents (darkened for the light theme).
THEMES = {
    "dark": dict(
        bg="#0D1117", panel="#161B22", border="#30363D", divider="#21262D", conn="#484F58",
        text="#E6EDF3", body="#C9D1D9", muted="#8B949E", faint="#6E7681",
        green="#ADDB67", yellow="#F0C24B", teal="#7FDBCA", blue="#82AAFF",
        purple="#C792EA", orange="#F78C6C", bronze="#C8935A", ink_on_yellow="#0D1117",
        tint_teal="#0F2A2A", tint_purple="#1E1830", tint_yellow="#2A2410", tint_bronze="#2A1F14",
        icon_override={"aws": "FF9900", "python": "FFD43B", "postgres": "A9C4FF",
                       "airflow": "7CC8FF", "jira": "5C9DFF"},
    ),
    "light": dict(
        bg="#FFFFFF", panel="#F6F8FA", border="#D0D7DE", divider="#EAEEF2", conn="#AFB8C1",
        text="#1F2328", body="#31373D", muted="#59636E", faint="#818B98",
        green="#1A7F37", yellow="#9A6700", teal="#0E7C6B", blue="#0969DA",
        purple="#8250DF", orange="#BC4C00", bronze="#9A6230", ink_on_yellow="#FFFFFF",
        tint_teal="#E6F6F3", tint_purple="#F3EEFC", tint_yellow="#FFF8E1", tint_bronze="#F8EFE6",
        icon_override={"python": "3776AB"},
    ),
}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def frame(w, h, t, body, label, animated=False):
    motion = "    @media (prefers-reduced-motion: reduce) { .flow { display: none; } }\n" if animated else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">
  <style>
{motion}    .mono {{ font-family: {MONO}; }}
    .sans {{ font-family: {SANS}; }}
  </style>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{t['bg']}" stroke="{t['border']}"/>
{body}
</svg>
'''


def text(x, y, s, t, size=14, color="text", cls="sans", weight=None, anchor=None, extra=""):
    attrs = f'x="{x}" y="{y}" class="{cls}" font-size="{size}" fill="{t[color] if color in t else color}"'
    if weight:
        attrs += f' font-weight="{weight}"'
    if anchor:
        attrs += f' text-anchor="{anchor}"'
    return f"  <text {attrs}{extra}>{s}</text>"


def chip(x, y, w, label, t, tone="teal", h=24, size=12):
    tint = t.get(f"tint_{tone}", t["panel"])
    return (f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{tint}" stroke="{t[tone]}" stroke-opacity="0.55"/>\n'
            f'  <text x="{x + w / 2}" y="{y + h / 2 + size * 0.36:.1f}" class="mono" font-size="{size}" fill="{t[tone]}" text-anchor="middle">{label}</text>')


def prompt(x, y, cmd, t, size=13):
    return text(x, y, f'$ <tspan fill="{t["muted"]}">{esc(cmd)}</tspan>', t, size, "green", "mono")


class Flow:
    """Connector paths plus animated dots that travel along them."""

    def __init__(self, t):
        self.t, self.paths = t, []

    def add(self, d, color, begin=0.0, dur=3.2, dashed=False):
        self.paths.append((f"p{len(self.paths)}", d, color, begin, dur, dashed))

    def lines(self):
        out = []
        for pid, d, color, _, _, dashed in self.paths:
            if dashed:
                out.append(f'  <path id="{pid}" d="{d}" fill="none" stroke="{color}" stroke-opacity="0.6" stroke-width="1.4" stroke-dasharray="3 4"/>')
            else:
                out.append(f'  <path id="{pid}" d="{d}" fill="none" stroke="{self.t["conn"]}" stroke-width="1.6" stroke-linecap="round"/>')
        return "\n".join(out)

    def dots(self):
        out = ['  <g class="flow">']
        for pid, _, color, begin, dur, _ in self.paths:
            out.append(f'''    <circle r="3" fill="{color}" opacity="0">
      <animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite"><mpath xlink:href="#{pid}"/></animateMotion>
      <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.15;0.8;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
    </circle>''')
        out.append("  </g>")
        return "\n".join(out)


# --------------------------------------------------------------------------- hero
def pipeline(x0, y0, width, t):
    """build (gated) panel above a run flow: sources → bronze → silver → gold → consumers."""
    p, f = [], Flow(t)
    # build panel
    p.append(f'  <rect x="{x0}" y="{y0}" width="{width}" height="70" rx="8" fill="{t["panel"]}" stroke="{t["border"]}"/>')
    p.append(f'  <circle cx="{x0 + 14}" cy="{y0 + 17}" r="4.5" fill="{t["purple"]}"/>')
    p.append(text(x0 + 26, y0 + 22, f'build <tspan fill="{t["muted"]}" font-weight="400">· claude code</tspan>', t, 13, "text", "mono", 700))
    p.append(text(x0 + width - 12, y0 + 22, "✓ gated", t, 12, "green", "mono", anchor="end"))
    stages = ["ticket", "design", "tests", "develop", "deliver"]
    gap = 8
    sw = (width - 24 - gap * 4) / 5
    for i, s in enumerate(stages):
        p.append(chip(round(x0 + 12 + i * (sw + gap), 1), y0 + 34, round(sw, 1), s, t, "purple", 24, 11.5))
    # run section
    ry = y0 + 100
    p.append(f'  <circle cx="{x0 + 5}" cy="{ry - 5}" r="4.5" fill="{t["orange"]}"/>')
    p.append(text(x0 + 17, ry, f'run <tspan fill="{t["muted"]}" font-weight="400">· airflow on mwaa</tspan>', t, 13, "text", "mono", 700))
    f.add(f"M{x0 + width - 40} {y0 + 70} V {ry - 18}", t["purple"], 0, 2.4, dashed=True)
    # nodes
    src_w = 84
    srcs = ["api", "postgres", "s3"]
    sy = [ry + 16, ry + 46, ry + 76]
    for s, yy in zip(srcs, sy):
        p.append(chip(x0, yy, src_w, s, t, "teal", 24, 12))
    rest = width - src_w
    node_w = (rest - 3 * 22) / 3
    bx = x0 + src_w + 22
    mid = ry + 58
    labels = [("bronze", "bronze"), ("silver", "muted"), ("gold", "yellow")]
    xs = []
    for i, (lab, tone) in enumerate(labels):
        nx = bx + i * (node_w + 22)
        xs.append(nx)
        fill = {"bronze": t["tint_bronze"], "muted": t["panel"], "yellow": t["tint_yellow"]}[tone]
        p.append(f'  <rect x="{nx:.1f}" y="{mid - 15}" width="{node_w:.1f}" height="30" rx="7" fill="{fill}" stroke="{t[tone]}" stroke-opacity="0.8"/>')
        p.append(text(round(nx + node_w / 2, 1), mid + 5, lab, t, 13, tone, "mono", 700, "middle"))
    for i, yy in enumerate(sy):
        f.add(f"M{x0 + src_w} {yy + 12} C {bx - 10} {yy + 12}, {bx - 12} {mid}, {bx:.1f} {mid}", t["teal"], i * 0.9)
    f.add(f"M{xs[0] + node_w:.1f} {mid} H {xs[1]:.1f}", t["body"], 1.2)
    f.add(f"M{xs[1] + node_w:.1f} {mid} H {xs[2]:.1f}", t["yellow"], 2.0)
    # consumers under gold
    p.append(text(x0 + width, mid + 40, "→ bi · ml · ai apps", t, 11.5, "muted", "mono", anchor="end"))
    p.append(text(round((xs[1] + node_w + xs[2]) / 2, 1), mid - 22, "dq ✓", t, 11, "green", "mono", anchor="middle"))
    return f.lines() + "\n" + "\n".join(p) + "\n" + f.dots(), ry + 100


def hero(t, mobile):
    if not mobile:
        w, h = 830, 320
        b = [f'  <path d="M0.5 38 V12.5 A12 12 0 0 1 12.5 0.5 H{w - 12.5} A12 12 0 0 1 {w - 0.5} 12.5 V38 Z" fill="{t["panel"]}"/>',
             f'  <line x1="1" y1="38" x2="{w - 1}" y2="38" stroke="{t["border"]}"/>',
             text(20, 24, f'alexey<tspan fill="{t["faint"]}">@</tspan><tspan fill="{t["teal"]}">lakehouse</tspan><tspan fill="{t["faint"]}">:~$</tspan>', t, 13, "text", "mono"),
             text(w - 20, 24, "Israel · UTC+2", t, 12, "muted", "mono", anchor="end"),
             prompt(24, 84, "whoami", t, 14),
             text(22, 136, "Alexey Serdtse", t, 48, "text", "sans", 800, extra=' letter-spacing="-1"'),
             prompt(24, 180, "cat headline.txt", t, 14),
             text(24, 210, f'Data Engineer <tspan fill="{t["faint"]}" font-weight="400">|</tspan> AI-Assisted Development', t, 19, "text", "sans", 700),
             text(24, 238, "Databricks · PySpark · AWS · Airflow · Snowflake", t, 16, "body"),
             prompt(24, 286, "echo $CURRENT", t, 14),
             text(156, 286, f'<tspan fill="{t["faint"]}">→</tspan> Data Engineer at Yad2', t, 14, "yellow", "mono")]
        flow, _ = pipeline(470, 58, 336, t)
        b.append(flow)
    else:
        w, h = 480, 600
        b = [f'  <path d="M0.5 38 V12.5 A12 12 0 0 1 12.5 0.5 H{w - 12.5} A12 12 0 0 1 {w - 0.5} 12.5 V38 Z" fill="{t["panel"]}"/>',
             f'  <line x1="1" y1="38" x2="{w - 1}" y2="38" stroke="{t["border"]}"/>',
             text(20, 24, f'alexey<tspan fill="{t["faint"]}">@</tspan><tspan fill="{t["teal"]}">lakehouse</tspan><tspan fill="{t["faint"]}">:~$</tspan>', t, 14, "text", "mono"),
             prompt(24, 80, "whoami", t, 16),
             text(22, 130, "Alexey Serdtse", t, 46, "text", "sans", 800, extra=' letter-spacing="-1"'),
             prompt(24, 172, "cat headline.txt", t, 16),
             text(24, 204, "Data Engineer", t, 22, "text", "sans", 700),
             text(24, 232, "AI-Assisted Development", t, 20, "text", "sans", 700),
             text(24, 262, "Databricks · PySpark · AWS", t, 17, "body"),
             text(24, 286, "Airflow · Snowflake", t, 17, "body")]
        flow, _ = pipeline(24, 318, w - 48, t)
        b.append(flow)
        b.append(text(24, h - 22, f'$ <tspan fill="{t["muted"]}">echo $CURRENT</tspan> <tspan fill="{t["faint"]}">→</tspan> <tspan fill="{t["yellow"]}">Data Engineer at Yad2</tspan>', t, 15, "green", "mono"))
    label = "Alexey Serdtse — Data Engineer | AI-Assisted Development | Databricks · PySpark · AWS · Airflow · Snowflake"
    return frame(w, h, t, "\n".join(b), label, animated=True)


# --------------------------------------------------------------------------- stack
def tile(x, y, key, label, t, size=52):
    ic = ICONS[key]
    color = t["icon_override"].get(key, ic["hex"])
    s = size * 0.5 / 24
    off = size * 0.25
    return (f'  <rect x="{x}" y="{y}" width="{size}" height="{size}" rx="10" fill="{t["panel"]}" stroke="{t["border"]}"/>\n'
            f'  <path transform="translate({x + off:.1f} {y + off:.1f}) scale({s:.4f})" fill="#{color}" d="{ic["path"]}"/>\n'
            + text(x + size / 2, y + size + 17, label, t, 12, "body", "mono", anchor="middle"))


STACK_NOW = [("spark", "pyspark"), ("databricks", "databricks"), ("python", "python"),
             ("postgres", "postgres"), ("airflow", "airflow"), ("aws", "aws")]
STACK_NOW_EXTRA = ["+ delta lake", "+ unity catalog", "+ mwaa · s3 · glue"]
STACK_WH = [("snowflake", "snowflake"), ("dbt", "dbt")]
STACK_WH_EXTRA = ["+ fivetran", "+ oracle · ssis"]
STACK_AI = [("claude", "claude"), ("git", "git"), ("jira", "jira")]
EARLIER = "sql server · teradata · sap bo · microstrategy · power bi"
SIDE = "docker · iceberg · great expectations · asset bundles"


def sql_header(t, x, y, cols, table, tail="", size=13):
    return text(x, y, f'$ <tspan fill="{t["blue"]}">SELECT</tspan> <tspan fill="{t["body"]}">{cols}</tspan> '
                      f'<tspan fill="{t["blue"]}">FROM</tspan> <tspan fill="{t["body"]}">{table}</tspan>{tail}', t, size, "green", "mono")


def stack(t, mobile):
    b = []
    order = f' <tspan fill="{t["blue"]}">ORDER BY</tspan> <tspan fill="{t["body"]}">recency;</tspan>'
    if not mobile:
        w = 830
        b.append(sql_header(t, 24, 36, "context, tools", "stack", order))
        y = 66
        b += [text(24, y + 24, "Current work", t, 15, "text", "sans", 700), text(24, y + 44, "Yad2 · daily", t, 12, "muted", "mono")]
        x = 170
        for k, lab in STACK_NOW:
            b.append(tile(x, y, k, lab, t)); x += 52 + 18
        for i, e in enumerate(STACK_NOW_EXTRA):
            b.append(text(x + 2, y + 16 + i * 19, e, t, 12.5, "muted", "mono"))
        y += 96
        b.append(f'  <line x1="24" y1="{y - 12}" x2="{w - 24}" y2="{y - 12}" stroke="{t["divider"]}"/>')
        b += [text(24, y + 24, "Warehouse &amp; ELT", t, 15, "text", "sans", 700), text(24, y + 44, "NICE · 3.5 years", t, 12, "muted", "mono")]
        x = 170
        for k, lab in STACK_WH:
            b.append(tile(x, y, k, lab, t)); x += 52 + 18
        for i, e in enumerate(STACK_WH_EXTRA):
            b.append(text(x + 2, y + 22 + i * 19, e, t, 12.5, "muted", "mono"))
        ax = 500
        b += [text(ax, y + 24, "AI &amp; tools", t, 15, "text", "sans", 700), text(ax, y + 44, "every day", t, 12, "muted", "mono")]
        x = ax + 116
        for k, lab in STACK_AI:
            b.append(tile(x, y, k, lab, t)); x += 52 + 18
        y += 96
        b.append(f'  <line x1="24" y1="{y - 12}" x2="{w - 24}" y2="{y - 12}" stroke="{t["divider"]}"/>')
        b.append(text(24, y + 10, f'earlier roles  <tspan fill="{t["body"]}">{EARLIER}</tspan>', t, 12.5, "muted", "mono"))
        b.append(text(24, y + 32, f'side projects  <tspan fill="{t["body"]}">{SIDE}</tspan>', t, 12.5, "muted", "mono"))
        h = y + 52
    else:
        w = 480
        b.append(sql_header(t, 20, 34, "context, tools", "stack", ";", 13))
        y = 62

        def group(y, title, sub, items, extras):
            out = [text(20, y + 16, title, t, 17, "text", "sans", 700),
                   text(w - 20, y + 16, sub, t, 13, "muted", "mono", anchor="end")]
            x = 20
            for k, lab in items:
                out.append(tile(x, y + 30, k, lab, t, 56)); x += 56 + 18
            if extras:
                out.append(text(20, y + 130, "  ".join(extras), t, 13, "muted", "mono"))
            return out, y + (150 if extras else 128)
        g, y = group(y, "Current work", "Yad2 · daily", STACK_NOW, ["+ delta lake", "+ unity catalog"])
        b += g
        g, y = group(y, "Warehouse &amp; ELT", "NICE · 3.5 yrs", STACK_WH, STACK_WH_EXTRA)
        b += g
        g, y = group(y, "AI &amp; tools", "every day", STACK_AI, None)
        b += g
        b.append(f'  <line x1="20" y1="{y}" x2="{w - 20}" y2="{y}" stroke="{t["divider"]}"/>')
        b.append(text(20, y + 26, "earlier roles", t, 13, "muted", "mono"))
        b.append(text(20, y + 46, "sql server · teradata · sap bo", t, 13, "body", "mono"))
        b.append(text(20, y + 66, "microstrategy · power bi", t, 13, "body", "mono"))
        b.append(text(20, y + 94, "side projects", t, 13, "muted", "mono"))
        b.append(text(20, y + 114, "docker · iceberg · asset bundles", t, 13, "body", "mono"))
        b.append(text(20, y + 134, "great expectations", t, 13, "body", "mono"))
        h = y + 154
    label = ("Stack. Current work at Yad2: PySpark, Databricks, Python, PostgreSQL, Airflow, AWS, Delta Lake, Unity Catalog. "
             "Warehouse and ELT at NICE: Snowflake, dbt, Fivetran, Oracle, SSIS. AI and tools: Claude Code, Git, Jira.")
    return frame(w, h, t, "\n".join(b), label)


# --------------------------------------------------------------------------- impact
IMPACT = [("130 TB", ["of active data in the Snowflake", "environment I administered"]),
          ("300–400", ["users on that", "Snowflake account"]),
          ("30+ → 6 min", ["dbt project runtime,", "before and after my rework"]),
          ("Hundreds", ["of data processes audited", "for the move to the cloud"])]


def impact(t, mobile):
    b = []
    if not mobile:
        w = 830
        b.append(sql_header(t, 24, 36, "figure, context", "impact;", ""))
        cw = (w - 48 - 16) / 2
        for i, (fig, ctx) in enumerate(IMPACT):
            cx = 24 + (i % 2) * (cw + 16)
            cy = 56 + (i // 2) * 104
            b.append(f'  <rect x="{cx:.1f}" y="{cy}" width="{cw:.1f}" height="90" rx="8" fill="{t["panel"]}" stroke="{t["border"]}"/>')
            b.append(text(round(cx + 18, 1), cy + 40, fig, t, 28, "yellow", "sans", 800))
            for j, line in enumerate(ctx):
                b.append(text(round(cx + 18, 1), cy + 62 + j * 18, line, t, 14, "body"))
        h = 56 + 2 * 104 + 30
        b.append(text(w - 24, h - 14, "(4 rows)", t, 11.5, "faint", "mono", anchor="end"))
    else:
        w = 480
        b.append(sql_header(t, 20, 34, "figure, context", "impact;", "", 13))
        y = 54
        for fig, ctx in IMPACT:
            b.append(f'  <rect x="20" y="{y}" width="{w - 40}" height="98" rx="8" fill="{t["panel"]}" stroke="{t["border"]}"/>')
            b.append(text(38, y + 40, fig, t, 30, "yellow", "sans", 800))
            for j, line in enumerate(ctx):
                b.append(text(38, y + 64 + j * 19, line, t, 15.5, "body"))
            y += 110
        h = y + 26
        b.append(text(w - 20, h - 12, "(4 rows)", t, 12, "faint", "mono", anchor="end"))
    label = ("Impact: 130 TB of active data in the Snowflake environment I administered; 300–400 users on that account; "
             "dbt project runtime cut from 30+ to 6 minutes; hundreds of data processes audited for the move to the cloud")
    return frame(w, h, t, "\n".join(b), label)


# --------------------------------------------------------------------------- career
CAREER = [("2019", "Shufersal", "Data Analyst", ["Retail, Israel's largest", "supermarket chain"], "teal"),
          ("2021", "UMI", "BI/ETL Developer", ["Automotive, importer of", "Chevrolet and Isuzu"], "teal"),
          ("2022", "NICE", "Data Engineer", ["Enterprise software,", "contact center leader"], "blue"),
          ("2026 · HEAD", "Yad2", "Data Engineer", ["Israel's largest", "classifieds marketplace"], "yellow")]


def career(t, mobile):
    b = []
    pulse = lambda cx, cy: (f'  <g class="flow"><circle cx="{cx}" cy="{cy}" r="9" fill="none" stroke="{t["yellow"]}" stroke-width="2">'
                            f'<animate attributeName="r" values="9;16;9" dur="3s" repeatCount="indefinite"/>'
                            f'<animate attributeName="stroke-opacity" values="0.6;0;0.6" dur="3s" repeatCount="indefinite"/></circle></g>')
    if not mobile:
        w, h = 830, 224
        b.append(prompt(24, 36, "git log --graph --reverse career", t))
        xs = [105, 312, 519, 726]
        y = 92
        b.append(f'  <path d="M{xs[0]} {y} H {xs[3]}" stroke="{t["border"]}" stroke-width="3" stroke-linecap="round"/>')
        b.append(f'  <path d="M{xs[2]} {y} H {xs[3]}" stroke="{t["yellow"]}" stroke-opacity="0.6" stroke-width="3" stroke-linecap="round"/>')
        for x, (yr, co, role, desc, tone) in zip(xs, CAREER):
            head = tone == "yellow"
            b.append(f'  <circle cx="{x}" cy="{y}" r="8" fill="{t["yellow"] if head else t["bg"]}" stroke="{t[tone]}" stroke-width="2.5"/>')
            b.append(text(x, y - 18, yr, t, 12.5, "yellow" if head else "muted", "mono", anchor="middle"))
            b.append(text(x, y + 38, co, t, 19, "text", "sans", 800, "middle"))
            b.append(text(x, y + 60, role, t, 13, tone, "mono", anchor="middle"))
            for j, line in enumerate(desc):
                b.append(text(x, y + 84 + j * 17, line, t, 13, "muted", anchor="middle"))
        b.append(pulse(xs[3], y))
    else:
        w = 480
        b.append(prompt(20, 34, "git log --graph career", t, 14))
        y0, step = 74, 104
        x = 36
        ys = [y0 + i * step for i in range(4)]
        b.append(f'  <path d="M{x} {ys[0]} V {ys[3]}" stroke="{t["border"]}" stroke-width="3" stroke-linecap="round"/>')
        b.append(f'  <path d="M{x} {ys[0]} V {ys[1]}" stroke="{t["yellow"]}" stroke-opacity="0.6" stroke-width="3" stroke-linecap="round"/>')
        for yy, (yr, co, role, desc, tone) in zip(reversed(ys), CAREER):
            head = tone == "yellow"
            b.append(f'  <circle cx="{x}" cy="{yy}" r="8" fill="{t["yellow"] if head else t["bg"]}" stroke="{t[tone]}" stroke-width="2.5"/>')
            b.append(text(62, yy + 6, co, t, 20, "text", "sans", 800))
            b.append(text(w - 20, yy + 6, yr, t, 13, "yellow" if head else "muted", "mono", anchor="end"))
            b.append(text(62, yy + 30, role, t, 14, tone, "mono"))
            b.append(text(62, yy + 52, " ".join(desc), t, 14, "muted"))
        b.append(pulse(x, ys[0]))
        h = ys[3] + 76
    label = "Career: 2019 Data Analyst at Shufersal; 2021 BI/ETL Developer at UMI; 2022 Data Engineer at NICE; 2026 Data Engineer at Yad2"
    return frame(w, h, t, "\n".join(b), label, animated=True)


# --------------------------------------------------------------------------- project card
def project(t, mobile):
    b = []
    if not mobile:
        w, h = 830, 150
        b.append(prompt(24, 34, "cd ~/hm_retail_analytics", t))
        b.append(text(w - 24, 34, "↗", t, 18, "yellow", anchor="end"))
        b.append(text(24, 74, "hm_retail_analytics", t, 26, "text", "sans", 800))
        b.append(text(24, 102, "31.8M H&amp;M transactions as a Kimball star with SCD2 price history", t, 15, "body"))
        b.append(text(24, 130, "dbt · duckdb · airflow · python · sqlfluff", t, 13, "teal", "mono"))
        for i, (lab, tone) in enumerate([("raw", "bronze"), ("stg", "muted"), ("dwh", "yellow")]):
            cx = 650 + i * 64
            fill = t["yellow"] if tone == "yellow" else t["bg"]
            if i < 2:
                b.append(f'  <path d="M{cx + 10} 70 H {cx + 54}" stroke="{t["conn"]}" stroke-width="2"/>')
            b.append(f'  <circle cx="{cx}" cy="70" r="9" fill="{fill}" stroke="{t[tone]}" stroke-width="2.5"/>')
            b.append(text(cx, 100, lab, t, 12, tone, "mono", anchor="middle"))
    else:
        w, h = 480, 190
        b.append(prompt(20, 34, "cd ~/hm_retail_analytics", t, 14))
        b.append(text(w - 20, 34, "↗", t, 20, "yellow", anchor="end"))
        b.append(text(20, 76, "hm_retail_analytics", t, 28, "text", "sans", 800))
        b.append(text(20, 106, "31.8M H&amp;M transactions as a Kimball", t, 16, "body"))
        b.append(text(20, 128, "star with SCD2 price history", t, 16, "body"))
        b.append(text(20, 162, "dbt · duckdb · airflow · sqlfluff", t, 14, "teal", "mono"))
    return frame(w, h, t, "\n".join(b), "hm_retail_analytics — dbt and DuckDB dimensional warehouse over 31.8M H&M transactions")


BUILDERS = {"hero": hero, "stack": stack, "impact": impact, "career": career, "project": project}

if __name__ == "__main__":
    for name, fn in BUILDERS.items():
        for theme, t in THEMES.items():
            for mobile in (False, True):
                out = ASSETS / f"{name}-{theme}{'-mobile' if mobile else ''}.svg"
                out.write_text(fn(t, mobile))
                print(out.relative_to(ROOT))
