# ADR 019: Fix random_state=42 in Model Configurations

## Status
Accepted

## Context
ExoHabitatAI requires clear architectural decisions for maintainability and deployment.

## Decision
Deterministic random seeds ensure reproducible model training and evaluation.
