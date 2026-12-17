<div align="center">
<img src="https://raw.githubusercontent.com/Hydrogen-SmartHome/hydrogen-home/main/web/static/assets/hydrogen-180.png" width="72" alt="Hydrogen">
<h1>Hydrogen add-on template</h1>

Build a Python 3.9+ add-on with the standard library.

[Use this template](https://github.com/Hydrogen-SmartHome/hydrogen-addon-template/generate) &nbsp; | &nbsp; [Manifest](addon.json) &nbsp; | &nbsp; [Heartbeat source](heartbeat.py)

</div>

| When | What the example logs |
| --- | --- |
| First check | Whether the server responds |
| Availability changes | Online or offline |
| Uptime decreases | A possible restart |

This example checks Hydrogen's public `GET /api/health` endpoint every minute. It logs the initial status, changes in availability and decreases in server uptime. A restart can go undetected if the new uptime already exceeds the previous sample.

## Try it locally

Run these commands from this repository. Tests use mock responses and run offline.

```sh
python3 -m unittest -v
python3 heartbeat.py
```

With a local Hydrogen server on port 8123 the first line should say "Hydrogen is online". Press Ctrl+C to stop.

## Install in Hydrogen

1. Make sure `python3` is on the Hydrogen service's PATH.
2. Create a folder such as `integrations/heartbeat` under the Hydrogen working directory, or `heartbeat` under your custom add-on directory. Copy `addon.json` and `heartbeat.py` into that folder.
3. Restart Hydrogen and sign in as an administrator. Open **Settings > Add-ons > Hydrogen heartbeat > Set up**.
4. Leave the URL empty for the default local server or enter a base URL such as `https://home.example.org`. Choose **Save and enable**.
5. Check the Hydrogen process logs. The add-on status indicates whether the process runs. Its log reports whether the endpoint responds.

## Make it yours

| Part | Where to work |
| --- | --- |
| Settings and process arguments | [addon.json](addon.json) |
| Polling and logging | [heartbeat.py](heartbeat.py) |
| Mock server responses | [test_heartbeat.py](test_heartbeat.py) |

The installation folder name is the persistent add-on ID. Use a unique combination of ASCII letters, digits, hyphens and underscores. Edit the display name and description in `addon.json`. Hydrogen starts `command` with `args` directly in this directory. Keep the process in the foreground so Hydrogen can supervise it.

Each item in `fields` defines a Settings input. Hydrogen passes the saved value as an environment variable named by `key`. Provide defaults for optional fields, as demonstrated by `HEARTBEAT_URL`. Use `password` for secret fields and never log credentials. Replace `read_uptime` and `monitor` with your own logic and update the tests.

## Publish

Submit the manifest and runtime files to [hydrogen-addons](https://github.com/Hydrogen-SmartHome/hydrogen-addons) following its catalog instructions. Package only public UTF-8 files at the top level. Exclude credentials, caches and runtime data. Review code before installing because add-ons run with Hydrogen's operating system permissions.
