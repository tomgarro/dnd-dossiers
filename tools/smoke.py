"""Smoke test on the 4 standard devices (standard #1 and #19). Run: python tools/smoke.py [folder]
Opens index.html like your phone (Chrome), Odi's iPhone (Safari/WebKit), the tablet (1280x800 landscape)
and the PC (1440x900). Fails on JavaScript errors or sideways scrolling. Screenshots go to smoke/."""
import functools
import http.server
import os
import sys
import threading

from playwright.sync_api import sync_playwright

DEVICES = [
    ("phone", "chromium", {"viewport": {"width": 412, "height": 915}, "device_scale_factor": 2.6, "is_mobile": True, "has_touch": True}),
    ("iphone", "webkit", {"viewport": {"width": 390, "height": 844}, "device_scale_factor": 3, "is_mobile": True, "has_touch": True}),
    ("tablet", "chromium", {"viewport": {"width": 1280, "height": 800}, "device_scale_factor": 1, "has_touch": True}),
    ("pc", "chromium", {"viewport": {"width": 1440, "height": 900}}),
]


def main(root):
    root = os.path.abspath(root)
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    h = functools.partial(Quiet, directory=root)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h)
    srv.handle_error = lambda *a: None
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = "http://127.0.0.1:%d/" % srv.server_port
    os.makedirs(os.path.join(root, "smoke"), exist_ok=True)
    bad = 0
    with sync_playwright() as p:
        for name, engine, opts in DEVICES:
            try:
                b = getattr(p, engine).launch()
            except Exception as e:  # engine not installed on this machine
                print("  skip %-7s (%s not installed)" % (name, engine))
                continue
            ctx = b.new_context(**opts)
            pg = ctx.new_page()
            errors = []
            pg.on("pageerror", lambda e: errors.append(str(e)))
            pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            pg.goto(url, wait_until="load")
            pg.wait_for_timeout(1500)
            wide = pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
            pg.screenshot(path=os.path.join(root, "smoke", name + ".png"))
            ok = not errors and wide <= 1
            bad += not ok
            print("  %s %-7s %s%s" % ("ok  " if ok else "FAIL", name, "; ".join(errors)[:200], (" sideways scroll %dpx" % wide) if wide > 1 else ""))
            b.close()
    srv.shutdown()
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
