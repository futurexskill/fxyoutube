#!/bin/sh
# After every edit: run the tests. On failure, exit 2 so Claude sees the output and fixes it.
out=$(python -m pytest -q 2>&1)
if [ $? -ne 0 ]; then
  echo "$out" | tail -15 >&2
  exit 2
fi
echo "tests passed"
