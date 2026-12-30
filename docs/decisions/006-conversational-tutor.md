# ADR 006 · Conversational tutor in Phase 1

**Accepted by the owner on 2026-12-30.** Supersedes the grading-first sequence in [ADR 004](004-grading-pilot.md) and the earlier recommendation to defer conversational orchestration in the [review response](../reviews/phase-0-review-response-codex.md).

## Context and alternatives

A student must be able to ask a question, refer to the prior explanation and request a related exercise without selecting a mode. Explicit workflow selection is simpler to test, but cannot validate that experience on its own. Multiple agents would introduce additional handoffs and context boundaries without demonstrated benefit.

## Decision

Use one Tutor Agent with session context, deterministic workflows, shared typed tools and a provider-neutral multi-model gateway. The agent decides whether to answer, clarify, call a tool or compose Learn, Grade and Practice. The host authorizes calls and enforces limits. Each workflow remains independently callable and owns its checks. Etude controls grading and answer release.

Retain the previously confirmed multi-topic scope and music21 as the primary runtime theory library behind an Etude interface. Intervals are a worked example. Specific topics and eligible grading tasks still require selection.

## Consequences

The [first release](../roadmap.md) requires real inference for conversation and tool selection. Offline fakes remain essential for reproducible testing. Measure routing mistakes, lost references, latency and cost alongside teaching quality. Model access, provider selection, spending and private data processing require separate decisions. This record grants no deployment or billing authorization.
