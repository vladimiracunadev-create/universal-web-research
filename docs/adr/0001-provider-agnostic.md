# ADR-0001: Provider-agnostic search

**Status:** Accepted

## Context

Search vendors differ in cost, coverage, quotas and API contracts.

## Decision

All providers implement a common `SearchProvider` interface.

## Consequences

Positive:

- replaceability;
- multi-provider aggregation;
- easier testing.

Negative:

- common model cannot expose every vendor-specific capability.
