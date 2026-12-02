"""Katungo carousel system, rendered with headless Chromium: mint ground, Forest Teal badge carrying the official
white wordmark, Poppins headlines with one Lora italic emphasis word, white cards, teal contrast slide. 1080 x 1350."""
import sys, html, re
from pathlib import Path
from playwright.sync_api import sync_playwright
A = Path("/home/user/katungo_bots/app/reels/assets"); F = A / "fonts"
OUT = Path("/home/user/Edward/katungo-social/december")
CH = "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"
TEAL, MINT, MINTBG = "#0F4C3A", "#2FD79A", "#EAF7F1"

def em(t):  # *word* -> Lora italic teal emphasis
    return re.sub(r"\*([^*]+)\*", r'<em>\1</em>', html.escape(t, quote=False).replace("/", "<br>"))

CSS = f"""
@font-face{{font-family:'Poppins';font-weight:400;src:url({(F/'Poppins_wght_400.ttf').as_uri()})}}
@font-face{{font-family:'Poppins';font-weight:600;src:url({(F/'Poppins_wght_600.ttf').as_uri()})}}
@font-face{{font-family:'Poppins';font-weight:700;src:url({(F/'Poppins-Bold.ttf').as_uri()})}}
@font-face{{font-family:'Lora';font-style:italic;font-weight:600;src:url({(F/'Lora_ital_wght_1_600.ttf').as_uri()})}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{background:#888}}
.slide{{position:relative;width:1080px;height:1350px;overflow:hidden;background:{MINTBG};font-family:'Poppins',sans-serif;color:#2B2B2B;margin-bottom:20px}}
.slide.dark{{background:{TEAL};color:#fff}}
.badge{{position:absolute;left:72px;top:64px;height:92px;padding:0 28px 0 22px;border-radius:46px;background:{TEAL};display:flex;align-items:center;gap:12px;z-index:5}}
.badge img.i{{width:60px;height:60px}} .badge img.w{{width:187px;height:60px}}
.dark .badge{{background:rgba(255,255,255,.1);border:2px solid rgba(47,215,154,.5)}}
.pill{{position:absolute;left:72px;top:212px;background:{TEAL};color:#fff;font-weight:700;font-size:26px;letter-spacing:.14em;text-transform:uppercase;padding:14px 28px;border-radius:999px}}
.dark .pill{{background:{MINT};color:{TEAL}}}
.h{{position:absolute;left:72px;right:72px;font-weight:700;color:{TEAL};line-height:1.08;letter-spacing:-.01em}}
.dark .h{{color:#fff}}
.h em{{font-family:'Lora',serif;font-style:italic;font-weight:600;color:#14805D}} .dark .h em{{color:{MINT}}}
.sub{{position:absolute;left:72px;right:110px;font-size:42px;line-height:1.38;color:#3D3D3D;font-weight:400}}
.dark .sub{{color:#CFEFE2}}
.num{{position:absolute;right:72px;bottom:64px;font-weight:600;font-size:28px;color:{TEAL};letter-spacing:.08em}} .dark .num{{color:{MINT}}}
.swipe{{position:absolute;left:72px;bottom:64px;font-weight:600;font-size:28px;color:{TEAL};letter-spacing:.08em;text-transform:uppercase}}
.big{{position:absolute;left:60px;top:300px;font-family:'Lora',serif;font-style:italic;font-weight:600;font-size:330px;line-height:1;color:{MINT};opacity:.9}}
.card{{position:absolute;left:72px;right:72px;background:#fff;border-radius:30px;padding:46px 50px;box-shadow:0 14px 36px rgba(15,76,58,.12)}}
.kick{{display:inline-block;background:{MINT};color:{TEAL};font-weight:700;font-size:24px;letter-spacing:.14em;text-transform:uppercase;padding:10px 22px;border-radius:999px;margin-bottom:26px}}
.card p{{font-size:46px;line-height:1.4;color:#2B2B2B}} .card p b{{color:{TEAL};font-weight:600}}
.cta{{position:absolute;left:72px;right:72px;background:{MINT};color:{TEAL};border-radius:999px;font-weight:700;text-align:center;font-size:42px;padding:34px 20px}}
.dark .card{{background:#fff}}
.photo{{position:absolute;inset:0;background-size:cover;background-position:50% 15%}}
.fade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(9,52,40,0) 0%,rgba(9,52,40,0) 38%,rgba(9,52,40,.82) 62%,rgba(9,52,40,.96) 82%,#093428 100%)}}
.eyebrow{{position:absolute;left:72px;display:flex;align-items:center;gap:20px;color:#BFF3DD;font-weight:600;font-size:28px;letter-spacing:.28em;text-transform:uppercase}}
.eyebrow i{{display:block;width:64px;height:8px;border-radius:4px;background:{MINT}}}
.ph{{position:absolute;left:72px;right:72px;font-weight:700;color:#fff;line-height:1.1}} .ph b{{color:{MINT}}}
.tint{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(9,52,40,.55) 0%,rgba(9,52,40,0) 30%)}}
"""
BADGE = f'<div class="badge"><img class="i" src="{(A/"logo_icon.png").as_uri()}"><img class="w" src="{(A/"logo_word.png").as_uri()}"></div>'

