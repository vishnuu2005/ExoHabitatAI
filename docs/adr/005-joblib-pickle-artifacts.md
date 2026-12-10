# ADR 005: Persist Trained Models and Preprocessors in data/models

## Status
Accepted

## Context
ExoHabitatAI requires clear architectural decisions for maintainability and deployment.

## Decision
Storing scaler, encoder, and trained model artifacts avoids retraining on every web request.
