Title: Problem Statement & Flow Comparison
Purpose

Explain what is broken today and what flow we are building instead.

Notes to Write
Problem Statement

Customer support systems that directly integrate AI into synchronous APIs suffer from:

High latency

Poor failure isolation

No auditability

No human accountability

Existing (Failing) Flow
User → API → AI → DB → Response


Issues

API blocked by AI latency

AI failure breaks user experience

No retry or recovery

AI makes decisions directly

Proposed Flow
User → API → PostgreSQL → Queue → Response
AI → Worker → PostgreSQL
Human → Review → Close

Key Idea

User-facing operations must remain synchronous and fast.
Heavy and unreliable operations must be asynchronous.