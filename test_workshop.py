"""Smoke test using only synthetic data and a loopback server."""
import json
from pathlib import Path
import tempfile
import threading
import unittest
from urllib.request import Request, urlopen

import app


class TestWorkshop(unittest.TestCase):
    def test_faq_to_resolved_callback(self):
        token = "workshop-local-test-value"
        with tempfile.TemporaryDirectory() as tmp:
            with app.make_server(0, Path(tmp) / "test.sqlite3", token, synthetic=True) as srv:
                worker = threading.Thread(target=srv.serve_forever, daemon=True)
                worker.start()
                base = f"http://127.0.0.1:{srv.server_port}"

                def request(path, data=None, authorized=False):
                    headers = {"Content-Type": "application/json"}
                    if authorized:
                        headers["Authorization"] = "Bearer " + token
                    payload = None if data is None else json.dumps(data).encode()
                    with urlopen(Request(base + path, data=payload, headers=headers), timeout=3) as res:
                        return json.load(res)

                try:
                    with urlopen(base, timeout=3) as res:
                        self.assertIn(b"Operator access", res.read())
                    self.assertEqual(request("/api/actions/call", {"utterance": "What are your hours?"})["route"], "hours")
                    result = request("/api/actions/call", {"utterance": "I need a person to call me back",
                                                          "name": "Casey Demo", "callback": "602-555-0100"})
                    dash = request("/api/dashboard", authorized=True)
                    self.assertEqual(dash["intake"][0]["status"], "pending")
                    resolved = request("/api/actions/resolve", {"id": result["reference"]}, authorized=True)
                    self.assertEqual(resolved["status"], "resolved")
                finally:
                    srv.shutdown()
                    worker.join()
