#!/usr/bin/env python3
"""Render the Family OS evening email (email-safe HTML + plain text) from a JSON file.

Usage: python3 render.py data.json out_dir
Writes out_dir/email.html and out_dir/email.txt
Tables and inline styles only, so Gmail keeps the layout.
"""
import json, sys, html, os

GREEN = "#0f6e56"; INK = "#16211c"; SOFT = "#3a4a43"; MUTED = "#657872"
LINE = "#e1e7e4"; ACT_FG = "#a8402b"; ACT_BG = "#f8e6e0"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"
e = html.escape

def act_chip():
    return (f'<span style="display:inline-block;font-size:10px;letter-spacing:.06em;font-weight:700;'
            f'color:{ACT_FG};background:{ACT_BG};border-radius:10px;padding:1px 7px;margin-right:6px">ACTION</span>')

def h2(text):
    return (f'<div style="font-size:12px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;'
            f'color:{GREEN};margin:26px 0 10px">{e(text)}</div>')

def render_html(d):
    o = []
    o.append(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#eef1ef" style="background:#eef1ef"><tr><td align="center" style="padding:16px 8px">')
    o.append(f'<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" bgcolor="#ffffff" style="width:100%;max-width:600px;background:#ffffff;border-radius:12px;font-family:{FONT};color:{INK}">')
    # header
    o.append(f'<tr><td bgcolor="{GREEN}" style="background:{GREEN};color:#ffffff;padding:20px 24px;border-radius:12px 12px 0 0">'
             f'<div style="font-size:12px;letter-spacing:.14em;text-transform:uppercase;opacity:.85">{e(d["date"])}</div>'
             f'<div style="font-size:21px;line-height:1.25;font-weight:700;margin-top:6px">{e(d["headline"])}</div></td></tr>')
    o.append('<tr><td style="padding:6px 24px 22px">')
    if d.get("banner"):
        o.append(f'<div style="background:#fff4d6;color:#6b4f00;border-radius:8px;padding:8px 12px;margin-top:16px;font-size:13px">{e(d["banner"])}</div>')
    o.append(f'<p style="font-size:16px;line-height:1.55;margin:18px 0 12px;color:{INK}">{e(d["lead"])}</p>')
    w = d.get("weather")
    if w:
        samp = ' (sample)' if w.get("sample") else ''
        o.append(f'<div style="background:#eef4f1;border-radius:10px;padding:11px 13px;font-size:14.5px;line-height:1.45;color:{SOFT}">'
                 f'<b style="color:{INK}">{e(w["advice"])}</b> <span style="color:{MUTED}">{e(w["numbers"])}{samp}</span></div>')
    if d.get("before"):
        o.append(h2("Before tomorrow"))
        o.append('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">')
        for i, b in enumerate(d["before"]):
            bt = "" if i == len(d["before"]) - 1 else "border-bottom:1px solid #edf0ee;"
            o.append(f'<tr><td width="26" valign="top" style="padding:9px 0;{bt}font-size:17px;line-height:1.3;color:#9bb0a7">&#9744;</td>'
                     f'<td valign="top" style="padding:9px 0;{bt}font-size:15px;line-height:1.4"><b>{e(b["who"])}:</b> {e(b["text"])}</td></tr>')
        o.append('</table>')
    o.append(h2("Tomorrow"))
    for p in d["people"]:
        o.append(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border:1px solid {LINE};border-radius:12px;margin:0 0 10px"><tr><td style="padding:12px 15px">'
                 f'<div style="font-size:15px;font-weight:700;margin-bottom:6px"><span style="color:{p["color"]}">&#9679;</span> {e(p["name"])}</div>')
        o.append('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">')
        for r in p["rows"]:
            chip = act_chip() if r.get("action") else ""
            o.append(f'<tr><td width="92" valign="top" style="padding:3px 8px 3px 0;font-size:14.5px;line-height:1.4;color:{MUTED};white-space:nowrap">{e(r.get("t",""))}</td>'
                     f'<td valign="top" style="padding:3px 0;font-size:14.5px;line-height:1.4">{chip}{e(r["text"])}</td></tr>')
        o.append('</table></td></tr></table>')
    if d.get("free"):
        o.append(f'<div style="border:1px dashed #cfd9d4;border-radius:12px;padding:11px 15px;font-size:14.5px;color:{SOFT};margin:0 0 10px">{e(d["free"])}</div>')
    if d.get("week"):
        o.append(h2("Week ahead"))
        o.append('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">')
        for i, k in enumerate(d["week"]):
            bt = "" if i == len(d["week"]) - 1 else "border-bottom:1px solid #edf0ee;"
            chip = act_chip() if k.get("action") else ""
            o.append(f'<tr><td width="92" valign="top" style="padding:7px 8px 7px 0;{bt}font-size:14.5px;color:{MUTED};white-space:nowrap">{e(k["d"])}</td>'
                     f'<td valign="top" style="padding:7px 0;{bt}font-size:14.5px;line-height:1.45">{chip}{e(k["text"])}</td></tr>')
        o.append('</table>')
    o.append('</td></tr>')
    o.append(f'<tr><td style="padding:12px 24px 18px;border-top:1px solid #edf0ee;font-size:12px;color:#8a988f">Family OS</td></tr>')
    o.append('</table></td></tr></table>')
    return "".join(o)

def render_text(d):
    L = []
    if d.get("banner"): L += [d["banner"], ""]
    L += [d["lead"]]
    w = d.get("weather")
    if w: L += [f'{w["advice"]} {w["numbers"]}' + (" (sample)" if w.get("sample") else "")]
    if d.get("before"):
        L += ["", "BEFORE TOMORROW"] + [f'{b["who"]}: {b["text"]}' for b in d["before"]]
    L += ["", "TOMORROW"]
    for p in d["people"]:
        parts = []
        for r in p["rows"]:
            s = (r["t"] + " " if r.get("t") else "") + r["text"]
            parts.append(("ACTION: " if r.get("action") else "") + s)
        L.append(f'{p["name"]}: ' + "; ".join(parts))
    if d.get("free"): L.append(d["free"])
    if d.get("week"):
        L += ["", "WEEK AHEAD"] + [(f'{k["d"]}: ' + ("ACTION " if k.get("action") else "") + k["text"]) for k in d["week"]]
    L += ["", "Family OS"]
    return "\n".join(L)

if __name__ == "__main__":
    data = json.load(open(sys.argv[1]))
    out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "email.html"), "w").write(render_html(data))
    open(os.path.join(out, "email.txt"), "w").write(render_text(data))
    print("ok")
