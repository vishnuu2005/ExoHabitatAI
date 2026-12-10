# ADR 020: Use Gunicorn as Production WSGI Server

## Status
Accepted

## Context
ExoHabitatAI requires clear architectural decisions for maintainability and deployment.

## Decision
Gunicorn handles concurrent HTTP requests reliably in production containers.
