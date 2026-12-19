# Foundation status and implementation plan

1. Foundation: retain FastAPI settings, add liveness and dependency reachability checks, provision local PostgreSQL/Qdrant/Redis, then establish and build the frontend.
2. Authentication and workspace isolation, followed by document ingestion and vector indexing.
3. Authorized retrieval, provider abstraction, grounded answers and streaming.
4. Chat, knowledge management, analytics and administration.
5. Localization, evaluation, security testing, deployment documentation and real screenshots.

The current `/health/ready` checks TCP reachability only; it is not proof of authenticated database readiness. No user authentication, document handling, retrieval, AI inference or production security is implemented yet. Do not expose the API or development databases to untrusted networks.

Local infrastructure: set POSTGRES_PASSWORD to a unique local value, then run `docker compose up -d` from this directory. Docker must be installed and running. Launch the existing environment with `conda activate rag_env` and `uvicorn app.main:app --port 8200`. Service ports can be changed in compose if occupied. Never commit `.env` or credentials.
