import argparse
import json
import time
import urllib.request

from .synthetic import generate_scenario


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Send simulated machine telemetry to PlantPulse")
    parser.add_argument("--url", default="http://127.0.0.1:8000/api/v1/analyze")
    parser.add_argument("--machine", default="PUMP-01")
    parser.add_argument(
        "--scenario",
        choices=["normal", "bearing_wear", "overheating", "pressure_loss"],
        default="bearing_wear",
    )
    parser.add_argument("--count", type=int, default=1)
    args = parser.parse_args()
    for _ in range(args.count):
        payload = {"machine_id": args.machine, **generate_scenario(args.scenario)}
        request = urllib.request.Request(
            args.url,
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(request, timeout=10) as response:
            print(response.read().decode())
        time.sleep(1)
