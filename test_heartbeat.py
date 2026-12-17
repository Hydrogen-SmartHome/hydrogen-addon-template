import json
import unittest
from pathlib import Path
from unittest.mock import patch

import heartbeat


class HeartbeatTests(unittest.TestCase):
    def test_manifest(self):
        manifest = json.loads(Path(__file__).with_name("addon.json").read_text())
        self.assertEqual(manifest["args"], ["heartbeat.py"])
        self.assertEqual(manifest["fields"][0]["key"], "HEARTBEAT_URL")

    @patch("heartbeat.urlopen")
    def test_health(self, fetch):
        body = fetch.return_value.__enter__.return_value.read
        body.return_value = b'{"ok":true,"uptime_s":0}'
        self.assertEqual(heartbeat.read_uptime("https://example.org/h2/"), 0)
        fetch.assert_called_once_with("https://example.org/h2/api/health", timeout=5)
        for payload in (b"[]", b"bad", b'{"ok":true,"uptime_s":false}'):
            body.return_value = payload
            self.assertIsNone(heartbeat.read_uptime("https://example.org"))
        fetch.side_effect = TimeoutError()
        self.assertIsNone(heartbeat.read_uptime("https://example.org"))

    @patch("heartbeat.time.sleep")
    @patch("heartbeat.read_uptime", side_effect=[2, 62, 1, None, None, 10])
    def test_transitions(self, read, sleep):
        with self.assertLogs(level="INFO") as logs, self.assertRaises(StopIteration):
            heartbeat.monitor("http://localhost")
        self.assertEqual([r.getMessage() for r in logs.records], [
            "Hydrogen is online", "Hydrogen restarted",
            "Hydrogen is offline", "Hydrogen is online"
        ])


if __name__ == "__main__":
    unittest.main()
