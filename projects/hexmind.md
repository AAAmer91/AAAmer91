# HexMind

[Back to portfolio](../README.md) · [Source](https://github.com/AAAmer91/Hexmind) · [Play online](https://hexmind-b6ab8.web.app/)

## Design challenge

Create a hexagonal logic puzzle where players can progress through deduction rather than guessing.

## Engineering approach

A custom grid engine, logic solver and puzzle generation pipeline support the deduction-first design. Flutter provides the client, Firebase supports backend services, and GitHub Actions and Fastlane support mobile delivery.

```mermaid
flowchart LR
 A[Puzzle generation] --> B[Logic solver]
 B --> C[Puzzle board]
 C --> D[Flutter client]
 E[GitHub Actions] --> F[Fastlane]
```

Conceptual component overview, not a verified current source-level dependency diagram.

## Evidence

The public repository and playable web application provide direct access to the project. Consult the repository for current implementation and test status.
