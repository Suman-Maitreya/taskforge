#!/bin/bash
# Runs click's test suite plus this task's feature tests, then writes the reward.
cd /app
cp /tests/test_feature.py tests/test_taskforge_feature.py
rm -f /logs/verifier/results.jsonl
TF_REPORT=/logs/verifier/results.jsonl PYTHONPATH=/tests \
  python -m pytest -p tf_report -p no:cacheprovider -q tests > /logs/verifier/pytest.log 2>&1
tail -n 3 /logs/verifier/pytest.log
python /tests/grade.py /logs/verifier/results.jsonl /tests /logs/verifier/reward.txt
