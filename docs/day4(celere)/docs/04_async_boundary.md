# Async Boundary

## Why Async
AI operations are slow and unreliable.
User-facing APIs must remain fast.

## Trigger Point
Async processing begins when ticket enters AI_QUEUED state.

## Payload Rule
Workers receive only ticket_id.
Workers must re-fetch state from PostgreSQL.

## Idempotency
Workers must verify ticket status before processing.

## What Never Goes Async
- Ticket creation
- State ownership
- Human decisions

