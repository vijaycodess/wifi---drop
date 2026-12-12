"""
WiFi Drop - tiny LAN file server (Python 3 standard library only, no installs).

Run:  python server.py
Then open the printed address on any device on the same WiFi
(phones, tablets, other PCs) in a browser.
"""
import http.server
import json
import os
import re
import socket
import urllib.parse

PORT = 8000
MAX_UPLOAD = 5 * 1024 * 1024 * 1024  # 5 GB per file

BASE = os.path.dirname(os.path.abspath(__file__))
UPLOAD_DIR = os.path.join(BASE, "received")
os.makedirs(UPLOAD_DIR, exist_ok=True)


def safe_name(name):
    name = os.path.basename(name)
    name = re.sub(r"[^A-Za-z0-9._ \-()]", "_", name).strip()
    return name or "file"


def lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


class Handler(http.server.BaseHTTPRequestHandler):
    def _send_bytes(self, body, ctype, status=200, extra=None):
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def _send_json(self, obj, status=200):
        self._send_bytes(json.dumps(obj).encode("utf-8"),
                         "application/json", status)

    def do_GET(self):
        path = urllib.parse.urlparse(self.path).path

        if path == "/":
            with open(os.path.join(BASE, "index.html"), "rb") as f:
                self._send_bytes(f.read(), "text/html; charset=utf-8")
            return

        if path == "/files":
            items = []
            for n in sorted(os.listdir(UPLOAD_DIR)):
                full = os.path.join(UPLOAD_DIR, n)
                if os.path.isfile(full):
                    items.append({"name": n, "size": os.path.getsize(full)})
            self._send_json(items)
            return

        if path.startswith("/download/"):
            name = safe_name(urllib.parse.unquote(path[len("/download/"):]))
            full = os.path.join(UPLOAD_DIR, name)
            if os.path.isfile(full):
                # Stream in chunks so large files don't load into RAM
                size = os.path.getsize(full)
                self.send_response(200)
                self.send_header("Content-Type", "application/octet-stream")
                self.send_header("Content-Length", str(size))
                self.send_header("Content-Disposition",
                                 f'attachment; filename="{name}"')
                self.end_headers()
                with open(full, "rb") as f:
                    while True:
                        chunk = f.read(1024 * 1024)
                        if not chunk:
                            break
                        self.wfile.write(chunk)
                return

        self.send_error(404)

    def do_POST(self):
        path = urllib.parse.urlparse(self.path).path
        if path != "/upload":
            self.send_error(404)
            return

        length = int(self.headers.get("Content-Length", 0))
        if length <= 0 or length > MAX_UPLOAD:
            self.send_error(413)
            return

        name = safe_name(urllib.parse.unquote(
            self.headers.get("X-Filename", "file")))

        # Avoid overwriting: "photo.jpg" -> "photo (1).jpg" ...
        base, ext = os.path.splitext(name)
        target = os.path.join(UPLOAD_DIR, name)
        i = 1
        while os.path.exists(target):
            target = os.path.join(UPLOAD_DIR, f"{base} ({i}){ext}")
            i += 1

        remaining = length
        ok = True
        with open(target, "wb") as f:
            while remaining > 0:
                chunk = self.rfile.read(min(1024 * 1024, remaining))
                if not chunk:
                    ok = False
                    break
                f.write(chunk)
                remaining -= len(chunk)

        if not ok:
            os.remove(target)
            self.send_error(400, "Upload interrupted")
            return

        self._send_json({"ok": True, "name": os.path.basename(target)})

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args))


if __name__ == "__main__":
    server = http.server.ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    print("WiFi Drop is running.")
    print(f"On this PC:        http://localhost:{PORT}")
    print(f"On phones/others:  http://{lan_ip()}:{PORT}")
    print("Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
