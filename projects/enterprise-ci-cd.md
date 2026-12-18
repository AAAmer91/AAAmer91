# Enterprise CI/CD and governance

[Back to portfolio](../README.md)

## Problem

Repository discovery and synchronization across enterprise GitHub environments required excessive API calls and execution time.

## Approach

Batch discovery through GraphQL, authenticate using short-lived GitHub App installation tokens, and reconcile repositories against canonical configuration.

```mermaid
flowchart LR
 A[GitHub App authentication] --> B[GraphQL discovery]
 B --> C[Compare desired configuration]
 C --> D[Synchronize repositories]
```

This is a conceptual flow, not an internal deployment diagram.

## Reported outcomes

| Metric | Before | After |
| --- | ---: | ---: |
| Discovery time | 476 s | 45 s |
| API requests | 800 | 14 |

Technology: TypeScript, Node.js, GraphQL, GHES.

Enterprise source and benchmark logs are not published here. Figures are self-reported.
