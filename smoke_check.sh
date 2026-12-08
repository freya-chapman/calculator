#!/bin/bash
set -e
cd -- "$(dirname -- "$0")"
CONTAINER_ENGINE=podman
"$CONTAINER_ENGINE" run --rm -v "$PWD:/app" batch-calculator python batch_runner.py data/smoke.csv data/smoke_actual.csv
diff -u data/smoke_expected.csv data/smoke_actual.csv
