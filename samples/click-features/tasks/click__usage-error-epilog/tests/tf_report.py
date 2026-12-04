"""Pytest plugin: one JSON line per test with its node id and outcome."""
import json
import os


def pytest_runtest_logreport(report):
    path = os.environ.get("TF_REPORT")
    if not path:
        return
    if report.when == "call" or (report.when in ("setup", "teardown") and report.outcome != "passed"):
        outcome = report.outcome if (report.when == "call" or report.skipped) else "error"
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(json.dumps({"nodeid": report.nodeid, "outcome": outcome}) + "\n")
