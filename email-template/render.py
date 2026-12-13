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
    return (f'<h3 style="font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:{GREEN};'
            f'margin:22px 0 6px">{e(text)}</h3>')

def li(inner):
    return f'<li style="margin:0 0 6px">{inner}</li>'

def render_html(d):
    """Only basic elements (p, h2, h3, ul/li, b, span): these survive Spark, Gmail and Apple Mail editors."""
    o = []
    o.append(f'<p style="margin:0;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:{GREEN}"><b>{e(d["date"])}</b></p>')
    o.append(f'<h2 style="margin:2px 0 10px;font-size:21px;line-height:1.25;color:{INK}">{e(d["headline"])}</h2>')
    if d.get("banner"):
        o.append(f'<p style="margin:0 0 10px;font-size:13px;color:#8a6d00"><i>{e(d["banner"])}</i></p>')
    o.append(f'<p style="margin:0 0 10px;font-size:16px;line-height:1.5">{e(d["lead"])}</p>')
    w = d.get("weather")
    if w:
        samp = ' (sample)' if w.get("sample") else ''
        o.append(f'<p style="margin:0 0 4px;font-size:15px;line-height:1.45"><b>{e(w["advice"])}</b> <span style="color:{MUTED}">{e(w["numbers"])}{samp}</span></p>')
    if d.get("before"):
        o.append(h2("Before tomorrow"))
        o.append('<ul style="list-style:none;margin:0;padding:0">' + "".join(
            li(f'&#9744; <b>{e(b["who"])}:</b> {e(b["text"])}') for b in d["before"]) + '</ul>')
    o.append(h2("Tomorrow"))
    for p in d["people"]:
        o.append(f'<p style="margin:12px 0 3px;font-size:16px"><span style="color:{p["color"]}">&#9679;</span> <b>{e(p["name"])}</b></p>')
        rows = []
        for r in p["rows"]:
            chip = act_chip() if r.get("action") else ""
            t = f'<b style="color:{MUTED}">{e(r["t"].replace("–", " – "))}</b> ' if r.get("t") else ""
            rows.append(li(f'{t}{chip}{e(r["text"])}'))
        o.append('<ul style="margin:0;padding-left:20px;font-size:15px;line-height:1.45">' + "".join(rows) + '</ul>')
    if d.get("free"):
        o.append(f'<p style="margin:12px 0 0;font-size:15px">{e(d["free"])}</p>')
    if d.get("week"):
        o.append(h2("Week ahead"))
        rows = []
        for k in d["week"]:
            chip = act_chip() if k.get("action") else ""
            rows.append(li(f'<b style="color:{MUTED}">{e(k["d"])}</b> {chip}{e(k["text"])}'))
        o.append('<ul style="margin:0;padding-left:20px;font-size:15px;line-height:1.45">' + "".join(rows) + '</ul>')
    o.append(f'<p style="margin:20px 0 0;font-size:12px;color:#8a988f">Family OS</p>')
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
