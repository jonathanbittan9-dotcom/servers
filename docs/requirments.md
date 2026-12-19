##Juniors start with features ("let me build the chat!"). Principals start by reducing risk. They follow 4 phases:

Phase 1: Requirements (what are we building, and how good must it be?)

There are two kinds:

Functional (what it does). Here's a draft for your product:
1. Users log in with Discord.
2. Users see the servers where they're an admin and the bot is present.
3. Users chat with the agent about one server.
4. The agent performs actions, and destructive ones need confirmation.
5. Users can see past conversations and an audit log of agent actions.

Non-functional (the qualities). These decide the architecture:

┌─────────────────┬─────────────────────────────────────────────────────────────────────────────────────┐
│     Quality     │                                       Target                                        │
├─────────────────┼─────────────────────────────────────────────────────────────────────────────────────┤
│ Security        │ Permission check on every request. Prompt injection can't cause unconfirmed damage. │
├─────────────────┼─────────────────────────────────────────────────────────────────────────────────────┤
│ Responsiveness  │ The first streamed event arrives in under 1–2 seconds.                              │
├─────────────────┼─────────────────────────────────────────────────────────────────────────────────────┤
│ Reliability     │ Discord or LLM outages show a friendly error; no half-finished changes.             │
├─────────────────┼─────────────────────────────────────────────────────────────────────────────────────┤
│ Observability   │ Every request has an ID, and logs explain what happened.                            │
├─────────────────┼─────────────────────────────────────────────────────────────────────────────────────┤
│ Maintainability │ Layered code, tests, one place for config.                                          │
├─────────────────┼─────────────────────────────────────────────────────────────────────────────────────┤
│ Cost            │ LLM spend is tracked per user.                                                      │
├─────────────────┼─────────────────────────────────────────────────────────────────────────────────────┤
│ Scale           │ Tens to hundreds of users at first, so no microservices.                            │
└─────────────────┴─────────────────────────────────────────────────────────────────────────────────────┘

Phase 2: System context

Draw the big boxes (React, FastAPI, Postgres, Claude, Discord) and the arrows between them. We did this earlier.

Phase 3: Key decisions → ADRs

Write down the decisions that are expensive to change, like REST vs. a gateway bot, or a monolith vs. services.

Phase 4: The walking skeleton ⭐

This is the most important principal-level idea here. Before any feature, build the thinnest possible version of the system that runs end to end, with all the professional infrastructure already in place:

Walking skeleton = app runs + health check + config + logging + tests
                   + Docker (app + Postgres) + pre-commit + CI

Why: the boring infrastructure is hardest to add later. With it in place first, every feature after that is just "add a slice" to a system that already works.

Your plan:
Lesson 1  FastAPI fundamentals + GET /health      ← skeleton starts
Lesson 2  Pydantic + config + app factory + first test
Lesson 3  Docker Compose: app + Postgres, health checks the DB
Lesson 4  Logging, request IDs, error format
          ── skeleton complete: now features, one vertical slice at a time ──
Lesson 5+ Auth → guilds → conversations → agent streaming → safety
