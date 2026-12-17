"""Kjør en isolert lokal server uten å åpne brukerens bibliotek."""
import http.client
import json
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from web import server


class StudioWeb(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        data = Path(tmp.name)
        config = patch.multiple(server, DATA=data, STATE=data / "prosjekt.json")
        config.start()
        self.addCleanup(config.stop)
        http = server.ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
        self.addCleanup(http.server_close)
        self.addCleanup(http.shutdown)
        threading.Thread(target=http.serve_forever, daemon=True).start()
        self.port = http.server_port

    def post(self, url, data, status=200, **headers):
        client = http.client.HTTPConnection("127.0.0.1", self.port, timeout=30)
        self.addCleanup(client.close)
        client.request("POST", url, json.dumps(data), {"X-Studio": "1", **headers})
        response = client.getresponse()
        self.assertEqual(response.status, status)
        return response.read()

    def test_fremmed_side(self):
        self.post("/state", {"rev": 0}, 403, Origin="https://example.org")
        self.post("/state", {"rev": 0}, 403, Host="example.org")
        self.assertEqual(server.state(), {"rev": 0})

    def test_to_faner(self):
        self.post("/state", {"rev": 0, "songs": ["Øya"]})
        self.post("/state", {"rev": 0, "songs": []}, 409)
        self.assertEqual(server.state()["songs"], ["Øya"])

    def test_melodi(self):
        self.assertTrue(self.post("/melodi", {"bpm": 90, "notes": "60 - ."}).startswith(b"RIFF"))
        self.post("/melodi", {"bpm": 0, "notes": "60"}, 400)
