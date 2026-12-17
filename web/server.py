"""Privat studio på loopback. Ingen eksterne tjenester."""
import json
import os
import re
import subprocess
import sys
import tempfile
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock

WEB = Path(__file__).resolve().parent
ROOT = WEB.parent
sys.path.insert(0, str(ROOT / "eval"))
import studio

DATA = ROOT / ".studio" / "web"
LOCK = Lock()
STATE = DATA / "prosjekt.json"


def state():
    return json.loads(STATE.read_text(encoding="utf8")) if STATE.exists() else {"rev": 0}


def audio(raw):
    key = uuid.uuid4().hex
    with tempfile.TemporaryDirectory(dir=DATA) as tmp:
        source = Path(tmp) / "original"
        source.write_bytes(raw)
        subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-protocol_whitelist", "file",
                        "-format_whitelist", "mp3,wav,flac,ogg,mov,mp4,m4a,3gp,3g2,mj2,matroska,webm",
                        "-i", str(source), "-t", "0.1", "-f", "null", "-"], check=True, timeout=15)
        metrics = studio.analyser(source)
        target = Path(tmp) / "mix.ogg"
        subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-protocol_whitelist",
                        "file", "-format_whitelist", "mp3,wav,flac,ogg,mov,mp4,m4a,3gp,3g2,mj2,matroska,webm",
                        "-i", str(source), "-vn", "-t", "600", "-af",
                        "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000",
                        "-c:a", "libopus", str(target)], check=True, timeout=180)
        target.replace(DATA / (key + ".ogg"))
    return {"key": key, **metrics}


class Handler(BaseHTTPRequestHandler):
    def reply(self, data, mime="application/json", status=200):
        if not isinstance(data, bytes):
            data = json.dumps(data, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", mime)
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'; media-src 'self' blob:; style-src 'self' 'unsafe-inline'; frame-ancestors 'none'")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def allowed(self):
        host = f"127.0.0.1:{self.server.server_port}"
        return (self.headers.get("Host") == host and
                self.headers.get("Origin", "http://" + host) == "http://" + host and
                self.headers.get("Sec-Fetch-Site", "none") in ("same-origin", "none"))

    def do_GET(self):
        if not self.allowed():
            return self.reply({}, status=403)
        files = {"/": "text/html; charset=utf-8", "/app.js": "text/javascript", "/style.css": "text/css"}
        if self.path in files:
            return self.reply((WEB / (self.path[1:] or "index.html")).read_bytes(), files[self.path])
        if self.path == "/state":
            return self.reply(state())
        if re.fullmatch(r"/[0-9a-f]{32}.ogg", self.path) and (DATA / self.path[1:]).exists():
            return self.reply((DATA / self.path[1:]).read_bytes(), "audio/ogg")
        self.reply({}, status=404)

    def do_POST(self):
        if not self.allowed() or self.headers.get("X-Studio") != "1":
            return self.reply({}, status=403)
        try:
            size = int(self.headers["Content-Length"])
            if not 0 < size <= (100 if self.path == "/audio" else 8) * 1024**2:
                return self.reply({"error": "Ugyldig filstørrelse"}, status=413)
            body = self.rfile.read(size)
            if self.path == "/audio":
                return self.reply(audio(body))
            data = json.loads(body)
            if self.path == "/state":
                with LOCK:
                    if state()["rev"] != data["rev"]:
                        return self.reply({"error": "Endret i en annen fane. Kopier arbeidet og last inn på nytt."}, status=409)
                    data["rev"] += 1
                    tmp = STATE.with_suffix(".tmp")
                    tmp.write_text(json.dumps(data, ensure_ascii=False), encoding="utf8")
                    os.replace(tmp, STATE)
                return self.reply(data)
            with tempfile.TemporaryDirectory() as tmp:
                if self.path == "/melodi":
                    out = Path(tmp) / "motiv.wav"
                    studio.melodi(int(data["bpm"]), data["notes"].split(), out)
                    return self.reply(out.read_bytes(), "audio/wav")
                if self.path == "/rim":
                    song = Path(tmp) / "tekst.txt"
                    song.write_text(data["text"], encoding="utf8")
                    result = subprocess.check_output([sys.executable, str(ROOT / "dicts/rim-bm"),
                              "--tekst", str(song), "--profil", data["profile"], "--sjekk", "--json"], timeout=60)
                    return self.reply(result)
            self.reply({}, status=404)
        except (ValueError, KeyError, TypeError, OSError, ImportError, subprocess.SubprocessError) as exc:
            self.reply({"error": str(exc) if isinstance(exc, (ValueError, ImportError)) else "Kunne ikke behandle filen. Sjekk format og avhengigheter."}, status=400)


if __name__ == "__main__":
    DATA.mkdir(parents=True, exist_ok=True)
    server = ThreadingHTTPServer(("127.0.0.1", int(os.getenv("STUDIO_PORT", "8765"))), Handler)
    print(f"http://127.0.0.1:{server.server_port}", flush=True)
    server.serve_forever()
