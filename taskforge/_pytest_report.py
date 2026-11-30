"""Pytest plugin that writes one JSON line per test outcome.

Loaded with ``-p taskforge._pytest_report``; the output path comes from the
TASKFORGE_REPORT environment variable.
"""
import json
import os


def pytest_runtest_logreport(report):
    path = os.environ.get("TASKFORGE_REPORT")
    if not path:
        return
    # A test's outcome is its call phase, unless setup or teardown failed.
    if report.when == "call" or (report.when in ("setup", "teardown") and report.outcome != "passed"):
        if report.when == "call" or report.skipped:
            outcome = report.outcome  # a skip raised in setup (skipif) is a skip, not an error
        else:
            outcome = "error"
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(json.dumps({"nodeid": report.nodeid, "outcome": outcome}) + "\n")
