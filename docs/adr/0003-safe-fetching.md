# ADR-0003: Safe fetching

**Status:** Accepted

## Decision

Outbound fetches are restricted to HTTP(S), public destinations, bounded response size and configurable timeout.

## Rationale

URLs originate from untrusted external search results.
