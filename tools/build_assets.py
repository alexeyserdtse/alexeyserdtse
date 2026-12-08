"""Build every README image in GitHub dark/light themes and desktop/mobile layouts.

Usage:  python3 tools/build_assets.py
Writes assets/<name>-<theme>.svg (desktop, drawn at 830 px, shown at 720 px)
and    assets/<name>-mobile.svg (480 px, stacked layout, both themes inside — see adaptive()).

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


DESKTOP_W = 830      # design canvas, matches GitHub's README column
DESKTOP_SHOWN = 830  # intrinsic width; README sets width="100%" so images align with the text column


def frame(w, h, t, body, label, animated=False):
    shown_w = DESKTOP_SHOWN if w == DESKTOP_W else w
    shown_h = round(h * shown_w / w)
    motion = "    @media (prefers-reduced-motion: reduce) { .flow { display: none; } }\n" if animated else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{shown_w}" height="{shown_h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">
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
T_CYCLE = 7  # seconds for one ticket → deploy → gold cycle


def _kt(*pts):
    """keyTimes string, clamped into (0, 1) and strictly increasing."""
    out, last = [], -1.0
    for v in pts:
        v = min(max(v, 0.0), 1.0)
        if v <= last:
            v = last + 0.001
        out.append(round(v, 3))
        last = v
    out[0], out[-1] = 0, 1
    return ";".join(str(v) for v in out)


def glow(x, y, w, h, rx, color, a, b, hold=0.0):
    """Overlay that lights up between cycle fractions a..b (optionally holds a dim 'done' state)."""
    m = (a + b) / 2
    vals, kts = ("0;0;1;{h};{h};0".format(h=hold), _kt(0, a, m, b, 0.95, 1))
    return (f'    <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{color}" fill-opacity="0.22" '
            f'stroke="{color}" stroke-width="2" opacity="0">\n'
            f'      <animate attributeName="opacity" values="{vals}" keyTimes="{kts}" dur="{T_CYCLE}s" repeatCount="indefinite"/>\n'
            f'    </rect>')


def pulse(cx, cy, r0, r1, color, a, b):
    """Ring that fires once at cycle fraction a and fades out by b."""
    kts = _kt(0, a, a + 0.005, b, 1)
    return (f'    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r0}" fill="none" stroke="{color}" stroke-width="2" opacity="0">\n'
            f'      <animate attributeName="r" values="{r0};{r0};{r0};{r1};{r1}" keyTimes="{kts}" dur="{T_CYCLE}s" repeatCount="indefinite"/>\n'
            f'      <animate attributeName="opacity" values="0;0;0.9;0;0" keyTimes="{kts}" dur="{T_CYCLE}s" repeatCount="indefinite"/>\n'
            f'    </circle>')


def rect_pulse(x, y, w, h, rx, grow, color, a, b):
    """Rounded-rect outline that expands by `grow` px from cycle fraction a to b."""
    kts = _kt(0, a, a + 0.005, b, 1)
    an = lambda attr, v0, v1: (f'<animate attributeName="{attr}" values="{v0:.1f};{v0:.1f};{v0:.1f};{v1:.1f};{v1:.1f}" '
                               f'keyTimes="{kts}" dur="{T_CYCLE}s" repeatCount="indefinite"/>')
    return (f'    <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="none" stroke="{color}" stroke-width="2" opacity="0">'
            + an("x", x, x - grow) + an("y", y, y - grow) + an("width", w, w + 2 * grow) + an("height", h, h + 2 * grow)
            + f'<animate attributeName="opacity" values="0;0;0.9;0;0" keyTimes="{kts}" dur="{T_CYCLE}s" repeatCount="indefinite"/></rect>')


def packet(pid, color, a, b, r=3, halo=False):
    """Dot that travels along path #pid only during cycle fractions a..b."""
    kts = _kt(0, a, b, 1)
    okts = _kt(0, a, a + 0.01, b - 0.01, b, 1)
    motion = (f'<animateMotion dur="{T_CYCLE}s" repeatCount="indefinite" calcMode="linear" keyPoints="0;0;1;1" keyTimes="{kts}">'
              f'<mpath xlink:href="#{pid}"/></animateMotion>')
    fade = f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="{okts}" dur="{T_CYCLE}s" repeatCount="indefinite"/>'
    out = []
    if halo:
        out.append(f'    <circle r="{r * 2.6}" fill="{color}" fill-opacity="0.25" opacity="0">{motion}{fade}</circle>')
    out.append(f'    <circle r="{r}" fill="{color}" opacity="0">{motion}{fade}</circle>')
    return "\n".join(out)


