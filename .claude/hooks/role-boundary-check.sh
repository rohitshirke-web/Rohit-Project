#!/bin/bash
# Hook: Enforce role-based access boundaries
# Triggered: PostToolUse on Write/Edit
# Purpose: Prevent separation of duties violations (e.g., owner approving own finding)

set -e

# Check for separation of duties violations in remediation approval
if grep -r "if.*owner_id.*reviewer\|# TODO.*separation\|# FIXME.*separation" src/backend/services/remediation_workflow.py 2>/dev/null; then
  echo "[HOOK WARNING] Potential separation of duties gap"
  echo "Ensure owner_id != reviewer_id before approving remediation"
fi

# Check for role-scoped access in queries
if grep -r "\.filter()\|\.all()\|SELECT \*" src/backend/repositories/ 2>/dev/null | grep -v "__init__\|property\|# scope" | head -5; then
  echo "[HOOK WARNING] Unscoped database queries detected"
  echo "Ensure all queries are role-scoped (e.g., owner sees only own findings)"
fi

exit 0
