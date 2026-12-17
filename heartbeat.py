"""A Hydrogen add-on using only Python's standard library."""
import json
import logging
import os
import time
from http.client import HTTPException
from urllib.request import urlopen


def read_uptime(base_url):
    """Treat errors and malformed health responses as unavailable."""
    try:
        with urlopen(base_url.rstrip("/") + "/api/health", timeout=5) as response:
            data = json.loads(response.read(8192))
        if isinstance(data, dict) and data.get("ok") is True:
            uptime = data.get("uptime_s")
            if type(uptime) is int and uptime >= 0:
                return uptime
    except (OSError, HTTPException, ValueError):
        pass
    return None


def monitor(base_url):
    previous = None
    first = True
    while True:
        uptime = read_uptime(base_url)
        if first or (previous is None) != (uptime is None):
            logging.info("Hydrogen is %s", "offline" if uptime is None else "online")
        elif uptime is not None and uptime < previous:
            logging.info("Hydrogen restarted")
        first = False
        previous = uptime
        time.sleep(60)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    try:
        monitor(os.environ.get("HEARTBEAT_URL", "http://127.0.0.1:8123"))
    except KeyboardInterrupt:
        pass
