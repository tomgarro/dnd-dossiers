"""Checks that a real app updates itself (standard #3). Usage: python check_app_update.py path/to/app [wait-for-text]
Serves the folder like GitHub Pages (10-minute cache), opens it, then "publishes" a new version on the server
(the version in index.html and app.json is swapped on the fly) and waits for the app to reload into it alone."""
import functools
import http.server
import json
import os
import sys
import threading

from playwright.sync_api import sync_playwright

root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
wait_text = sys.argv[2] if len(sys.argv) > 2 else None
current = json.load(open(os.path.join(root, "app.json"), encoding="utf-8"))["version"]
state = {"new": None}


class Pages(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send_head(self):
        path = self.translate_path(self.path)
        if os.path.isdir(path):
            path = os.path.join(path, "index.html")
        if state["new"] and os.path.basename(path) in ("index.html", "app.json") and os.path.exists(path):
            body = open(path, "rb").read().decode("utf-8").replace('"%s"' % current, '"%s"' % state["new"]).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json" if path.endswith(".json") else "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "max-age=600")
            self.send_header("ETag", '"%s-%s"' % (state["new"], os.path.basename(path)))
            self.end_headers()
            import io
            return io.BytesIO(body)
        return super().send_head()

    def end_headers(self):
        if "Cache-Control" not in "".join(str(h) for h in getattr(self, "_headers_buffer", [])):
            self.send_header("Cache-Control", "max-age=600")
        super().end_headers()


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Pages, directory=root))
srv.handle_error = lambda *a: None
threading.Thread(target=srv.serve_forever, daemon=True).start()
url = "http://127.0.0.1:%d/" % srv.server_port
ok = True


def check(name, cond, extra=""):
    global ok
    ok = ok and bool(cond)
    print(("  ok   " if cond else "  FAIL ") + name + ("  " + extra if extra and not cond else ""))


with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(bypass_csp=True)   # lets the test read the page; the app's CSP is not the subject here
    pg = ctx.new_page()
    errors = []
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.route("**/*", lambda r: r.abort() if "workers.dev" in r.request.url or "googleapis" in r.request.url or "gstatic" in r.request.url or "firestore" in r.request.url else r.continue_())
    pg.goto(url)
    if wait_text:
        pg.wait_for_selector("text=" + wait_text, timeout=15000)
    pg.wait_for_function("window.TomUpdate", timeout=10000)
    check("page and app.json say the same version (%s)" % current, pg.evaluate("TomUpdate.version") == current)
    pg.wait_for_timeout(2000)
    state["new"] = "99.0.0"
    pg.evaluate("window.__old = 1; TomUpdate.check()")
    try:
        pg.wait_for_function("window.TomUpdate && TomUpdate.version === '99.0.0'", timeout=20000)
        updated = True
    except Exception:
        updated = False
    check("reloads by itself into the new version, no taps", updated)
    if updated:
        pg.wait_for_timeout(500)
        check("shows the update chip", pg.locator("[role=status]", has_text="99.0.0").count() >= 1)
    check("no JavaScript errors", not errors, "; ".join(errors)[:300])
    b.close()
srv.shutdown()
sys.exit(0 if ok else 1)
