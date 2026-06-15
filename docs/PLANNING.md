## Overview

This project is a local-first MVP for a future SaaS product that lets users
retrieve data and stats from a Dalet Pyramid site through a chat-style
interface.

The first version should prove the core workflow with minimal moving parts:

- A user signs in.
- The user sees an authenticated chat-style interface.
- The user asks for Dalet Pyramid data in natural language.
- The system retrieves the requested data through the Dalet Pyramid GraphQL API.

## Business Requirements

- A user can sign in.
- A signed-in user can access a modern chat-style interface inspired by AI
  assistant products, without copying ChatGPT branding or trade dress.
- A signed-in user can retrieve data from the Dalet Pyramid site by chatting.
- The first supported request is:

```text
Please give me the script content of title ID 1234
```

## MVP Scope

Build the smallest useful version first.

- Support one deterministic retrieval flow: script content by title ID.
- Parse the title ID directly from the user message before adding LLM-based
  interpretation.
- Keep authentication simple for local development.
- Store local app data in SQLite.
- Make external service settings configurable through environment variables.
- Avoid speculative abstractions and features that are not required for the MVP.

## Out of Scope for MVP

- Multi-tenant SaaS account management.
- Billing and subscriptions.
- Password reset and email verification.
- Full natural-language query planning across all Dalet objects.
- Admin dashboards.
- Production database clustering or managed database deployment.
- ChatGPT/OpenAI visual branding clone.

## Technical Design

- The frontend lives in `frontend/`.
- The frontend uses Next.js.
- The backend lives in `backend/`.
- The backend uses Python FastAPI.
- Python dependencies are managed with `uv`.
- The local database is SQLite.
- The app creates the SQLite database if it does not exist.
- Docker packaging should run the full local application.
- Start and stop scripts live in `scripts/`.
- Provide start and stop scripts for Windows, macOS, and Linux.

## Configuration

Do not hardcode deployment-specific values in application logic.

Required environment variables:

- `DALET_GRAPHQL_ENDPOINT`
- `DALET_API_KEY`
- `DALET_API_KEY_HEADER`
- `DALET_API_KEY_PREFIX`
- `APP_USER_EMAIL`
- `APP_USER_PASSWORD`
- `APP_SECRET_KEY`
- `DATABASE_URL`

Default local values may be documented in `.env.example`, but real secrets must
not be committed.

Current staging Dalet Pyramid GraphQL endpoint:

```text
https://main.staging.pyramid.rnz.co.nz/services/webservice3/default/api
```

## Backend Plan

1. Create FastAPI application structure.
2. Add a health endpoint.
3. Add SQLite initialization.
4. Add simple local authentication.
5. Add a Dalet GraphQL client wrapper.
6. Add a chat endpoint.
7. Implement the first supported intent: get script content by title ID.
8. Add focused tests for parsing, auth boundaries, and the Dalet client wrapper.

## Frontend Plan

1. Create a Next.js application in `frontend/`.
2. Add a login page.
3. Add an authenticated chat page.
4. Add message list, text input, submit button, loading state, and error state.
5. Connect the chat page to the backend chat endpoint.
6. Apply the project color scheme with a restrained product UI.

## Docker and Scripts Plan

1. Add Docker setup for local development.
2. Persist SQLite data with a local volume.
3. Add `scripts/start.ps1` and `scripts/stop.ps1` for Windows.
4. Add `scripts/start.sh` and `scripts/stop.sh` for macOS and Linux.
5. Document the commands in `README.md`.

## Color Scheme

- Accent Yellow: `#ecad0a` - accent lines, highlights
- Blue Primary: `#209dd7` - links, key sections
- Purple Secondary: `#753991` - submit buttons, important actions
- Dark Navy: `#032147` - main headings
- Gray Text: `#888888` - supporting text, labels

## Coding Standards

1. Use current stable library versions and idiomatic approaches.
2. Keep it simple. Do not over-engineer. Do not add features outside the agreed
   scope.
3. Be concise. Keep README content minimal and practical.
4. Do not use emojis in project files.
5. When hitting issues, identify the root cause before trying a fix. Do not
   guess. Prove with evidence, then fix the root cause.
6. Avoid speculative defensive programming, but always validate authentication,
   user input, secrets, external API responses, and database writes.

## Working Documentation

All planning and execution documents live in `docs/`.

Review this document before implementation work. Update it when product scope,
architecture, or core workflow decisions change.
