# ADR 024: Derive Flask Debug Mode from FLASK_ENV

## Status
Accepted

## Context
ExoHabitatAI requires clear architectural decisions for maintainability and deployment.

## Decision
Disabling debug mode automatically in production prevents sensitive tracebacks.
