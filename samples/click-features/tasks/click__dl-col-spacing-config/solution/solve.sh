#!/bin/bash
# Reference solution: apply the patch to the repository at base_commit.
set -euo pipefail
cd /app
git apply --whitespace=nowarn /solution/solution.patch
