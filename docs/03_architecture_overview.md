Title: High-Level Architecture Overview
Purpose

Explain component boundaries.

Notes to Write
Architecture Style

Layered architecture

Event-driven async processing

Human-in-the-loop AI system

Core Components

FastAPI – API Layer

PostgreSQL – System of Record

Redis – Message Broker

Celery – Background Workers

AI Service – Advisory only

React UI – Human review

Design Principles

PostgreSQL is the source of truth

AI is non-authoritative

Clear async boundaries

📄 docs/04_why_async_and_hu

Title: Why Async Processing & Human-in-the-Loop
Purpose

Answer interview “why” questions.

Notes to Write
Why Async

AI calls are slow and unreliable

Prevent API blocking

Enable retries and isolation

Why Human-in-the-Loop

Compliance requirements

Accountability

Explainability

Reduced risk

What AI Can Do

Summarize tickets

Suggest resolutions

Classify intent

What AI Cannot Do

Change ticket state

Resolve tickets

Communicate externally