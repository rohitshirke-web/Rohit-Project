#!/bin/bash
# Hook: Finding Immutability Check
# Runs: Pre-commit to validate no immutable findings are modified

set -e

REPO_ROOT="$(git rev-parse --show-toplevel)"
cd "$REPO_ROOT"

# Check if finding repository changes violate immutability rules
if git diff --cached --name-only | grep -q "src/backend/repositories/finding_repository.py"; then
    echo "🔒 Validating Finding Immutability Constraints..."
    
    # Run immutability tests
    if ! poetry run pytest tests/unit/test_finding_service.py -k immutable -v 2>&1 | grep -q "PASSED"; then
        echo "❌ FAILED: Published findings must be immutable. Cannot commit."
        exit 1
    fi
fi

echo "✅ Finding Immutability: PASSED"
exit 0
