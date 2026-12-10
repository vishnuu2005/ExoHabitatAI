# ADR 016: Keep Standalone CLI Pipelines in scripts/

## Status
Accepted

## Context
ExoHabitatAI requires clear architectural decisions for maintainability and deployment.

## Decision
Separating CLI scripts from the Flask app keeps web startup fast.
