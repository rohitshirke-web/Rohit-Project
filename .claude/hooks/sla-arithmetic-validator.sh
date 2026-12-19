#!/bin/bash
# Hook: Validate SLA arithmetic (integer days only)
# Triggered: PostToolUse on Write/Edit
# Purpose: Prevent floating-point arithmetic in SLA calculations

set -e

# Check for floating-point in SLA calculations
if grep -r "\.days / \|sla_days \*.*\.\|timedelta(seconds=\|timedelta(hours=" src/backend/services/sla_engine.py 2>/dev/null; then
  echo "[HOOK ERROR] SLA Arithmetic Violation"
  echo "SLA calculations must use integer days only."
  echo "Use: timedelta(days=sla_days)"
  echo "Avoid: floating-point division, seconds, hours in SLA context"
  exit 1
fi

# Check for proper date arithmetic
if ! grep -q "timedelta(days=" src/backend/services/sla_engine.py 2>/dev/null; then
  echo "[HOOK WARNING] SLA Engine implementation missing integer-day arithmetic"
fi

exit 0
