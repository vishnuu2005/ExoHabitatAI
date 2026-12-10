# ADR 007: Maintain Procfile and postgres:// URI Normalization

## Status
Accepted

## Context
ExoHabitatAI requires clear architectural decisions for maintainability and deployment.

## Decision
Normalizing postgres:// to postgresql:// ensures compatibility with SQLAlchemy.
