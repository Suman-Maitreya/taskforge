"""Turn per-test outcomes into a Harbor reward.

reward = 0.0 if any pass_to_pass test did not pass; otherwise the share of
fail_to_pass tests that passed (1.0 when all of them pass).
"""
import json
import sys
from pathlib import Path

results, tests_dir, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
f2p = json.loads((tests_dir / "fail_to_pass.json").read_text())
p2p = json.loads((tests_dir / "pass_to_pass.json").read_text())

outcome = {}
if results.exists():
    for line in results.read_text().splitlines():
        rec = json.loads(line)
        if outcome.get(rec["nodeid"]) not in ("failed", "error"):
            outcome[rec["nodeid"]] = rec["outcome"]

regressions = [n for n in p2p if outcome.get(n) != "passed"]
feature_ok = [n for n in f2p if outcome.get(n) == "passed"]
reward = 0.0 if regressions else len(feature_ok) / len(f2p)
out.write_text(f"{reward}\n")
print(json.dumps({"reward": reward,
                  "fail_to_pass_passed": f"{len(feature_ok)}/{len(f2p)}",
                  "pass_to_pass_failed_count": len(regressions),
                  "pass_to_pass_failed": regressions[:20]}, indent=2))
