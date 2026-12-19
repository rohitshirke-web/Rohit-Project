#!/bin/bash
# Hook: Enforce finding immutability rules
# Triggered: PostToolUse on Write/Edit
# Purpose: Prevent modification of published findings or remediation decisions

set -e

# Check if any finding or remediation files are being modified
if grep -r "UPDATE finding\|UPDATE remediation\|DELETE remediation\|DELETE finding" src/backend/ 2>/dev/null | grep -v "# TODO\|# FIXME"; then
  echo "[HOOK ERROR] Finding/Remediation Immutability Violation"
  echo "Findings and remediation decisions are append-only."
  echo "Create new records (FindingStateTransition, RemediationApproval) instead of updating."
  exit 1
fi

# Check for suspicious pattern: finding.state =
if grep -r "finding\.state = \|remediation\.state = " src/backend/ 2>/dev/null | grep -v "FindingStateTransition\|RemediationApproval\|__init__\|property"; then
  echo "[HOOK WARNING] Potential state mutation detected"
  echo "Ensure state transitions create append-only records."
fi

exit 0
