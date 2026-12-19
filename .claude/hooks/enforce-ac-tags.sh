#!/bin/bash
# Hook: Enforce Acceptance Criteria tagging in tests
# Triggered: PreToolUse on Write/Edit
# Purpose: Ensure all tests reference AC-NN identifiers

set -e

# Check if writing test files
if [[ "$1" == *"test_"* ]] || [[ "$1" == *"_test.py" ]]; then
  if ! grep -q "AC-[0-9][0-9]" "$1" 2>/dev/null; then
    echo "[HOOK WARNING] Test file missing AC-NN reference"
    echo "All tests should reference acceptance criteria (e.g., AC-01, AC-02)"
  fi
fi

exit 0
