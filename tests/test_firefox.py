#!/usr/bin/env python3
"""python tests/test_firefox.py FIREFOX: draws every emoji and flag in Firefox, with dist/web/ and with the whole font.

Firefox takes the file for each character by itself, where Chrome tries whole files, so joined emojis can come apart.
"""
import functools
import json
import subprocess
import sys
import tempfile
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import emoji  # noqa: E402

PAGE = """<!DOCTYPE html><meta charset="utf-8"><link rel="stylesheet" href="/web/flags-revamp.css">
<style>@font-face{font-family:Whole;src:url(/FlagsRevamp.woff2)}</style><body><script>
const send = x => fetch('/result', {method: 'POST', body: JSON.stringify(x)});
(async () => {
  const texts = await (await fetch('/texts')).json(), S = 40, c = document.createElement('canvas');
  c.width = 4 * S; c.height = 2 * S; const x = c.getContext('2d', {willReadFrequently: true});
  for (const f of ['Flags Revamp', 'Whole']) {
    const d = document.createElement('div'); d.style.fontFamily = `"${f}"`;
    for (const t of texts) { const s = document.createElement('span'); s.textContent = t; d.append(s, ' ') }
    document.body.append(d); d.getBoundingClientRect();
  }
  await document.fonts.ready;
  const draw = (t, f) => { x.fillStyle = '#fff'; x.fillRect(0, 0, 999, 999); x.fillStyle = '#000'; x.font = `${S}px "${f}"`;
    x.fillText(t, 4, S * 1.4); return [x.measureText(t).width, x.getImageData(0, 0, c.width, c.height).data] };
  const wrong = [];
  for (const t of texts) {
    const [w, a] = draw(t, 'Flags Revamp'), [v, b] = draw(t, 'Whole'); let most = 0;
    for (let i = 0; i < a.length; i++) most = Math.max(most, Math.abs(a[i] - b[i]));
    if (Math.abs(w - v) > .1 || most > 40) wrong.push([t, w, v, most]);
  }
  await send({agent: navigator.userAgent, count: texts.length, wrong});
})().catch(e => send({error: String(e)}));
</script>"""


def texts():
    """All emojis, with their skin tones, and the flags."""
    full = [s for s, *_ in emoji.listed()] + [t[0] for t in emoji.tones().values()]
    items = (ROOT / "dist/picker.js").read_text("utf-8").splitlines()
    flags = [json.loads(line.rstrip(","))[0] for line in items if line.startswith('["')]
    return list(dict.fromkeys([*("".join(map(chr, s)) for s in full), *flags]))


def main(firefox):
    words = texts()
    done, result = threading.Event(), {}

    class Handler(SimpleHTTPRequestHandler):
        def answer(self, body, kind):
            self.send_response(200)
            self.send_header("Content-Type", kind)
            self.end_headers()
            self.wfile.write(body.encode())

        def do_GET(self):
            if self.path == "/page":
                self.answer(PAGE, "text/html")
            elif self.path == "/texts":
                self.answer(json.dumps(words), "application/json")
            else:
                super().do_GET()

        def do_POST(self):
            result.update(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
            self.answer("", "text/plain")
            done.set()

        def log_message(self, *_):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Handler, directory=ROOT / "dist"))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        browser = subprocess.Popen([firefox, "--headless", "--no-remote", "--profile", profile,
                                    f"http://127.0.0.1:{server.server_port}/page"], stderr=subprocess.DEVNULL)
        try:
            assert done.wait(110), "no answer from Firefox"
        finally:
            browser.terminate()
            browser.wait(20)
    assert "error" not in result, result
    print(result["agent"], result["count"], "drawn")
    for text, width, whole, most in result["wrong"]:
        print("different:", text, *(f"{ord(c):X}" for c in text), round(width), round(whole), most)
    assert result["count"] > 4000 and not result["wrong"], len(result["wrong"])
    print("ok")


if __name__ == "__main__":
    main(sys.argv[1])
