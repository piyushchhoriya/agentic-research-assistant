import json, pathlib
_METRICS = pathlib.Path("rl/metrics.json")

def reward(success: bool):
    data = {"success": 0, "fail": 0}
    if _METRICS.exists():
        data.update(json.loads(_METRICS.read_text()))

    key = "success" if success else "fail"
    data[key] += 1
    _METRICS.write_text(json.dumps(data, indent=2))
