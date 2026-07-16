#!/usr/bin/env python3
"""Render ./blind-spots-run/findings.json to a dark-mode dashboard.html (stdlib only)."""
import argparse
import html
import json
import sys
import webbrowser
from pathlib import Path

RUN_DIR = Path("./blind-spots-run")

QUAD = {
    "blind_spot":   ("BLIND SPOT", "#ef4444", "🔴", "you're paying for this to be true"),
    "solid_ground": ("SOLID GROUND", "#22c55e", "🟢", "big bet, and you know it"),
    "fog":          ("FOG", "#9ca3af", "⚪️", "unknown, but cheap to be wrong about"),
    "idle_edge":    ("IDLE EDGE", "#3b82f6", "🔵", "proven, and you're not betting on it"),
}
TYPE_ICON = {
    "Audience": "👤", "Angle": "💬", "Offer": "🏷️", "Product": "📦", "Channel": "📡",
}

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:#0b0f14;color:#e5e7eb;font:15px/1.6 -apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;padding:40px 20px}
.wrap{max-width:1000px;margin:0 auto}
h1{font-size:26px;margin-bottom:4px}
.sub{color:#9ca3af;margin-bottom:28px;font-size:14px}
.tiles{display:flex;gap:14px;margin-bottom:32px;flex-wrap:wrap}
.tile{flex:1;min-width:130px;background:#111827;border:1px solid #1f2937;border-radius:12px;padding:16px 18px}
.tile .n{font-size:30px;font-weight:700}
.tile .l{color:#9ca3af;font-size:11px;text-transform:uppercase;letter-spacing:.08em}

/* ---- Bet Matrix ---- */
.matrix-wrap{background:#111827;border:1px solid #1f2937;border-radius:16px;padding:26px 28px 20px;margin-bottom:32px}
.matrix-wrap h2{font-size:18px;margin-bottom:4px}
.matrix-wrap .mnote{color:#9ca3af;font-size:13px;margin-bottom:20px}
.plot{position:relative;height:460px;margin:0 0 10px 54px;border-left:2px solid #374151;border-bottom:2px solid #374151}
/* Dividers sit at 55% to match the scoring rule (high >=6, low <=5): a score of
   5 must render clearly inside the low band, 6 clearly inside the high band. */
.qbox{position:absolute;opacity:.5}
.q-tl{left:0;top:0;width:55%;height:45%;background:rgba(239,68,68,.16);border-bottom:1px dashed #374151;border-right:1px dashed #374151}
.q-tr{left:55%;top:0;width:45%;height:45%;background:rgba(34,197,94,.10);border-bottom:1px dashed #374151}
.q-bl{left:0;top:45%;width:55%;height:55%;background:rgba(156,163,175,.06);border-right:1px dashed #374151}
.q-br{left:55%;top:45%;width:45%;height:55%;background:rgba(59,130,246,.10)}
.qlab{position:absolute;font-size:11px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;opacity:.95;z-index:2}
.dot{position:absolute;width:34px;height:34px;border-radius:50%;display:flex;align-items:center;justify-content:center;
     font-size:15px;transform:translate(-50%,50%);z-index:3;border:2px solid #0b0f14;cursor:default}
.dot span.id{position:absolute;bottom:-17px;font-size:10px;color:#9ca3af;white-space:nowrap;font-weight:600}
.ax-y{position:absolute;left:-46px;top:50%;transform:rotate(-90deg) translateX(50%);transform-origin:right center;
      color:#9ca3af;font-size:12px;letter-spacing:.08em;text-transform:uppercase;font-weight:700;white-space:nowrap}
.ax-x{text-align:center;color:#9ca3af;font-size:12px;letter-spacing:.08em;text-transform:uppercase;font-weight:700;margin-left:54px}
.ends{display:flex;justify-content:space-between;margin-left:54px;color:#6b7280;font-size:11px}

/* ---- top blind spot ---- */
.top{background:#3f1d1d;border:1px solid #7f1d1d;border-radius:16px;padding:24px 28px;margin-bottom:32px}
.top h2{color:#fca5a5;font-size:13px;text-transform:uppercase;letter-spacing:.1em;margin-bottom:10px}
.top .thebet{font-size:26px;font-weight:700;color:#fff;line-height:1.35;margin-bottom:18px}
.top .row{margin-bottom:12px;font-size:14px}
.top .row b{display:block;color:#fca5a5;font-size:11px;text-transform:uppercase;letter-spacing:.06em;margin-bottom:3px}
.rule{background:#052e16;border:1px solid #14532d;border-radius:12px;padding:16px 20px;margin-top:16px}
.rule b{display:block;color:#4ade80;font-size:11px;text-transform:uppercase;letter-spacing:.08em;margin-bottom:6px}
.rule .txt{font-size:17px;font-weight:600;color:#ecfdf5;line-height:1.45}
.testline{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}
.cost{background:rgba(255,255,255,.1);border-radius:999px;padding:2px 10px;font-size:12px;font-weight:700;color:#fff}

/* ---- bet cards ---- */
.bet{background:#111827;border:1px solid #1f2937;border-left:3px solid;border-radius:12px;padding:18px 22px;margin-bottom:14px}
.bhead{display:flex;align-items:center;gap:12px;margin-bottom:10px;flex-wrap:wrap}
.btype{font-size:11px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#9ca3af}
.bq{font-size:10px;font-weight:800;letter-spacing:.08em;padding:2px 8px;border-radius:99px}
.bscores{margin-left:auto;display:flex;gap:14px;font-size:12px;color:#9ca3af;font-variant-numeric:tabular-nums}
.bscores b{color:#e5e7eb}
.btext{font-size:19px;font-weight:600;margin-bottom:12px;line-height:1.4}
.ev{display:flex;gap:10px;margin:6px 0;font-size:13.5px}
.ev .k{flex:0 0 74px;font-size:10px;text-transform:uppercase;letter-spacing:.05em;padding-top:3px;font-weight:700}
.ev.for .k{color:#4ade80}
.ev.against .k{color:#f87171}
.ev .v{flex:1;color:#cbd5e1}
.cost-line{color:#9ca3af;font-size:13px;margin-top:8px;font-style:italic}

.edges{background:#0f1520;border:1px solid #1e3a5f;border-radius:12px;padding:16px 20px;margin:26px 0}
.edges h3{color:#60a5fa;font-size:12px;text-transform:uppercase;letter-spacing:.08em;margin-bottom:8px}
.edges li{margin-left:18px;margin-bottom:5px;color:#cbd5e1;font-size:14px}
.cavs{background:#0f1520;border:1px solid #1f2937;border-radius:10px;padding:13px 18px;color:#9ca3af;font-size:13px}
.cavs li{margin-left:18px;margin-bottom:4px}
.foot{text-align:center;color:#4b5563;font-size:12px;margin-top:30px}
"""


def esc(s):
    return html.escape(str(s or ""))


def render_matrix(bets):
    """2x2 scatter: x = evidence (0-10), y = exposure (0-10). Origin bottom-left."""
    dots = []
    for b in bets:
        ev = max(0, min(10, float(b.get("evidence", 0))))
        ex = max(0, min(10, float(b.get("exposure", 0))))
        color = QUAD.get(b.get("quadrant", "fog"), QUAD["fog"])[1]
        icon = TYPE_ICON.get(b.get("type", ""), "•")
        left = (ev / 10) * 100
        bottom = (ex / 10) * 100
        label = esc(b.get("id", "").replace("bet-", "B"))
        dots.append(
            f'<div class="dot" style="left:{left:.1f}%;bottom:{bottom:.1f}%;background:{color}">'
            f'{icon}<span class="id">{label}</span></div>'
        )
    return f"""
    <div class="matrix-wrap">
      <h2>🎯 The Bet Matrix</h2>
      <div class="mnote">Every bet your spend rides on, plotted by how much is riding on it against how well you actually know it. The red quadrant is what you're paying for without checking.</div>
      <div class="plot">
        <div class="qbox q-tl"></div><div class="qbox q-tr"></div>
        <div class="qbox q-bl"></div><div class="qbox q-br"></div>
        <div class="qlab" style="left:14px;top:12px;color:#ef4444">🔴 Blind Spot</div>
        <div class="qlab" style="right:14px;top:12px;color:#22c55e">Solid Ground 🟢</div>
        <div class="qlab" style="left:14px;bottom:12px;color:#9ca3af">⚪️ Fog</div>
        <div class="qlab" style="right:14px;bottom:12px;color:#3b82f6">Idle Edge 🔵</div>
        <div class="ax-y">Exposure →</div>
        {''.join(dots)}
      </div>
      <div class="ends"><span>← nobody checked</span><span>proven →</span></div>
      <div class="ax-x">Evidence</div>
    </div>"""


def render_top(top, bets):
    if not top:
        return ('<div class="edges" style="border-color:#14532d;background:#052e16">'
                '<h3 style="color:#4ade80">No blind spots found</h3>'
                '<div style="color:#cbd5e1;font-size:14px">Every high-exposure bet in this account has real evidence behind it. Rare — and a genuine result.</div></div>')
    cost = f'<span class="cost">{esc(top.get("test_cost"))}</span>' if top.get("test_cost") else ""
    return f"""
    <div class="top">
      <h2>🔦 Your #1 blind spot</h2>
      <div class="thebet">“{esc(top.get('the_bet'))}”</div>
      <div class="row"><b>What you're assuming</b>{esc(top.get('the_assumption'))}</div>
      <div class="row"><b>What's missing</b>{esc(top.get('whats_missing'))}</div>
      <div class="row"><b>Cheapest test that settles it</b>
        <div class="testline"><span>{esc(top.get('cheapest_test'))}</span>{cost}</div>
      </div>
      <div class="rule"><b>⚖️ Decision rule — commit before you look</b>
        <div class="txt">{esc(top.get('decision_rule'))}</div>
      </div>
    </div>"""


def render_bet(b):
    qlabel, qcolor, qicon, _ = QUAD.get(b.get("quadrant", "fog"), QUAD["fog"])
    icon = TYPE_ICON.get(b.get("type", ""), "•")
    ev_for = (f'<div class="ev for"><div class="k">Evidence</div><div class="v">“{esc(b["evidence_for"])}”</div></div>'
              if b.get("evidence_for") else
              '<div class="ev for"><div class="k">Evidence</div><div class="v" style="color:#f87171">None found — this is an assertion.</div></div>')
    ev_ag = (f'<div class="ev against"><div class="k">Missing</div><div class="v">{esc(b["evidence_against"])}</div></div>'
             if b.get("evidence_against") else "")
    cost = f'<div class="cost-line">If this is wrong: {esc(b["what_it_costs"])}</div>' if b.get("what_it_costs") else ""
    why = f'<div style="color:#9ca3af;font-size:13.5px;margin-top:8px">{esc(b.get("why"))}</div>' if b.get("why") else ""
    return f"""
    <div class="bet" style="border-left-color:{qcolor}">
      <div class="bhead">
        <span class="btype">{icon} {esc(b.get('type'))} bet</span>
        <span class="bq" style="background:{qcolor}22;color:{qcolor}">{qicon} {qlabel}</span>
        <span class="bscores"><span>exposure <b>{b.get('exposure',0)}</b>/10</span><span>evidence <b>{b.get('evidence',0)}</b>/10</span></span>
      </div>
      <div class="btext">“{esc(b.get('bet'))}”</div>
      {ev_for}{ev_ag}{why}{cost}
    </div>"""


def render(data):
    bets = data.get("bets", [])
    counts = {k: sum(1 for b in bets if b.get("quadrant") == k) for k in QUAD}
    tiles = f"""
    <div class="tiles">
      <div class="tile"><div class="n" style="color:#ef4444">{counts['blind_spot']}</div><div class="l">blind spots</div></div>
      <div class="tile"><div class="n" style="color:#22c55e">{counts['solid_ground']}</div><div class="l">solid ground</div></div>
      <div class="tile"><div class="n" style="color:#9ca3af">{counts['fog']}</div><div class="l">fog</div></div>
      <div class="tile"><div class="n" style="color:#3b82f6">{counts['idle_edge']}</div><div class="l">idle edges</div></div>
    </div>"""
    order = {"blind_spot": 0, "idle_edge": 1, "solid_ground": 2, "fog": 3}
    cards = "".join(render_bet(b) for b in sorted(
        bets, key=lambda b: (order.get(b.get("quadrant"), 9), -int(b.get("exposure", 0)))))
    edges = ""
    if data.get("idle_edges"):
        items = "".join(f"<li>{esc(e)}</li>" for e in data["idle_edges"])
        edges = f'<div class="edges"><h3>🔵 Idle edges — proven, and you\'re not spending against them</h3><ul>{items}</ul></div>'
    cavs = "".join(f"<li>{esc(c)}</li>" for c in data.get("caveats", []))
    return f"""<!doctype html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Blind Spots — {esc(data.get('brand'))}</title><style>{CSS}</style></head><body>
<div class="wrap">
  <h1>🔦 Blind Spots — {esc(data.get('brand'))}</h1>
  <div class="sub">{esc(data.get('product_context'))} · spend {esc(data.get('spend_band'))} · {esc(data.get('generated_on'))}</div>
  {tiles}
  {render_matrix(bets)}
  {render_top(data.get('top_blind_spot'), bets)}
  <h2 style="font-size:18px;margin:26px 0 14px">Every bet on the table</h2>
  {cards}
  {edges}
  <div class="cavs"><b>Caveats</b><ul>{cavs}</ul></div>
  <div class="foot">None of these are wrong. They're unchecked — and you're paying for them to be right.</div>
</div></body></html>"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-open", action="store_true")
    args = ap.parse_args()
    src = RUN_DIR / "findings.json"
    if not src.exists():
        print(f"{src} not found — write findings.json first (schema in SKILL.md)", file=sys.stderr)
        sys.exit(1)
    data = json.loads(src.read_text())
    out = RUN_DIR / "dashboard.html"
    out.write_text(render(data))
    print(f"wrote {out}")
    if not args.no_open:
        webbrowser.open(out.resolve().as_uri())


if __name__ == "__main__":
    main()
