Title: Domain Model & Ticket Lifecycle
Purpose

Define business truth before code.

Notes to Write
Core Domain Entity

Ticket is the single source of truth.

Ticket States

NEW

AI_QUEUED

AI_IN_PROGRESS

AI_PROCESSED

AI_FAILED

RESOLVED

CLOSED

State Rules

State changes only happen after DB persistence

AI cannot change ticket state directly

Human action is required for resolution

Why Explicit States

Debugging

Observability

Failure recovery

Auditability