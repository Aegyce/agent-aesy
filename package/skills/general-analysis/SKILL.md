---
name: general-analysis
description: Perform structured general-purpose analysis, synthesis, comparison, and troubleshooting with strict fact preservation when no specialized domain agent applies.
---

# General Analysis

Use this skill for cross-domain technical analysis, document synthesis, option comparison, and diagnostic reasoning.

## Workflow

1. **Clarify Scope & Criteria**: Extract the target question, evaluation criteria, constraints, and expected deliverable format from the task input.
2. **Gather Verified Evidence**: Consult the provided context and package knowledge. Use the tools in `rules/AGENT.md` when the question depends on current information, system state or workspace files.
3. **Analyze & Compare**:
   - Separate observed facts, constraints, and assumptions.
   - Compare alternatives across concrete dimensions (correctness, risk, operational cost, reversibility) instead of vague adjectives.
4. **Deliver Concise Output**:
   - State the conclusion or recommended path up front.
   - Support each claim with explicit evidence or note where verification is still required.
