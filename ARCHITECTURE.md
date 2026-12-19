# Current local architecture

This diagram reflects implemented functionality, not the planned RAG system.

```mermaid
flowchart LR
  Browser -->|localhost:3200| Next[Next.js workspace]
  Next -->|local rewrite| API[FastAPI localhost:8200]
  API -->|signed session and scoped SQL| DB[(PostgreSQL)]
  API -->|streamed local chat| Ollama[Ollama / Qwen 2.5]
  API -. health check .-> Qdrant[(Qdrant)]
  API -. health check .-> Redis[(Redis)]
```

```mermaid
erDiagram
  jaydari_users ||--o{ jaydari_conversations : owns
  jaydari_conversations ||--o{ jaydari_messages : contains
  jaydari_users { uuid id PK
    text email UK
    text password_hash
    text role }
  jaydari_conversations { uuid id PK
    uuid user_id FK
    text title }
  jaydari_messages { uuid id PK
    uuid conversation_id FK
    text role
    text content }
```

Document extraction is an unconnected library. There is no document indexing or RAG pipeline yet. See PROGRESS.md for security and feature limitations.

## Experimental document-grounded chat

```mermaid
sequenceDiagram
  participant U as User
  participant A as FastAPI
  participant P as PostgreSQL
  participant E as Ollama BGE-M3
  participant Q as Qdrant
  participant L as Ollama chat model
  U->>A: Question and owned knowledge-base ID
  A->>P: Verify ownership
  A->>E: Embed question
  A->>Q: Search with user and base filters
  A->>P: Revalidate ready chunks and ownership
  A->>L: Question and untrusted excerpts
  L-->>A: Stream answer
  A-->>U: Stream answer and retrieved excerpts
  A->>P: Save response and source metadata
```

Source excerpts are retrieval results, not verified claim-level citations. This is not yet a complete production RAG pipeline; see PROGRESS.md.
