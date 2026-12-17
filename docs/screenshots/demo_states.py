"""SAMPLE DATA for the README images: prints the demo plume sensor as Home Assistant states JSON.

A synthetic 51-member ensemble (seeded random numbers, not a forecast) for a public demo location (Utrecht city
centre), summarised by the statistics code of the Ensemble plume integration, exactly as scripts/build_demo.py does
for the live demo. Needs a checkout of https://github.com/the-cyberspace/ha-ensemble-plume in the environment
variable PLUME_INTEGRATION.
"""

import json
import os
import sys
from datetime import UTC, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import build_demo as demo  # noqa: E402

demo.COMP = Path(os.environ["PLUME_INTEGRATION"]).resolve() / "custom_components" / "ensemble_plume"
api, calc, const = demo.load_sources()
variables = tuple(api.BASE_VARIABLES) + tuple(api.DUNKELFLAUTE_VARIABLES)
now = datetime.now(demo.TZ)
start = now.replace(hour=0, minute=0, second=0, microsecond=0)
data = api.parse_ensemble(demo.sample_answer(variables, start.astimezone(UTC)), variables)
result = calc.summarize(data, demo.TZ, demo.LAT, True)
attrs = {
    "plume_version": 1,
    "model": const.MODEL,
    "members": result.members,
    "dunkelflaute": result.dunkelflaute,
    "dunkelflaute_threshold": const.DEFAULT_DUNKELFLAUTE_THRESHOLD,
    "attribution_url": const.ATTRIBUTION_URL,
    "days": result.days,
    "series": result.series,
    "device_class": "timestamp",
    "friendly_name": "Demo plume updated",
}
fetched = now.replace(minute=0, second=0, microsecond=0).astimezone(UTC).isoformat()
print(json.dumps({"sensor.demo_plume_updated": {"state": fetched, "attributes": attrs}}))
