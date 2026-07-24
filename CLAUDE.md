# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project overview

vocab-snap (パッタン) is an app for registering English vocabulary from photos with one tap ("画像から英単語をワンタップ登録する単語帳アプリ"). It's a monorepo with two independent projects:

- `backend/` — FastAPI (Python 3.11+), managed with `uv`
- `frontend/` — Next.js 16 (App Router) + TypeScript + Tailwind CSS v4, React 19

The project is in early MVP scaffolding: only a `/health` endpoint exists on the backend, and the frontend home page just renders a title and a button (`HealthCheckButton`) that calls it to prove browser→API connectivity works. Commit history and in-code comments reference a task sequence (T02, T03, T06, T07, T08...) — expect the app to grow an OCR endpoint (`/ocr`) and a words endpoint (`/words`) next; `main.py` explicitly notes these as the next routers to add.

## Commands

### Backend (`backend/`)

Dependency management is via `uv` (not pip/poetry directly).

```bash
uv sync                                   # install dependencies into .venv
uv run uvicorn app.main:app --reload      # run dev server (default port 8000)
```

No test suite, linter, or formatter is configured yet in `pyproject.toml`.

### Frontend (`frontend/`)

```bash
npm install
npm run dev      # dev server at http://localhost:3000
npm run build
npm start         # production server (after build)
npm run lint      # eslint (eslint-config-next, flat config)
```

No test runner is configured yet.

## Architecture

### Backend

- Entry point `backend/app/main.py` builds the `FastAPI` app and wires routers via `include_router`. Keep this file thin — add new features as routers under `backend/app/api/` (following `health.py`) and include them here, rather than growing `main.py`.
- CORS is configured for the "browser fetches API directly" architecture (no backend-for-frontend proxy). Allowed origins come from the `CORS_ALLOW_ORIGINS` env var (comma-separated), defaulting to `http://localhost:3000`. `allow_methods` is currently limited to `["GET"]` and must be widened (e.g. to include `POST`) as write endpoints are added.
- `allow_credentials=False` — the design intentionally avoids cookies; don't introduce cookie-based auth without revisiting this.

### Frontend

- Standard Next.js App Router layout: pages in `src/app/`, shared components in `src/components/`.
- The backend base URL is read from `NEXT_PUBLIC_API_URL` (see `frontend/.env.example`), which Next.js inlines into client bundles at build time since it's `NEXT_PUBLIC_`-prefixed.
- Client components that call the API must include `"use client"` and treat `fetch` failures and non-2xx responses as separate cases — `fetch` does not reject on HTTP error status codes, only on network-level failure (see `HealthCheckButton.tsx` for the pattern used throughout: a single tagged-union `Status` type covering idle/loading/success/error rather than multiple booleans).
- `frontend/AGENTS.md` warns that this Next.js version may have breaking API/convention changes relative to training data — check `node_modules/next/dist/docs/` before relying on prior Next.js knowledge for anything non-trivial.

## Environment setup

Both apps require local env files copied from their examples:

```bash
# Backend: env vars are read via os.getenv() only — a .env file is NOT auto-loaded.
# Defaults work for local dev. To override, pass them explicitly:
#   CORS_ALLOW_ORIGINS=... uv run uvicorn app.main:app --reload
# or: uv run uvicorn app.main:app --reload --env-file .env

# Frontend: .env.local IS auto-loaded by Next.js
cp frontend/.env.example frontend/.env.local   # NEXT_PUBLIC_API_URL
```

Defaults in the example files already match each other for local dev (backend on 8000, frontend on 3000).