def pipeline(x0, y0, width, t):
    """Agent build panel → deploy → run flow, animated as one timed cycle:
    stages light up ticket..deliver, a deploy packet travels into Airflow,
    then data moves sources → bronze → silver → gold → consumers."""
    p, lines, anim = [], [], []
    conn = lambda pid, d: lines.append(f'  <path id="{pid}" d="{d}" fill="none" stroke="{t["conn"]}" stroke-width="1.6" stroke-linecap="round"/>')

    # ---- build panel
    ph = 74
    p.append(f'  <rect x="{x0}" y="{y0}" width="{width}" height="{ph}" rx="8" fill="{t["panel"]}" stroke="{t["border"]}"/>')
    p.append(f'  <circle cx="{x0 + 14}" cy="{y0 + 17}" r="4.5" fill="{t["purple"]}"/>')
    p.append(text(x0 + 26, y0 + 22, f'build <tspan fill="{t["muted"]}" font-weight="400">· claude code agents</tspan>', t, 13, "text", "mono", 700))
    p.append(text(x0 + width - 12, y0 + 22, "✓ gated", t, 12, "green", "mono", anchor="end"))
    stages = ["ticket", "design", "tests", "develop", "deliver"]
    gap = 8
    sw = (width - 24 - gap * 4) / 5
    sy = y0 + 34
    s_start, s_len = 0.02, 0.07
    stage_x = []
    for i, s in enumerate(stages):
        x = x0 + 12 + i * (sw + gap)
        stage_x.append(x)
        p.append(chip(round(x, 1), sy, round(sw, 1), s, t, "purple", 24, 12))
        a = s_start + i * s_len
        anim.append(glow(x, sy, sw, 24, 6, t["purple"], a, a + s_len * 1.6, hold=0.35))
    # progress bar of the agent run
    bar_y = y0 + ph - 8
    p.append(f'  <rect x="{x0 + 12}" y="{bar_y}" width="{width - 24}" height="2" rx="1" fill="{t["divider"]}"/>')
    pb_end = s_start + 5 * s_len
    anim.append(f'    <rect x="{x0 + 12}" y="{bar_y}" width="0" height="2" rx="1" fill="{t["purple"]}">\n'
                f'      <animate attributeName="width" values="0;0;{width - 24};{width - 24};0" keyTimes="{_kt(0, s_start, pb_end, 0.95, 1)}" dur="{T_CYCLE}s" repeatCount="indefinite"/>\n'
                f'    </rect>')

    # ---- run header
    ry = y0 + ph + 44
    run_cx, run_cy = x0 + 5, ry - 5
    p.append(f'  <circle cx="{run_cx}" cy="{run_cy}" r="4.5" fill="{t["orange"]}"/>')
    p.append(text(x0 + 17, ry, f'run <tspan fill="{t["muted"]}" font-weight="400">· airflow</tspan>', t, 13, "text", "mono", 700))
    # release steps light up in order once the agents finish: pr → ✓ → ci → ✓ → deploy
    def step(label, lit, at):
        kts = _kt(0, at, at + 0.01, 0.95, 1)
        return (f'<tspan fill="{t["faint"]}">{label}<animate attributeName="fill" '
                f'values="{t["faint"]};{t["faint"]};{lit};{lit};{t["faint"]}" keyTimes="{kts}" '
                f'dur="{T_CYCLE}s" repeatCount="indefinite"/></tspan>')
    rel = [("pr", t["body"], 0.01), (" ✓", t["green"], 0.03), (" · ci", t["body"], 0.045),
           (" ✓", t["green"], 0.065), (" → deploy", t["purple"], 0.085)]
    label = "".join(step(lab, col, pb_end + off) for lab, col, off in rel)
    p.append(f'  <text x="{x0 + width}" y="{ry}" class="mono" font-size="12" font-weight="700" text-anchor="end" xml:space="preserve">{label}</text>')

    # ---- deploy link: deliver chip → run dot
    dx = stage_x[4] + sw / 2
    lane = y0 + ph + 16
    dep = (f"M{dx:.1f} {sy + 24} V {lane - 8} Q {dx:.1f} {lane}, {dx - 8:.1f} {lane} "
           f"H {run_cx + 8} Q {run_cx} {lane}, {run_cx} {lane + 8} V {run_cy - 5}")
    lines.append(f'  <path id="dep" d="{dep}" fill="none" stroke="{t["purple"]}" stroke-opacity="0.55" stroke-width="1.5" stroke-dasharray="3 4"/>')
    d_a, d_b = pb_end + 0.095, pb_end + 0.235
    anim.append(packet("dep", t["purple"], d_a, d_b, r=3.5, halo=True))
    anim.append(pulse(run_cx, run_cy, 4.5, 14, t["orange"], d_b, d_b + 0.1))

    # ---- data flow nodes
    src_w = 84
    srcs = ["api", "postgres", "s3"]
    src_y = [ry + 16, ry + 46, ry + 76]
    for s_, yy in zip(srcs, src_y):
        p.append(chip(x0, yy, src_w, s_, t, "teal", 24, 12))
    node_w = (width - src_w - 3 * 22) / 3
    bx = x0 + src_w + 22
    mid = ry + 58
    tones = [("bronze", "bronze", t["tint_bronze"]), ("silver", "muted", t["panel"]), ("gold", "yellow", t["tint_yellow"])]
    xs = []
    for i, (lab, tone, fill) in enumerate(tones):
        nx = bx + i * (node_w + 22)
        xs.append(nx)
        p.append(f'  <rect x="{nx:.1f}" y="{mid - 15}" width="{node_w:.1f}" height="30" rx="7" fill="{fill}" stroke="{t[tone]}" stroke-opacity="0.8"/>')
        p.append(text(round(nx + node_w / 2, 1), mid + 5, lab, t, 13, tone, "mono", 700, "middle"))
    for i, yy in enumerate(src_y):
        conn(f"s{i}", f"M{x0 + src_w} {yy + 12} C {bx - 10} {yy + 12}, {bx - 12} {mid}, {bx:.1f} {mid}")
        anim.append(packet(f"s{i}", t["teal"], d_b + 0.02 + i * 0.02, d_b + 0.12 + i * 0.02))
    conn("b2s", f"M{xs[0] + node_w:.1f} {mid} H {xs[1]:.1f}")
    conn("s2g", f"M{xs[1] + node_w:.1f} {mid} H {xs[2]:.1f}")
    t_b = d_b + 0.14
    anim.append(glow(xs[0], mid - 15, node_w, 30, 7, t["bronze"], t_b, t_b + 0.1))
    anim.append(packet("b2s", t["body"], t_b + 0.06, t_b + 0.12))
    t_s = t_b + 0.12
    anim.append(glow(xs[1], mid - 15, node_w, 30, 7, t["muted"], t_s, t_s + 0.1))
    anim.append(packet("s2g", t["yellow"], t_s + 0.06, t_s + 0.12))
    t_g = t_s + 0.12
    anim.append(glow(xs[2], mid - 15, node_w, 30, 7, t["yellow"], t_g, min(t_g + 0.12, 0.94)))
    anim.append(rect_pulse(xs[2], mid - 15, node_w, 30, 7, 10, t["yellow"], t_g + 0.02, min(t_g + 0.12, 0.96)))

    p.append(text(round((xs[1] + node_w + xs[2]) / 2, 1), mid - 22, "dq ✓", t, 12, "green", "mono", anchor="middle"))
    p.append(text(x0 + width, mid + 40, "→ bi · ml · ai apps", t, 12, "muted", "mono", anchor="end"))

    body = "\n".join(lines) + "\n" + "\n".join(p) + '\n  <g class="flow">\n' + "\n".join(anim) + "\n  </g>"
    return body, mid + 48


