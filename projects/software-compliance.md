# Automated software compliance

[Back to portfolio](../README.md)

## Problem

Manual static analysis reporting and ALM integration increase review effort and make traceability harder.

## Approach

Automate analysis reporting, integrate quality gates into CI, and connect engineering results to Codebeamer.

```mermaid
flowchart LR
 A[Static analysis] --> B[Analysis results]
 B --> C[Quality gates]
 B --> D[PDF reports]
 B --> E[ALM integration]
```

Conceptual data flow; internal implementation details are omitted.

## Reported outcomes

- 70% reduction in QA effort through MISRA-C reporting automation.
- Approximately 10,500 lines of reporting tooling.
- Approximately 27,000 lines of legacy integration tooling modernized, including TLS communication and batch ingestion.

Technology: Python, C#, .NET, Axivion, Codebeamer, GitHub Actions.

Enterprise source and measurement records are not published here. Figures are self-reported.
