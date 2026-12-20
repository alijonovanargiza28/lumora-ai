# Lumora AI

A local conversational assistant and document-retrieval prototype. Lumora connects a Next.js workspace to a FastAPI backend, Ollama models, PostgreSQL and Qdrant. It is intended for local development, not production use.

## Problem and implemented features

Lumora explores local AI chat and private document analysis. Implemented code includes session-based authentication, user-scoped conversations, streaming general chat, document upload and extraction, knowledge bases, BGE-M3 embeddings through Ollama, Qdrant semantic retrieval, document-grounded answers, summaries and source excerpts. Retrieved excerpts do not verify individual claims. Support for document formats depends on installed extraction libraries. Review source and `PROGRESS.md` for details; planned features should not be treated as implemented.

## Architecture

Next.js/React/TypeScript frontend → FastAPI/Python → PostgreSQL for users, conversations, documents and chunks; Ollama for Qwen 2.5 and BGE-M3; Qdrant for vector search. Redis is provisioned and readiness-checked, not an implemented background queue or cache. Document processing uses in-process tasks, which are not durable. General chat uses server-sent events; grounded answers may be buffered.

## Local installation

Requires Node.js, Python 3.11, Docker Compose, Ollama, PostgreSQL, Qdrant and Redis. These instructions describe isolated local development only.

1. Copy `.env.example` to `.env` and set a unique database password and a random session secret of at least 32 characters. Never commit real credentials. Ensure ports and database names do not conflict with other projects.
2. Start supporting services with `docker compose up -d`. Review `docker-compose.yml` and localhost port bindings first; do not use an unrelated database.
3. Create a Python environment and install `requirements.txt`. Start the backend with `uvicorn app.main:app --host 127.0.0.1 --port 8200`.
4. Install frontend packages with `npm ci` in `frontend/`, then run `npm run dev`. Open `http://127.0.0.1:3200`.
5. Install and run compatible Ollama models only after reviewing their licenses and local resource requirements, for example `qwen2.5:7b` and `bge-m3`. Model downloads are separate; weights are not bundled.

## API examples

`GET /health/live`, `GET /health/ready`, `POST /api/auth/register`, `POST /api/auth/login`, `GET /api/conversations`, `POST /api/conversations/{id}/stream`, `GET /api/models`, and knowledge-base routes under the router defined in `app/knowledge.py`. The running backend provides `/docs` with the actual route prefixes and schemas.

## Model and evaluation

The default chat model is Qwen 2.5 7B when installed; BGE-M3 provides multilingual embeddings when configured. Models are obtained separately and have their own licenses. No performance or accuracy metrics are claimed here. Citations identify retrieved document excerpts and do not prove that a claim is supported.

## Screenshots

Screenshots and uploaded documents are excluded pending privacy and rights review.

## Project structure

`frontend/` Next.js workspace; `app/` FastAPI, chat and document processing; `tests/` automated tests; `docker-compose.yml` local supporting services; `PROGRESS.md` and `ARCHITECTURE.md` contain historical development notes that may need reconciliation with current code.

## Verification (20 December 2026)

A clean frontend install from the lockfile and production build passed. Four Python tests covering citations, document extraction and conversation titles passed. This limited test run does not validate live model inference, retrieval quality, data isolation against a running database, or production security. KaTeX was updated to address an npm advisory; the frontend production dependency audit reported zero known advisories on that date. This does not cover Python dependencies or substitute for a security audit.

## License and third-party models

No open-source license has been selected for this repository. Qwen and BGE-M3 are downloaded separately and have their own terms; model files are not included.

## Limitations

Local prototype only. Authentication and document security have not been independently audited for production. No implemented hybrid retrieval or reranking is claimed. Source-to-claim verification, durable processing and production deployment are not established. Never expose development services publicly or upload sensitive documents without an appropriate security review.

**Author:** Nargiza Alijonova · [GitHub](https://github.com/alijonovanargiza28)
