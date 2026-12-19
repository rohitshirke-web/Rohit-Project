#!/bin/bash
# Hook: Validate state machine transitions
# Triggered: PostToolUse on Write/Edit
# Purpose: Ensure audit and finding state machines enforce valid transitions

set -e

# Check for invalid state transitions
if grep -r "InvalidAuditStateException\|InvalidFindingStateException" src/backend/ 2>/dev/null | wc -l | grep -q "^0"; then
  echo "[HOOK WARNING] State machine exceptions not found"
  echo "Ensure InvalidAuditStateException and InvalidFindingStateException are defined"
fi

# Check state machine logic
if grep -r "state ==\|state !=\|state in" src/backend/services/ 2>/dev/null | wc -l | grep -q "^0"; then
  echo "[HOOK WARNING] State machine validations may be incomplete"
fi

exit 0
