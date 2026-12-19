# /securegate-auto

Autonomous SecureGate development loop using Claude Harness Engine ratcheting.

**Syntax**: `/securegate-auto [mode] [story-group]`

**Modes**:
- `full` (default): Complete pipeline (planner → generator → evaluator → ratchet)
- `lean`: Skip design phase, go straight to code
- `solo`: Single-agent execution (no teams)
- `turbo`: Aggressive parallelization (all agents at once)

**Story Groups**:
- `controls` (AC-01)
- `audit` (AC-02, AC-03)
- `findings` (AC-04)
- `sla` (AC-05)
- `remediation` (AC-06, AC-07)
- `dashboards` (AC-09)
- `all` (sequential execution of all groups)

**Example**:
```
/securegate-auto full controls    # Plan → generate → evaluate controls library
/securegate-auto lean audit       # Skip design, generate audit state machine
/securegate-auto full all         # Build entire backend
```

**Output**:
- Sprint contract for story group
- Generated code (src/backend/*)
- Generated tests (tests/*)
- Evaluator verification report
- PR ready for review (if passing ratchet gate)