def hero(t, mobile):
    if not mobile:
        w, h = 830, 292
        b = [f'  <path d="M0.5 38 V12.5 A12 12 0 0 1 12.5 0.5 H{w - 12.5} A12 12 0 0 1 {w - 0.5} 12.5 V38 Z" fill="{t["panel"]}"/>',
             f'  <line x1="1" y1="38" x2="{w - 1}" y2="38" stroke="{t["border"]}"/>',
             text(20, 24, f'alexey<tspan fill="{t["faint"]}">@</tspan><tspan fill="{t["teal"]}">lakehouse</tspan><tspan fill="{t["faint"]}">:~$</tspan>', t, 13.5, "text", "mono"),
             text(w - 20, 24, "Israel · UTC+2", t, 13, "muted", "mono", anchor="end"),
             prompt(24, 76, "whoami", t, 14),
             text(22, 122, "Alexey Serdtse", t, 42, "text", "sans", 800, extra=' letter-spacing="-1"'),
             prompt(24, 162, "cat headline.txt", t, 14),
             text(24, 190, f'Data Engineer <tspan fill="{t["faint"]}" font-weight="400">|</tspan> AI-Assisted Development', t, 18.5, "text", "sans", 700),
             text(24, 216, "Databricks · PySpark · AWS · Airflow · Snowflake", t, 16, "body"),
             prompt(24, 262, "echo $CURRENT", t, 14),
             text(156, 262, f'<tspan fill="{t["faint"]}">→</tspan> Data Engineer at Yad2', t, 14, "yellow", "mono")]
        flow, _ = pipeline(470, 52, 336, t)
        b.append(flow)
    else:
        w, h = 480, 590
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
            cy = 56 + (i // 2) * 76
            b.append(f'  <rect x="{cx:.1f}" y="{cy}" width="{cw:.1f}" height="64" rx="8" fill="{t["panel"]}" stroke="{t["border"]}"/>')
            b.append(text(round(cx + 16, 1), cy + 41, fig, t, 24, "yellow", "sans", 800))
            for j, line in enumerate(ctx):
                b.append(text(round(cx + 172, 1), cy + 28 + j * 18, line, t, 13.5, "body"))
        h = 56 + 2 * 76 + 28
        b.append(text(w - 24, h - 14, "(4 rows)", t, 12, "faint", "mono", anchor="end"))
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

def adaptive(dark_svg, light_svg):
    """One SVG holding both themes; the image picks one with its own prefers-color-scheme.

    Used for the mobile images: GitHub rewrites <picture> sources whose media mentions
    prefers-color-scheme (for users with an explicit theme it turns them into "all"),
    so a combined "(max-width) and (prefers-color-scheme)" source would match on desktop.
    Mobile sources therefore use a width-only media query and theme themselves here.
    """
    import re

    def split(svg):
        head, rest = svg.split("<style>\n", 1)
        style, body = rest.split("  </style>\n", 1)
        return head, style, body.rsplit("</svg>", 1)[0]

    head, style, dark_body = split(dark_svg)
    _, _, light_body = split(light_svg)
    light_body = re.sub(r'id="([^"]+)"', r'id="L\1"', light_body)
    light_body = re.sub(r'href="#([^"]+)"', r'href="#L\1"', light_body)
    style += ("    .theme-light { display: none; }\n"
              "    @media (prefers-color-scheme: light) { .theme-dark { display: none; } .theme-light { display: inline; } }\n")
    return (f"{head}<style>\n{style}  </style>\n"
            f'  <g class="theme-dark">\n{dark_body}  </g>\n  <g class="theme-light">\n{light_body}  </g>\n</svg>\n')


if __name__ == "__main__":
    for name, fn in BUILDERS.items():
        for theme, t in THEMES.items():
            out = ASSETS / f"{name}-{theme}.svg"
            out.write_text(fn(t, False))
            print(out.relative_to(ROOT))
        out = ASSETS / f"{name}-mobile.svg"
        out.write_text(adaptive(fn(THEMES["dark"], True), fn(THEMES["light"], True)))
        print(out.relative_to(ROOT))
