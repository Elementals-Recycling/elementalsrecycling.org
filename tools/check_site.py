#!/usr/bin/env python3
"""Check the built site (docs/) before a push: every page, three regions, desktop and phone.
Fails on: sideways overflow, JavaScript errors, leftover {{tokens}}, or a block of another region being visible.
Needs: pip install playwright && playwright install chromium. Run from the repository root: python3 tools/check_site.py"""
import asyncio, http.server, pathlib, sys, threading
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent / "docs"; PORT = 8791
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=str(ROOT), **k)
    def translate_path(s, path):
        p = path.split("?")[0].split("#")[0]
        if p != "/" and not (ROOT / p.lstrip("/")).exists() and (ROOT / (p.lstrip("/") + ".html")).exists():
            return str(ROOT / (p.lstrip("/") + ".html"))
        return super().translate_path(path)
    def log_message(s, *a): pass
PAGES = sorted(p.stem for p in ROOT.glob("*.html") if "http-equiv=\"refresh\"" not in p.read_text())
async def main():
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
    bad = []; n = 0
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        for region in ("flanders", "denmark", "california"):
            for vp, mob in ((dict(width=1366, height=900), False), (dict(width=390, height=844), True)):
                ctx = await b.new_context(viewport=vp, is_mobile=mob, has_touch=mob)
                await ctx.add_init_script("try{localStorage.setItem('er-region','%s')}catch(e){}" % region)
                await ctx.route("**/fonts.g*/**", lambda r: r.abort())
                for pg in PAGES:
                    p = await ctx.new_page(); errs = []
                    p.on("pageerror", lambda e: errs.append(str(e)))
                    await p.goto(f"http://127.0.0.1:{PORT}/" + ("" if pg == "index" else pg), wait_until="load"); await p.wait_for_timeout(250)
                    r = await p.evaluate("""(reg)=>({ov:document.documentElement.scrollWidth-window.innerWidth,braces:document.body.innerText.includes('{{'),
                        other:[...document.querySelectorAll('.regional>[data-region]')].filter(e=>!e.dataset.region.split(' ').includes(reg)&&e.getClientRects().length>0).length})""", region)
                    n += 1
                    if r["ov"] > 0 or r["braces"] or r["other"] or errs: bad.append((pg, region, vp["width"], r, errs[:2]))
                    await p.close()
                await ctx.close()
        await b.close()
    srv.shutdown()
    if bad:
        for x in bad: print("FAIL", x)
        sys.exit(1)
    print(f"all {n} page views OK")
asyncio.run(main())
