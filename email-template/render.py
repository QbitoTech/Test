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
    # plain bold text, no background or inline-block, so it survives clients that strip styling
    return f'<b style="color:{ACT_FG};letter-spacing:.04em">ACTION</b>&nbsp;&mdash;&nbsp;'

def h2(text):
    return (f'<div style="font-size:12px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;'
            f'color:{GREEN};margin:26px 0 10px">{e(text)}</div>')

def render_html(d):
    o = []
    # full-width, flat layout: minimal padding, no nested boxes, no fixed columns
    o.append(f'<div style="max-width:600px;margin:0 auto;font-family:{FONT};color:{INK};word-wrap:break-word;overflow-wrap:break-word">')
    o.append(f'<div style="border-bottom:3px solid {GREEN};padding:16px 16px 12px">'
             f'<div style="font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:{GREEN};font-weight:700">{e(d["date"])}</div>'
             f'<div style="font-size:21px;line-height:1.25;font-weight:700;margin-top:4px;color:{INK}">{e(d["headline"])}</div></div>')
    o.append('<div style="padding:4px 16px 20px">')
    if d.get("banner"):
        o.append(f'<div style="border-left:4px solid #e0b100;color:#6b4f00;padding:4px 10px;margin-top:12px;font-size:13px">{e(d["banner"])}</div>')
    o.append(f'<p style="font-size:16px;line-height:1.5;margin:14px 0 10px">{e(d["lead"])}</p>')
    w = d.get("weather")
    if w:
        samp = ' (sample)' if w.get("sample") else ''
        o.append(f'<p style="font-size:15px;line-height:1.45;margin:0;color:{SOFT}"><b>{e(w["advice"])}</b> <span style="color:{MUTED}">{e(w["numbers"])}{samp}</span></p>')
    if d.get("before"):
        o.append(h2("Before tomorrow"))
        for b in d["before"]:
            o.append(f'<div style="font-size:15px;line-height:1.45;margin:0 0 8px">&#9744;&nbsp; <b>{e(b["who"])}:</b> {e(b["text"])}</div>')
    o.append(h2("Tomorrow"))
    for p in d["people"]:
        o.append(f'<div style="border-left:4px solid {p["color"]};padding-left:10px;margin:0 0 16px">'
                 f'<div style="font-size:16px;font-weight:700;margin-bottom:3px">{e(p["name"])}</div>')
        for r in p["rows"]:
            chip = act_chip() if r.get("action") else ""
            t = f'<b style="color:{MUTED};font-weight:600">{e(r["t"].replace("–", " – "))}</b>&nbsp; ' if r.get("t") else ""
            o.append(f'<div style="font-size:15px;line-height:1.45;margin:0 0 4px">{t}{chip}{e(r["text"])}</div>')
        o.append('</div>')
    if d.get("free"):
        o.append(f'<p style="font-size:15px;color:{SOFT};margin:0 0 14px">{e(d["free"])}</p>')
    if d.get("week"):
        o.append(h2("Week ahead"))
        for k in d["week"]:
            chip = act_chip() if k.get("action") else ""
            o.append(f'<div style="font-size:15px;line-height:1.45;margin:0 0 8px"><b style="color:{MUTED};font-weight:600">{e(k["d"])}</b>&nbsp; {chip}{e(k["text"])}</div>')
    o.append('</div>')
    o.append(f'<div style="padding:10px 16px 16px;font-size:12px;color:#8a988f">Family OS</div></div>')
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
