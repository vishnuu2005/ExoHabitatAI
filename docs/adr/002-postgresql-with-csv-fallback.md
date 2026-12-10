# ADR 002: Use PostgreSQL in Production with CSV Fallback

## Status
Accepted

## Context
ExoHabitatAI requires clear architectural decisions for maintainability and deployment.

## Decision
Cloud deployments use DATABASE_URL with PostgreSQL while local development can fall back to CSV files.
