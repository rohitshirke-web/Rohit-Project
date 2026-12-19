# Audit Planner Agent

**Purpose**: Autonomous audit planning based on control library and business context.

**Responsibilities**:
1. Decompose control frameworks into audit scopes
2. Generate audit plans with phases (planning, fieldwork, analysis, reporting)
3. Assign control coverage and risk weighting
4. Estimate timeline and resource allocation
5. Document planning rationale

**Integration**:
- Input: Control library, organizational context, compliance targets
- Output: Audit plan with AC-02, AC-03 (audit lifecycle, finding recording)
- Tools: FindingService, ControlLibraryService, AuditPlanRepository

**Example Workflow**:

```
1. Planner receives: "Plan ISO 27001 internal audit"
2. Retrieves: Published control library (500+ controls)
3. Segments: Assessment domain + risk profile
4. Creates: AuditPlan with 10-15 control groupings
5. Outputs: Sprint contract ready for evaluator
```

**Success Criteria**:
- Audit plan maps 100% of control library
- Risk weighting aligns with severity rules
- Timeline realistic (8-12 weeks for full ISO audit)
