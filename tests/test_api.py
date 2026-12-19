import http.client
import json
import runpy
import threading
import unittest
from http.server import HTTPServer


class TestApi(unittest.TestCase):
    def test_api(self):
        handler = runpy.run_path("app/__main__.py")["Handler"]
        with HTTPServer(("127.0.0.1", 0), handler) as server:
            worker = threading.Thread(target=server.serve_forever)
            worker.start()
            try:
                for path, code in [
                    ("/health", 200),
                    ("/speed?x=1", 200),
                    ("/speed?x=nan", 400),
                    ("/missing", 404),
                ]:
                    client = http.client.HTTPConnection(*server.server_address, timeout=3)
                    client.request("GET", path)
                    response = client.getresponse()
                    self.assertEqual(response.status, code)
                    if path == "/speed?x=1":
                        self.assertEqual(json.load(response)["speed"], 0)
                    client.close()
            finally:
                server.shutdown()
                worker.join()