def slide(kind, i, n, **k):
    num = f'<div class="num">{i} / {n}</div>' if n > 1 else ""
    if kind == "cover":
        return f'<div class="slide">{BADGE}<div class="pill">{html.escape(k["pill"])}</div><div class="h" style="top:330px;font-size:{k.get("size",104)}px">{em(k["h"])}</div><div class="sub" style="top:{k.get("sy",960)}px">{em(k.get("sub",""))}</div><div class="swipe">Swipe →</div>{num}</div>'
    if kind == "point":
        return f'<div class="slide">{BADGE}<div class="big">{k["no"]}</div><div class="h" style="top:600px;font-size:{k.get("size",78)}px">{em(k["h"])}</div><div class="sub" style="top:{k.get("sy",900)}px">{em(k["sub"])}</div>{num}</div>'
    if kind == "card":
        extra = f'<div class="cta" style="bottom:150px">{html.escape(k["cta"])}</div>' if k.get("cta") else ""
        top = k.get("top", 300)
        return f'<div class="slide">{BADGE}<div class="pill">{html.escape(k["pill"])}</div><div class="h" style="top:{top-20}px;font-size:60px;display:none"></div><div class="card" style="top:{top+30}px"><span class="kick">{html.escape(k["kick"])}</span><p>{k["body"]}</p></div>{extra}{num}</div>'
    if kind == "photo":
        return f'<div class="slide dark"><div class="photo" style="background-image:url({k["img"]})"></div><div class="tint"></div><div class="fade"></div>{BADGE}<div class="eyebrow" style="top:760px"><i></i>{html.escape(k["eyebrow"])}</div><div class="ph" style="top:830px;font-size:{k.get("size",86)}px">{em(k["h"]).replace("<em>","<b>").replace("</em>","</b>")}</div>{num}</div>'
    if kind == "cta":
        return f'<div class="slide dark">{BADGE}<div class="pill">{html.escape(k["pill"])}</div><div class="h" style="top:330px;font-size:{k.get("size",96)}px">{em(k["h"])}</div><div class="sub" style="top:{k.get("sy",760)}px">{em(k["sub"])}</div><div class="cta" style="bottom:150px">{html.escape(k["cta"])}</div>{num}</div>'
    if kind == "single_text":
        return f'<div class="slide">{BADGE}<div class="pill">{html.escape(k["pill"])}</div><div class="h" style="top:330px;font-size:{k.get("size",96)}px">{em(k["h"])}</div><div class="sub" style="top:{k.get("sy",900)}px">{em(k.get("sub",""))}</div></div>'
    if kind == "single_list":
        rows = "".join(f'<div class="card" style="top:{k.get("ly",640)+j*k.get("step",150)}px;padding:30px 44px;display:flex;align-items:center;gap:30px"><span class="kick" style="margin:0">{j+1}</span><p style="font-size:40px;line-height:1.25">{t}</p></div>' for j, t in enumerate(k["items"]))
        return f'<div class="slide">{BADGE}<div class="pill">{html.escape(k["pill"])}</div><div class="h" style="top:300px;font-size:{k.get("size",76)}px">{em(k["h"])}</div>{rows}</div>'
    if kind == "wa":
        return f'<div class="slide dark" style="height:1920px">{BADGE}<div class="pill">{html.escape(k["pill"])}</div><div class="h" style="top:420px;font-size:116px">{em(k["h"])}</div><div class="sub" style="top:1060px;font-size:50px">{em(k["sub"])}</div><div class="cta" style="bottom:210px;font-size:50px">{html.escape(k["cta"])}</div></div>'
    if kind == "single_tall":
        return f'<div class="slide dark" style="height:1920px"><div class="photo" style="background-image:url({k["img"]})"></div><div class="tint"></div><div class="fade" style="background:linear-gradient(180deg,rgba(9,52,40,0) 0%,rgba(9,52,40,0) 45%,rgba(9,52,40,.85) 66%,#093428 88%)"></div>{BADGE}<div class="eyebrow" style="top:1190px"><i></i>{html.escape(k["eyebrow"])}</div><div class="ph" style="top:1260px;font-size:{k.get("size",100)}px">{em(k["h"]).replace("<em>","<b>").replace("</em>","</b>")}</div><div class="cta" style="bottom:140px;font-size:46px">{html.escape(k["cta"])}</div></div>'
    if kind == "single":
        return f'<div class="slide dark" id="single"><div class="photo" style="background-image:url({k["img"]})"></div><div class="tint"></div><div class="fade"></div>{BADGE}<div class="eyebrow" style="top:780px"><i></i>{html.escape(k["eyebrow"])}</div><div class="ph" style="top:850px;font-size:{k.get("size",92)}px">{em(k["h"]).replace("<em>","<b>").replace("</em>","</b>")}</div></div>'

def render(name, slides):
    page = f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{''.join(slides)}</body></html>"
    d = OUT / name; d.mkdir(parents=True, exist_ok=True); (d / "carousel.html").write_text(page)
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=CH, args=["--allow-file-access-from-files"])
        p = b.new_page(viewport={"width": 1200, "height": 1500}); p.goto((d / "carousel.html").as_uri()); p.evaluate("document.fonts.ready")
        p.wait_for_timeout(600)
        for i, el in enumerate(p.locator(".slide").all(), 1):
            el.screenshot(path=str(d / f"slide{i}.png"))
        b.close()
    print(name, len(slides), "slides")
