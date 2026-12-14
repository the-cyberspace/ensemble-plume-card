#!/usr/bin/env python3
"""Copy src/ensemble-plume-card.js to dist/ and run the release checks.

Usage: python3 scripts/build.py [--tag vX.Y.Z] [--check]
  --tag    fail when the tag does not match EPC_VERSION in the source (and CHANGELOG.md has no section for it)
  --check  only verify that dist/ is up to date (used in CI)

Checks: the version, the data credits (required by the CC BY 4.0 licence of the data), that the card makes no
network requests, no private network addresses or local paths, and the translations (scripts/check_i18n.py).
"""

import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "ensemble-plume-card.js"
DIST = ROOT / "dist" / "ensemble-plume-card.js"
code = SRC.read_text(encoding="utf-8")
fail = []

m = re.search(r'const EPC_VERSION = "(\d+\.\d+\.\d+)";', code)
version = m.group(1) if m else None
if not version:
    fail.append("EPC_VERSION not found")
if "--tag" in sys.argv:
    tag = sys.argv[sys.argv.index("--tag") + 1]
    if tag.lstrip("v") != version:
        fail.append(f"tag {tag} does not match EPC_VERSION {version}")
    if f"## {version} " not in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"):
        fail.append(f"CHANGELOG.md has no section for {version}")

# the data credits must stay in the card
for credit in ["https://open-meteo.com/", "Weather data by Open-Meteo.com", "CC BY 4.0", "ECMWF"]:
    if credit not in code:
        fail.append(f"attribution missing: {credit}")
# the integration fetches the data; the card itself makes no requests
if "fetch(" in code or "XMLHttpRequest" in code:
    fail.append("the card must not make network requests")

# no private network addresses or local paths in the published file
if re.search(r"\b(?:10|127|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}(?:\.\d{1,3})?\b", code):
    fail.append("private IP address found")
for bad in ["/media/", "/config/", "/local/"]:
    if bad in code:
        fail.append(f"local path found: {bad}")

# translations: all languages complete with the same keys and placeholders as English
if subprocess.run([sys.executable, str(ROOT / "scripts" / "check_i18n.py")]).returncode:
    fail.append("translation check failed (scripts/check_i18n.py)")

if fail:
    sys.exit("build failed:\n  " + "\n  ".join(fail))
if "--check" in sys.argv:
    if not DIST.exists() or DIST.read_text(encoding="utf-8") != code:
        sys.exit("dist/ensemble-plume-card.js is out of date: run python3 scripts/build.py")
    print(f"dist is up to date ({version})")
else:
    DIST.parent.mkdir(exist_ok=True)
    DIST.write_text(code, encoding="utf-8")
    print(f"dist/ensemble-plume-card.js {version} ({len(code.encode()) // 1024} kB)")
